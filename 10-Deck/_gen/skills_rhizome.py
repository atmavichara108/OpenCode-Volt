#!/usr/bin/env python3
"""Generate skills rhizome canvases from the machine catalog.

Source of truth: /home/rudra/dotfiles/docs/skills/catalog.json
Usage template (optional facts): skills-rhizome-usage.json
Full evolution snapshots (optional): skills-rhizome-history.json
"""
import argparse
import csv
import json
from pathlib import Path

DEFAULT_SOURCE = Path("/home/rudra/dotfiles/docs/skills/catalog.json")
DEFAULT_USAGE = Path("/home/rudra/dotfiles/docs/skills/usage-1209.csv")
DECK_DIR = Path(__file__).resolve().parents[1]

LAYER_COLOR = {
    "global": "1",
    "dotfiles": "2",
    "vault": "3",
    "ssa": "4",
    "ekstasis": "5",
    "dead": "6",
}

LAYER_TITLE = {
    "global": "01 · Общий слой",
    "dotfiles": "02 · Dotfiles",
    "vault": "03 · Волт",
    "ssa": "04 · SSA",
    "ekstasis": "05 · Экстазис",
    "dead": "06 · Мёртвые копии",
}


def short(text, limit=130):
    text = " ".join(text.split())
    return text[: limit - 1] + "..." if len(text) > limit else text


def node(nid, text, x, y, w, h, color=None):
    n = {"id": nid, "type": "text", "text": text, "x": x, "y": y, "width": w, "height": h}
    if color:
        n["color"] = color
    return n


def group(nid, label, x, y, w, h, color=None):
    n = {"id": nid, "type": "group", "label": label, "x": x, "y": y, "width": w, "height": h}
    if color:
        n["color"] = color
    return n


def edge(eid, frm, to, label=None):
    e = {"id": eid, "fromNode": frm, "toNode": to}
    if label:
        e["label"] = label
    return e


def load_data(source):
    data = json.loads(Path(source).read_text(encoding="utf-8"))
    skills = data["skills"]
    # Каталог живёт в двух редакциях: старая — dead_copies (копии с sha),
    # новая — symlinked_copies (симлинки: путь + цель). Нормализуем к одному виду.
    dead = []
    for d in (data.get("dead_copies") or []):
        dead.append({
            "name": d.get("name") or Path(d.get("path", "?")).parent.name,
            "path": d.get("path", "-"),
            "sha256_12": d.get("sha256_12", "-"),
            "kind": "мёртвая копия",
        })
    for d in (data.get("symlinked_copies") or []):
        p = d.get("path", "-")
        dead.append({
            "name": Path(p).name or p,
            "path": p,
            "sha256_12": "-",
            "kind": "симлинк на общий слой",
            "target": d.get("target", "-"),
        })
    return data, skills, dead


def load_usage(path):
    """Load usage facts from CSV (ts_utc,session_id,skill) or JSON map."""
    if not path or not Path(path).exists():
        return {}
    text_path = Path(path)
    if text_path.suffix.lower() == ".csv":
        rows = list(csv.DictReader(text_path.read_text(encoding="utf-8").splitlines()))
        out = {}
        for row in rows:
            name = (row.get("skill") or "").strip()
            if not name:
                continue
            item = out.setdefault(name, {"calls": 0, "sessions": set(), "last": ""})
            item["calls"] += 1
            item["sessions"].add((row.get("session_id") or "").strip())
            item["last"] = (row.get("ts_utc") or "").strip() or item["last"]
        for item in out.values():
            item["agents"] = sorted(x for x in item.pop("sessions") if x)
        return out
    return json.loads(text_path.read_text(encoding="utf-8"))


def minimal_canvas(data, skills, dead):
    nodes = []
    edges = []
    nodes.append(node(
        "legend",
        "## Ризома скиллов — минимальный вариант\n\n"
        "Источник: `docs/skills/catalog.json`\n"
        "Синтез каталога: " + data.get("generated", "не указан") + "\n"
        "Дата карты: 2026-12-09\n"
        "Нет фактов вызовов — метка «вызовов: нет факта».",
        0, -240, 460, 190, "6",
    ))

    y = 0
    nid = 0
    for layer in ["global", "dotfiles", "vault", "ssa", "ekstasis", "dead"]:
        if layer == "dead":
            items = [
                {
                    "name": d["name"],
                    "layer": "dead",
                    "description": d.get("target") or d["path"],
                    "path": d["path"],
                    "size": "-",
                    "sha256_12": d.get("sha256_12", "-"),
                    "kind": d.get("kind", "мёртвая копия"),
                }
                for d in dead
            ]
        else:
            items = [s for s in skills if s["layer"] == layer]
        if not items:
            continue
        gid = "layer-" + layer
        nodes.append(group(gid, LAYER_TITLE.get(layer, layer), 0, y, 1560, 420, LAYER_COLOR[layer]))
        for idx, s in enumerate(items):
            col = idx % 6
            row = idx // 6
            nid += 1
            sid = "s%d" % nid
            text = (
                "**" + s["name"] + "**\n\n"
                + "Слой: " + s["layer"] + "\n"
                + "Статус: " + ("мёртвая копия" if layer == "dead" else "рабочий") + "\n"
                + "Назначение: " + short(s.get("description", "-"), 96) + "\n"                + "Путь: " + s.get("path", "-") + "\n"
                + "sha/12: " + s.get("sha256_12", "-")
            )
            nodes.append(node(sid, text, 240 + col * 260, y + 80 + row * 170, 240, 150, LAYER_COLOR[layer]))
            edges.append(edge("e%d" % nid, gid, sid, "слой"))
        y += 460
    return {"nodes": nodes, "edges": edges}


