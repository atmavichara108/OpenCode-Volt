"""Тесты ingest.py — классификация очереди в записи стыка ИПТ + health-правило."""
import json
from datetime import datetime, timedelta, timezone

import ingest
import inbox_queue as queue


def _post(mid, text, topic="Софт"):
    return {"message_id": mid, "topic": topic, "text": text, "date": "",
            "link": f"https://t.me/inbox_tools/{mid}", "media_type": "none",
            "sender_name": "", "topic_id": 2, "source": "watch",
            "received_at": "2026-12-21T00:00:00+00:00", "sha256_text": "x"}


def test_classification_record_unknown_is_low():
    r = ingest.classification_record({"message_id": 1, "category": "unknown"}, "abc123", "t")
    assert r == {"message_id": 1, "category": "unknown", "confidence": "low",
                 "unknown": True, "classifier_version": "abc123", "classified_at": "t"}
    r2 = ingest.classification_record({"message_id": 2, "category": "dotfiles"}, "abc123", "t")
    assert r2["confidence"] == "high" and r2["unknown"] is False


def test_classify_new_writes_records_meta_and_dedup(tmp_path):
    qp = tmp_path / "inbox_queue.jsonl"
    out = tmp_path / "inbox_queue_classified.jsonl"
    queue.append([
        _post(1, "https://github.com/foo/bar CLI утилита для терминала"),
        _post(2, "Рецепт домашнего борща на зиму: свекла, капуста", topic="Разное"),
    ], path=qp)

    st = ingest.classify_new("b1", "2026-12-21T00:10:00+00:00", queue_path=qp, out_path=out)
    assert st["processed"] == 2 and st["pending_total"] == 2 and st["failed"] == 0
    lines = [json.loads(l) for l in out.read_text(encoding="utf-8").splitlines() if l.strip()]
    recs = [l for l in lines if "_meta" not in l]
    metas = [l["_meta"] for l in lines if "_meta" in l]
    assert len(recs) == 2 and len(metas) == 1
    assert metas[0]["batch"] == "b1" and metas[0]["processed"] == 2
    for r in recs:
        assert set(r) == {"message_id", "category", "confidence", "unknown",
                          "classifier_version", "classified_at"}
        assert r["unknown"] == (r["confidence"] == "low")
    by_id = {r["message_id"]: r for r in recs}
    assert by_id[2]["category"] == "unknown" and by_id[2]["unknown"] is True

    # повторный прогон — новых нет, файл не растёт
    before = out.read_text(encoding="utf-8")
    st2 = ingest.classify_new("b2", "2026-12-21T00:20:00+00:00", queue_path=qp, out_path=out)
    assert st2["processed"] == 0 and st2["pending_total"] == 0
    assert out.read_text(encoding="utf-8") == before


def test_evaluate_health_ok_and_degraded():
    status, reasons = ingest.evaluate_health("active", 0.5, 3.0, 4)
    assert status == "ok" and reasons == []

    status, reasons = ingest.evaluate_health("failed", 0.5, 3.0, 4)
    assert status == "degraded" and "watch:failed" in reasons

    status, reasons = ingest.evaluate_health("active", 15.0, 3.0, 4)
    assert status == "degraded" and any(r.startswith("heartbeat:") for r in reasons)

    status, reasons = ingest.evaluate_health("active", None, 60.0, 4)
    assert status == "degraded" and "heartbeat:missing" in reasons
    assert any(r.startswith("ingest:") for r in reasons)


def test_health_writes_telemetry_and_alerts_on_degraded(tmp_path, monkeypatch):
    monkeypatch.setenv("CAPTURE_STATE_DIR", str(tmp_path / "state"))
    monkeypatch.setenv("CAPTURE_TELEMETRY", str(tmp_path / "telemetry.jsonl"))
    monkeypatch.setenv("CAPTURE_QUEUE", str(tmp_path / "inbox_queue.jsonl"))
    calls = []
    monkeypatch.setattr(ingest, "watch_status",
                        lambda: {"active": "active", "heartbeat_ts": "2020-01-01T00:00:00+00:00"})
    monkeypatch.setattr(ingest, "_send_alert", lambda now, line: calls.append(line) or {"alerted": True})

    rc = ingest.cmd_health(None)
    assert rc == 0
    lines = [json.loads(l) for l in (tmp_path / "telemetry.jsonl").read_text().splitlines()]
    assert len(lines) == 1 and lines[0]["status"] == "degraded"
    assert calls and calls[0]["status"] == "degraded"


def test_evaluate_health_heartbeat_missing_grace_on_fresh_start():
    # watch только стартовал (0.5 мин) — heartbeat ещё не записан → не деградация
    status, reasons = ingest.evaluate_health("active", None, 3.0, 4, watch_age_min=0.5)
    assert status == "ok" and reasons == []
    # watch работает давно, а heartbeat нет → деградация
    status, reasons = ingest.evaluate_health("active", None, 3.0, 4, watch_age_min=10.0)
    assert status == "degraded" and "heartbeat:missing" in reasons
