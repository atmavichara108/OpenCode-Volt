#!/usr/bin/env python3
"""ingest.py — батч-ингест telegram-capture: очередь → classify → classified.jsonl.

Контракт стыка ИЦ↔ИПТ (финал 21.12, ic-ipt-contract-ok-1220):
  вход  — inbox_queue.jsonl (12 полей; пишет watch.py/приёмник ИЦ)
  выход — inbox_queue_classified.jsonl, строка = пост:
          {message_id, category, confidence "high"|"low", unknown bool,
           classifier_version, classified_at}
          + мета-строка батча {"_meta": {batch, processed, unknown, failed,
            classifier_version, ts}}.
  category ∈ dotfiles|serplux|dv-hub|vibeos|new|duplicate|error|unknown;
  duplicate = дубль по репо/сигнатуре (unknown=false, confidence=high,
  формат подтверждён ИПТ ipt-tc-duplicate-ok-1229); error = настоящий сбой
  классификации.
  unknown=true ⇔ confidence="low"; dotfiles по умолчанию НЕ ставится.
  remove из очереди делает ИПТ после триажа — мы только append.

Команды:
    python ingest.py run        # классифицировать новые записи очереди (+state)
    python ingest.py health     # health-контроль: watch heartbeat + свежесть ингеста,
                                # строка в telemetry, письмо ИПТ при деградации
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

try:
    import fcntl
except ImportError:  # noqa: BLE001 — не-Linux
    fcntl = None

BASE = Path(__file__).resolve().parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

import classify  # noqa: E402
import inbox_queue  # noqa: E402

# --- Пороги health (переопределяемы для тестов/настройки) --------------------

MAX_INGEST_MIN = int(os.environ.get("CAPTURE_HEALTH_MAX_INGEST_MIN", "45"))
HEARTBEAT_MAX_MIN = int(os.environ.get("CAPTURE_HEALTH_HEARTBEAT_MAX_MIN", "10"))
ALERT_DEDUP_SEC = int(os.environ.get("CAPTURE_HEALTH_ALERT_DEDUP_SEC", "3600"))
HEARTBEAT_GRACE_MIN = float(os.environ.get("CAPTURE_HEALTH_HEARTBEAT_GRACE_MIN", "2"))
HEALTH_TO = os.environ.get("CAPTURE_HEALTH_MAIL_TO", "ses_ecb58b307ffeqrigRxoUEWoXZs")
HEALTH_FROM = os.environ.get("CAPTURE_HEALTH_MAIL_FROM", "ses_ece7b76c8ffeOkYZqZe38QbTVx")
SHIP_MAIL = os.environ.get(
    "SHIP_MAIL_SH", str(Path.home() / "dotfiles/tools/ship-mail/ship-mail.sh"))
HEARTBEAT_FILE = os.environ.get(
    "CAPTURE_HEARTBEAT", "~/.local/state/telegram-capture/watch-heartbeat.json")


def classified_path() -> Path:
    return Path(os.environ.get("CAPTURE_CLASSIFIED",
                               str(BASE / "inbox_queue_classified.jsonl")))


def state_dir() -> Path:
    return Path(os.environ.get(
        "CAPTURE_STATE_DIR", str(Path.home() / ".local/state/telegram-capture"))).expanduser()


def state_path() -> Path:
    return state_dir() / "state.json"


def alert_state_path() -> Path:
    return state_dir() / "health-alert.json"


def telemetry_path() -> Path:
    return Path(os.environ.get(
        "CAPTURE_TELEMETRY",
        str(Path.home() / "Projects/OpenCode-Vault/control-plane/telemetry/telegram-capture-health.jsonl"),
    )).expanduser()


def _read_json(p: Path) -> dict | None:
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def _write_json(p: Path, obj: dict) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")
    tmp.replace(p)


def _append_line(p: Path, obj: dict) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        if fcntl is not None:
            fcntl.flock(f.fileno(), fcntl.LOCK_EX)
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


def _age_min(iso_ts: str | None, now: datetime) -> float | None:
    if not iso_ts:
        return None
    try:
        ts = datetime.fromisoformat(iso_ts.replace("Z", "+00:00"))
    except ValueError:
        return None
    if ts.tzinfo is None:
        ts = ts.replace(tzinfo=timezone.utc)
    return round((now - ts).total_seconds() / 60.0, 2)


# --- Классификация очереди (чистое ядро + запись) ----------------------------

def classification_record(rec: dict, classifier_version: str, classified_at: str) -> dict:
    """Запись стыка ИПТ для одного поста: unknown ⇔ confidence=low."""
    cat = rec["category"]
    is_unknown = cat == "unknown"
    return {
        "message_id": rec["message_id"],
        "category": cat,
        "confidence": "low" if is_unknown else "high",
        "unknown": is_unknown,
        "classifier_version": classifier_version,
        "classified_at": classified_at,
    }


def classified_ids(path: Path | None = None) -> set[int]:
    """message_id, уже получившие строку в classified.jsonl (идемпотентность)."""
    p = path or classified_path()
    out: set[int] = set()
    if not p.exists():
        return out
    with p.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            if "_meta" in obj:
                continue
            mid = obj.get("message_id")
            if mid is not None:
                out.add(mid)
    return out


def classify_new(batch_id: str, now_iso: str, queue_path: Path | None = None,
                 out_path: Path | None = None) -> dict:
    """Классифицировать новые записи очереди → append в classified.jsonl + _meta.

    Детерминировано: classify_batch зовётся по всей очереди (сквозной дедуп
    repo/text), записываются только message_id, которых ещё нет в classified.
    """
    qp = queue_path or inbox_queue.default_path()
    cp = out_path or classified_path()
    rows = inbox_queue.load(qp)
    done = classified_ids(cp)
    pending = [r for r in rows
               if r.get("message_id") is not None and r["message_id"] not in done]
    if not pending:
        return {"processed": 0, "unknown": 0, "failed": 0, "pending_total": 0}

    flat = [dict(r, topic=r.get("topic") or "#General", text=r.get("text") or "")
            for r in rows]
    res = classify.classify_batch(flat)
    cv = classify.classifier_version()
    by_id = {rec["message_id"]: rec for rec in res["posts"]}

    lines: list[dict] = []
    unknown = 0
    failed = 0
    for row in pending:
        rec = by_id.get(row["message_id"])
        if rec is None:
            failed += 1
            continue
        out = classification_record(rec, cv, now_iso)
        if out["unknown"]:
            unknown += 1
        lines.append(out)

    cp.parent.mkdir(parents=True, exist_ok=True)
    with cp.open("a", encoding="utf-8") as f:
        if fcntl is not None:
            fcntl.flock(f.fileno(), fcntl.LOCK_EX)
        for obj in lines:
            f.write(json.dumps(obj, ensure_ascii=False) + "\n")
        f.write(json.dumps({"_meta": {
            "batch": batch_id,
            "processed": len(lines),
            "unknown": unknown,
            "failed": failed,
            "classifier_version": cv,
            "ts": now_iso,
        }}, ensure_ascii=False) + "\n")

    return {"processed": len(lines), "unknown": unknown, "failed": failed,
            "pending_total": len(pending), "classifier_version": cv}


# --- Health ------------------------------------------------------------------

def _awake_since_floor(marker_epoch: float | None) -> float | None:
    """Конец последнего suspend, случившегося ПОСЛЕ marker_epoch (epoch сек).

    Источник — системный журнал systemd-suspend (строки Finished/resumed).
    Недоступность журнала или сна позже маркера = None — поведение health
    не меняется (ложная деградация возможна, но не чинится вслепую).
    """
    if marker_epoch is None:
        return None
    try:
        r = subprocess.run(
            ["journalctl", "-u", "systemd-suspend.service", "-q", "--no-pager",
             "--since", f"@{int(marker_epoch) - 60}", "-o", "short-iso"],
            capture_output=True, text=True, timeout=15)
    except (OSError, subprocess.TimeoutExpired):
        return None
    wake = None
    for line in (r.stdout or "").splitlines():
        low = line.lower()
        if "finished" not in low and "resumed" not in low:
            continue
        head = line.split(" ", 1)[0]
        try:
            e = datetime.fromisoformat(head).timestamp()
        except ValueError:
            continue
        if wake is None or e > wake:
            wake = e
    return wake


def _iso_epoch(iso_ts: str | None) -> float | None:
    if not iso_ts:
        return None
    try:
        return datetime.fromisoformat(str(iso_ts)).timestamp()
    except ValueError:
        return None


def awake_corrected_age(raw_age: float | None, marker_iso: str | None,
                        now_epoch: float) -> tuple[float | None, float | None]:
    """Возраст метрики с поправкой на сон машины (ИПТ ipt-tc-suspend-1228).

    После пробуждения настенный возраст читается как застой (814 мин при
    13,5 ч сна). Если после маркера метрики был suspend — эффективный возраст
    считается от пробуждения. Возврат: (age, wake_epoch|None).
    """
    if raw_age is None:
        return None, None
    wake = _awake_since_floor(_iso_epoch(marker_iso))
    if wake is None:
        return raw_age, None
    eff = round(min(raw_age, max(0.0, now_epoch - wake) / 60.0), 2)
    return eff, wake


def watch_status() -> dict:
    """Активность watch.service (systemd --user) + возраст heartbeat-файла."""
    active = "unknown"
    try:
        out = subprocess.run(
            ["systemctl", "--user", "is-active", "telegram-capture-watch.service"],
            capture_output=True, text=True, timeout=10)
        active = (out.stdout or out.stderr).strip() or f"rc={out.returncode}"
    except Exception as exc:  # noqa: BLE001 — командный сбой = деградация в строке
        active = f"error:{type(exc).__name__}"
    hb = _read_json(Path(HEARTBEAT_FILE).expanduser()) or {}
    age_min = None
    try:
        # epoch старта службы: --timestamp=unix → "@1797805498" (монотоника
        # systemd не совпадает с /proc/uptime после suspend — CLOCK_MONOTONIC
        # vs BOOTTIME; epoch надёжнее)
        r = subprocess.run(
            ["systemctl", "--timestamp=unix", "--user", "show", "--value",
             "-p", "ActiveEnterTimestamp",
             "telegram-capture-watch.service"],
            capture_output=True, text=True, timeout=10)
        raw = (r.stdout or "").strip().lstrip("@")
        if raw.isdigit():
            age_min = round(max(0.0, time.time() - int(raw)) / 60.0, 2)
    except (ValueError, OSError):
        age_min = None
    return {"active": active, "heartbeat_ts": hb.get("ts"), "active_age_min": age_min}


def evaluate_health(watch_active: str, heartbeat_age_min: float | None,
                    ingest_age_min: float | None, queue_total: int,
                    max_ingest_min: float | None = None,
                    hb_max_min: float | None = None,
                    watch_age_min: float | None = None,
                    heartbeat_grace_min: float | None = None) -> tuple[str, list[str]]:
    """Чистое правило: ok | degraded + причины (молчание watch = сигнал).

    heartbeat:missing не флагается в grace-окне (служба только что стартовала —
    первый heartbeat пишется в течение 60с) — иначе стартовая ложная тревога.
    """
    reasons: list[str] = []
    if watch_active != "active":
        reasons.append(f"watch:{watch_active}")
    hb_lim = HEARTBEAT_MAX_MIN if hb_max_min is None else hb_max_min
    ing_lim = MAX_INGEST_MIN if max_ingest_min is None else max_ingest_min
    grace = HEARTBEAT_GRACE_MIN if heartbeat_grace_min is None else heartbeat_grace_min
    if heartbeat_age_min is None:
        if watch_age_min is not None and watch_age_min <= grace:
            pass  # grace-окно старта
        else:
            reasons.append("heartbeat:missing")
    elif heartbeat_age_min > hb_lim:
        reasons.append(f"heartbeat:{heartbeat_age_min:.0f}min")
    if ingest_age_min is None:
        reasons.append("ingest:never")
    elif ingest_age_min > ing_lim:
        reasons.append(f"ingest:{ingest_age_min:.0f}min")
    return ("ok" if not reasons else "degraded"), reasons


def _send_alert(now: datetime, line: dict) -> dict:
    """Письмо ИПТ об деградации (дедуп 1 час). Возвращает {alerted, error?}."""
    ap = alert_state_path()
    prev = _read_json(ap) or {}
    last = prev.get("last_alert_ts")
    if last:
        try:
            prev_ts = datetime.fromisoformat(last)
            if prev_ts.tzinfo is None:
                prev_ts = prev_ts.replace(tzinfo=timezone.utc)
            if (now - prev_ts).total_seconds() < ALERT_DEDUP_SEC:
                return {"alerted": False, "skipped": "dedup"}
        except ValueError:
            pass

    ref = f"tc-health-alert-{now.strftime('%Y%m%dT%H%M')}"
    bit = "\n".join([
        "## СДЕЛАНО",
        "",
        "**Health-сигнал telegram-capture (деградация слоя):**",
        "",
        "```text",
        f"status: {line['status']}",
        f"watch: {line['watch_active']}",
        f"heartbeat: {line['heartbeat_age_min']} мин",
        f"ingest: {line['ingest_age_min']} мин",
        f"queue: {line['queue']}",
        f"reasons: {', '.join(line['reasons'])}",
        "```",
        "",
        "Автосигнал таймера `telegram-capture-health.timer` (ИЦ, нижний уровень).",
        "",
        "## ЗАБЛОКИРОВАНО",
        "",
        "- Ничего.",
        "",
        "## ЖДЁТ",
        "",
        "- Действий, если это меняет стык; иначе — к сведению.",
        "",
    ])
    letter = state_dir() / "health-alert.md"
    letter.parent.mkdir(parents=True, exist_ok=True)
    letter.write_text(bit, encoding="utf-8")
    title = f"ИЦ → ИПТ: health telegram-capture degraded ({', '.join(line['reasons'])[:80]})"
    try:
        r = subprocess.run(
            ["bash", SHIP_MAIL, "send", "--to", HEALTH_TO, "--from", HEALTH_FROM,
             "--title", title, "--ref", ref, "--file", str(letter)],
            capture_output=True, text=True, timeout=60)
        ok = r.returncode == 0
        err = None if ok else ((r.stderr or r.stdout).strip()[-200:] or f"rc={r.returncode}")
    except Exception as exc:  # noqa: BLE001
        ok, err = False, f"{type(exc).__name__}: {exc}"
    if ok:
        _write_json(ap, {"last_alert_ts": now.isoformat(), "ref": ref,
                         "reasons": line["reasons"]})
    return {"alerted": ok, "ref": ref, **(dict(error=err) if err else {})}


# --- Команды -----------------------------------------------------------------

def cmd_run(_args) -> int:
    now = datetime.now(timezone.utc)
    now_iso = now.isoformat()
    batch_id = now.strftime("%Y%m%dT%H%M%SZ")
    stats = classify_new(batch_id, now_iso)
    queue_total = len(inbox_queue.load())
    classified_total = len(classified_ids())
    st = _read_json(state_path()) or {}
    st.update({
        "last_run": now_iso,
        "batch": batch_id,
        "queue_total": queue_total,
        "classified_total": classified_total,
        "processed_last": stats["processed"],
        "unknown_last": stats["unknown"],
        "failed_last": stats["failed"],
        "classifier_version": stats.get("classifier_version") or classify.classifier_version(),
    })
    _write_json(state_path(), st)
    print(json.dumps({"ok": True, "batch": batch_id, "queue_total": queue_total,
                      "classified_total": classified_total, **stats},
                     ensure_ascii=False))
    return 0


def cmd_health(_args) -> int:
    now = datetime.now(timezone.utc)
    now_epoch = now.timestamp()
    st = _read_json(state_path()) or {}
    ingest_age, ing_wake = awake_corrected_age(
        _age_min(st.get("last_run"), now), st.get("last_run"), now_epoch)
    queue_total = len(inbox_queue.load())
    w = watch_status()
    hb_age, hb_wake = awake_corrected_age(
        _age_min(w["heartbeat_ts"], now),
        str(w["heartbeat_ts"]) if w.get("heartbeat_ts") else None, now_epoch)
    status, reasons = evaluate_health(w["active"], hb_age, ingest_age, queue_total,
                                      watch_age_min=w.get("active_age_min"))
    line = {
        "ts": now.isoformat(),
        "status": status,
        "watch_active": w["active"],
        "watch_age_min": w.get("active_age_min"),
        "heartbeat_age_min": hb_age,
        "ingest_age_min": ingest_age,
        "queue": queue_total,
        "processed_last": st.get("processed_last"),
        "unknown_last": st.get("unknown_last"),
        "reasons": reasons,
    }
    if ing_wake or hb_wake:
        # Окно сна видно в строке: деградация после пробуждения погашена
        line["suspend_corrected"] = {
            "ingest_wake": (datetime.fromtimestamp(ing_wake, timezone.utc).isoformat()
                            if ing_wake else None),
            "heartbeat_wake": (datetime.fromtimestamp(hb_wake, timezone.utc).isoformat()
                               if hb_wake else None),
        }
    _append_line(telemetry_path(), line)
    if status == "degraded":
        line["alert"] = _send_alert(now, line)
    print(json.dumps(line, ensure_ascii=False))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Батч-ингест telegram-capture (очередь → classify → classified.jsonl)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("run", help="классифицировать новые записи очереди")
    sub.add_parser("health", help="health-контроль watch heartbeat + свежесть ингеста")
    args = ap.parse_args()
    if args.cmd == "run":
        return cmd_run(args)
    return cmd_health(args)


if __name__ == "__main__":
    sys.exit(main())