def full_canvas(data, skills, dead, usage, history, usage_evidence=""):
    nodes = []
    edges = []
    nodes.append(node(
        "legend",
        "## Ризома скиллов — полный вариант\n\n"
        "Источник: `docs/skills/catalog.json`\n"
        "Синтез каталога: " + data.get("generated", "не указан") + "\n"
        "Дата карты: 2026-12-09\n"
        "Использование: " + usage_evidence + "\n"
        "Без факта — «нет факта», не выдумка.",
        0, -260, 480, 200, "6",
    ))

    y = 0
    nid = 0
    for idx, s in enumerate(skills):
        col = idx % 5
        row = idx // 5
        nid += 1
        sid = "c%d" % nid
        x = 40 + col * 360
        text = (
            "**" + s["name"] + "**\n\n"
            + "Слой: " + s["layer"] + "\n"
            + "Статус: " + ("мёртвая копия" if s["layer"] == "dead" else "рабочий") + "\n"
            + "Назначение: " + short(s.get("description", "-"), 150) + "\n"
            + "Путь: " + s.get("path", "-") + "\n"
            + "Размер: " + str(s.get("size", "-")) + " / sha/12: " + s.get("sha256_12", "-")
        )
        nodes.append(node(sid, text, x, y + 70 + row * 260, 340, 230, LAYER_COLOR.get(s["layer"], "1")))

        u = usage.get(s["name"])
        utxt = "**" + s["name"] + " — использование**\n\n"
        if u:
            utxt += "Вызовов: " + str(u.get("calls", "-")) + "\n"
            utxt += "Сессий: " + str(len(u.get("agents", []))) + "\n"
            if u.get("last"):
                utxt += "Последний: " + u["last"] + "\n"
            utxt += "Источник: " + (u.get("evidence") or usage_evidence or "не указан")
        else:
            utxt += "Вызовов: 0 по живой таблице\n\nНоль — это ноль вызовов инструмента; применение без вызова не логируется.\nИсточник: " + (usage_evidence or "не указан")
        uid = "u%d" % nid
        nodes.append(node(uid, utxt, x, y + 900, 340, 200, "6"))
        edges.append(edge("cu%d" % nid, sid, uid, "использование"))

        h = history.get(s["name"], [])
        htxt = "**" + s["name"] + " — эволюция**\n\n"
        if h:
            htxt += "Снимков: " + str(len(h)) + "\n"
            for snap in h:
                htxt += "- " + snap.get("date", "?") + ": " + snap.get("event", "снимок") + "\n"
        else:
            htxt += "Снимков: 1 текущий\nСтарых снимков нет: только настоящий каталог."
        hid = "h%d" % nid
        nodes.append(node(hid, htxt, x, y + 1140, 340, 190, "5"))
        edges.append(edge("ch%d" % nid, sid, hid, "эволюция"))

    for j, d in enumerate(dead):
        did = "d%d" % j
        text = (
            "**" + d.get("kind", "мёртвая копия") + " · " + d["name"] + "**\n\n"
            + "Путь: " + d["path"] + "\n"
            + ("Цель: " + d["target"] + "\n" if d.get("target") else "")
            + "sha/12: " + d["sha256_12"]
        )
        nodes.append(node(did, text, 40 + (j % 5) * 360, y + 1420 + (j // 5) * 170, 340, 160, "6"))

    known = {s["name"] for s in skills}
    extras = [name for name in usage if name not in known]
    if extras:
        gid = "external-usage"
        nodes.append(group(gid, "07 · Внешние встроенные скиллы", 0, y + 1660, 1840, 300, "4"))
        for j, name in enumerate(sorted(extras)):
            u = usage[name]
            did = "x%d" % j
            text = (
                "**" + name + "**\n\n"
                + "Слой: внешний, каталогом не управляется\n"
                + "Вызовов: " + str(u.get("calls", "-")) + "\n"
                + "Источник: " + (u.get("evidence") or usage_evidence or "не указан")
            )
            nodes.append(node(did, text, 40 + (j % 5) * 360, y + 1720, 340, 220, "4"))
            edges.append(edge("xe%d" % j, gid, did, "внешний"))

    return {"nodes": nodes, "edges": edges}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(DEFAULT_SOURCE))
    ap.add_argument("--out-dir", default=str(DECK_DIR))
    ap.add_argument("--usage", default=str(DEFAULT_USAGE))
    ap.add_argument("--usage-label", default="живая таблица session_part (V2), 26.11–09.12")
    ap.add_argument("--history", default="")
    args = ap.parse_args()

    data, skills, dead = load_data(args.source)
    usage = load_usage(args.usage)
    history = json.loads(Path(args.history).read_text(encoding="utf-8")) if args.history and Path(args.history).exists() else {}

    out = Path(args.out_dir)
    (out / "skills-rhizome-minimal.canvas").write_text(
        json.dumps(minimal_canvas(data, skills, dead), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (out / "skills-rhizome.canvas").write_text(
        json.dumps(full_canvas(data, skills, dead, usage, history, args.usage_label), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print("skills:", len(skills), "dead:", len(dead))
    print("written:", out / "skills-rhizome-minimal.canvas")
    print("written:", out / "skills-rhizome.canvas")


if __name__ == "__main__":
    main()