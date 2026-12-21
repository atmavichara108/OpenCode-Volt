#!/usr/bin/env python3
"""apps-registry — interactable read-only CLI по реестру сторонних приложений.

Факты: 01-Reference/apps-registry.md (человеческий канон).
Проверки: только machine-checkable поля (существование файлов, pacman -Q,
systemctl is-enabled/is-active); статусы в markdown не меняет, писем не шлёт.

Команды:
  list            — таблица APP-NNN (id, имя, статус)
  show APP-001    — полная строка реестра + checks
  check           — сверка, exit 0 ok / 2 расхождение / 1 ошибка ввода
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

VAULT = Path(__file__).resolve().parents[2]
REGISTRY = VAULT / "01-Reference" / "apps-registry.md"
STATE = Path.home() / ".local/state/apps-registry/last-check.json"
HOME = Path.home()

# Проверки привязаны к id строки: (kind, аргумент, ожидание).
CHECKS: dict[str, list[tuple[str, str, str]]] = {
    "APP-001": [
        ("file", str(HOME / "Applications/Aquilum_0.4.5_amd64_5eed98f85caa41e3252f233af88af7f5.AppImage"), "present"),
        ("file", str(HOME / ".local/bin/aquilum"), "present"),
        ("unit-enabled", "aquilum-desktop-sync.path", "enabled"),
        ("unit-active", "aquilum-desktop-sync.path", "active"),
    ],
    "APP-002": [
        ("file", "/opt/Openscreen/openscreen", "present"),
        ("pacman", "openscreen", "2.4.2-1"),
    ],
    "APP-003": [
        ("file", str(HOME / "Applications/Obsidian-1.15.1_813b9fc2c7572e746ab48626e09b5119.AppImage"), "present"),
    ],
    "APP-004": [
        ("file", str(HOME / "Applications/Buzz_0.4.26_amd64_a24f126573ee71601b41c7f2fd3a3849.AppImage"), "present"),
    ],
    "APP-005": [
        ("file", str(HOME / "Applications/LM-Studio-0.4.0-18-x64.AppImage"), "present"),
    ],
    "APP-009": [
        ("file", str(HOME / ".local/bin/tuios"), "present"),
        ("version", str(HOME / ".local/bin/tuios"), "0.13.3"),
    ],
}


def split_cells(line: str) -> list[str]:
    """Split a markdown table row on unescaped pipes (\\| is literal inside a cell)."""
    body = line.strip().strip("|")
    parts: list[str] = []
    buf: list[str] = []
    i = 0
    while i < len(body):
        ch = body[i]
        if ch == "\\" and i + 1 < len(body) and body[i + 1] == "|":
            buf.append("|")
            i += 2
            continue
        if ch == "|":
            parts.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
        i += 1
    parts.append("".join(buf).strip())
    return parts


def clean(value: str) -> str:
    """Strip markdown decoration (bold/backticks) for a stable status/name."""
    return value.replace("**", "").replace("`", "")


def rows() -> list[dict[str, str]]:
    text = REGISTRY.read_text(encoding="utf-8")
    out = []
    for line in text.splitlines():
        if not re.match(r"^\| APP-\d+", line):
            continue
        cells = split_cells(line)
        if len(cells) < 8:
            continue
        cells = [clean(c) for c in cells]
        out.append({"id": cells[0], "name": cells[1], "role": cells[2],
                    "install": cells[3], "mod": cells[4], "source": cells[5],
                    "status": cells[6], "evidence": cells[7]})
    return out


def run(kind: str, arg: str) -> str:
    if kind == "file":
        return "present" if Path(arg).exists() else "missing"
    if kind == "version":
        p = subprocess.run([arg, "--version"], capture_output=True, text=True)
        m = re.search(r"version\s+(\d+\.\d+\.\d+)", p.stdout + p.stderr)
        return m.group(1) if m else "unknown"
    if kind == "pacman":
        p = subprocess.run(["pacman", "-Q", arg], capture_output=True, text=True)
        return p.stdout.strip().split(" ")[-1] if p.returncode == 0 else "absent"
    if kind in ("unit-enabled", "unit-active"):
        # systemctl verbs are `is-enabled` / `is-active` (no leading --).
        verb = "is-enabled" if kind == "unit-enabled" else "is-active"
        p = subprocess.run(["systemctl", "--user", verb, arg], capture_output=True, text=True)
        return p.stdout.strip() or "unknown"
    return "unsupported"


def check() -> tuple[int, dict]:
    results = {}
    bad = 0
    for row in rows():
        checks = []
        for kind, arg, expected in CHECKS.get(row["id"], []):
            actual = run(kind, arg)
            ok = actual == expected
            checks.append({"kind": kind, "arg": arg, "expected": expected,
                           "actual": actual, "ok": ok})
            if not ok:
                bad += 1
        results[row["id"]] = {"name": row["name"], "status": row["status"], "checks": checks}
    payload = {"registry": str(REGISTRY.relative_to(VAULT)), "rows": len(results),
               "checks_failed": bad, "results": results}
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"apps-registry: {len(results)} строк, проверок {sum(len(v['checks']) for v in results.values())}, расхождений {bad}")
    for key, val in results.items():
        for c in val["checks"]:
            if not c["ok"]:
                print(f"  MISMATCH {key} {c['kind']} {c['arg']}: ожидалось {c['expected']}, получено {c['actual']}")
    print(f"state: {STATE}")
    return (2 if bad else 0), payload


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    sub.add_parser("check")
    show = sub.add_parser("show")
    show.add_argument("id")
    args = ap.parse_args()
    try:
        data = rows()
    except OSError as exc:
        print(f"apps-registry: не прочитан реестр: {exc}", file=sys.stderr)
        return 1
    if args.cmd == "list":
        for r in data:
            print(f"{r['id']}\t{r['status']}\t{r['name'][:48]}")
        return 0
    if args.cmd == "show":
        match = [r for r in data if r["id"] == args.id]
        if not match:
            print(f"apps-registry: строка {args.id} не найдена", file=sys.stderr)
            return 1
        r = match[0]
        for key, value in r.items():
            print(f"{key}: {value}")
        for kind, arg, expected in CHECKS.get(args.id, []):
            print(f"check: {kind} {arg} == {expected} → {run(kind, arg)}")
        return 0
    return check()[0]


if __name__ == "__main__":
    raise SystemExit(main())
