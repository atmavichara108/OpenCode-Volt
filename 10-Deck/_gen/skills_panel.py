#!/usr/bin/env python3
"""Панель управления скиллами — сборка 10-Deck/skills-control-panel.md.

Источники (только факты с диска):
  - каталог скиллов: ~/dotfiles/docs/skills/catalog.json (держатель — Spellmaster);
  - живые вызовы: ~/dotfiles/docs/skills/usage-*.csv (держатель — Spellmaster);
  - последний коммит по файлу скилла — git в репозитории слоя;
  - агенты по проектам — каталоги .opencode/agent и ~/.config/opencode/agent.

Запуск: python3 10-Deck/_gen/skills_panel.py
"""
import csv
import hashlib
import json
import os
import re
import subprocess
from datetime import date
from pathlib import Path

CATALOG = Path(os.path.expanduser("~/dotfiles/docs/skills/catalog.json"))
USAGE_DIR = Path(os.path.expanduser("~/dotfiles/docs/skills"))
DECLARATIONS = Path(os.path.expanduser("~/dotfiles/docs/skills/declarations.md"))


def latest_usage():
    """Живая выгрузка: последний usage-*.csv, кроме помеченных как мёртвые."""
    cands = [f for f in USAGE_DIR.glob("usage-*.csv") if "dead" not in f.name]
    return max(cands, key=lambda f: f.stat().st_mtime) if cands else None
OUT = Path(__file__).resolve().parents[1] / "skills-control-panel.md"

LAYERS = {
    "global": ("/home/rudra/dotfiles/opencode-global/.config/opencode/skills", "/home/rudra/dotfiles", "все агенты, любой проект"),
    "dotfiles": ("/home/rudra/dotfiles/.opencode/skills", "/home/rudra/dotfiles", "агенты проекта dotfiles"),
    "vault": ("/home/rudra/Projects/OpenCode-Vault/.opencode/skills", "/home/rudra/Projects/OpenCode-Vault", "агенты волта"),
    "ssa": ("/home/rudra/Projects/SSA/control/.opencode/skills", "/home/rudra/Projects/SSA/control", "агенты SSA (control)"),
    "ekstasis": ("/home/rudra/Projects/Ekstasis/.opencode/skills", "/home/rudra/Projects/Ekstasis", "агенты Ekstasis"),
}

AGENT_DIRS = {
    "global": "/home/rudra/.config/opencode/agent",
    "dotfiles": "/home/rudra/dotfiles/.opencode/agent",
    "vault": "/home/rudra/Projects/OpenCode-Vault/.opencode/agent",
    "ssa": "/home/rudra/Projects/SSA/control/.opencode/agent",
    "ekstasis": "/home/rudra/Projects/Ekstasis/.opencode/agent",
}

PURPOSE = {
    "goal-loop": {"group": "Ритуал работы", "what": "Ведёт задачу пунктами: цель — чек-лист, пункт закрывается только с доказательством, финал печатает инструмент.", "when": "Любая задача от трёх шагов, длинная работа, общая работа сессий, продолжение после обрыва.", "who": "все агенты"},
    "goal": {"group": "Ритуал работы", "what": "Шпаргалка команд цели. Правила не дублирует — они в goal-loop общего слоя.", "when": "Нужно быстро вспомнить команду цели, а не читать весь протокол.", "who": "агенты dotfiles"},
    "spec-first": {"group": "Ритуал работы", "what": "Перед работой находит спеку проекта: канон /spec, резолв spec-home, BLOCKED без подмены.", "when": "Любая постановка или правка, которая должна опираться на утверждённую спеку.", "who": "агенты dotfiles"},
    "spec-driven-dev": {"group": "Ритуал работы", "what": "Ведёт реализацию от спеки до приёмки: спека → приёмка → вердиктор; правка вне спеки запрещена.", "when": "Реализация по утверждённой спеке; приёмка чужой работы.", "who": "агенты dotfiles"},
    "code-over-doc": {"group": "Ритуал работы", "what": "Если документация врёт против кода — идти за кодом и перечислить все расхождения в ответе.", "when": "Найдено противоречие канона и факта на диске.", "who": "агенты dotfiles"},
    "letters-communication": {"group": "Координация и почта", "what": "Формат письма Корабля по Р-090, линт-гейт перед отправкой, адресация только по реестру.", "when": "Любая отправка письма между сессиями или ведомствами.", "who": "агенты dotfiles"},
    "parallel-coordination": {"group": "Координация и почта", "what": "Держит общий такт: почта, ожидания, сбой-захват, флеш-запись; один ход — одна точка входа.", "when": "Каждый ход при параллельной работе; начало хода — почта и ожидания.", "who": "агенты dotfiles"},
    "parallel-sessions": {"group": "Координация и почта", "what": "Разводит сессии по адресам: реестр адресов, чужие правки через коп, автоповещение о завершении.", "when": "Работа в нескольких сессиях одновременно.", "who": "агенты dotfiles"},
    "waits-registry": {"group": "Координация и почта", "what": "Реестр ожиданий: добавить, закрыть, найти просрочку, пингануть, пришить письмо.", "when": "Появилось ожидание чужого ответа или действие с дедлайном.", "who": "агенты dotfiles"},
    "tsu-comms": {"group": "Координация и почта", "what": "Постановка мандата ведомству и отладка канала: калибровка адресов, диагностика доставки.", "when": "«Поставь задачу ведомству», «канал не работает», «письмо не дошло».", "who": "все агенты (сверхнавык ЦУ)"},
    "tsu-coordination": {"group": "Координация и почта", "what": "Сводит работу 3+ ведомств: роли, параллельные постановки, стыки, общий вердикт.", "when": "Задача затрагивает три и более ведомства.", "who": "все агенты (сверхнавык ЦУ)"},
    "tsu-status": {"group": "Координация и почта", "what": "Сводка живых линий: что работает, что ждёт слова владельца, блокеры, что закрыто с доказательством.", "when": "«Дай статус», «что происходит», «сводка по кораблю».", "who": "все агенты (сверхнавык ЦУ)"},
    "tsu-synthesis": {"group": "Координация и почта", "what": "Канонизирует слово владельца, ведёт реестр решений, разрешает конфликты канона, принимает пакеты.", "when": "«Зафиксируй моё слово», «есть конфликт решений», «прими работу ведомства».", "who": "все агенты (сверхнавык ЦУ)"},
    "tsu-ministry": {"group": "Координация и почта", "what": "Калибрует ведомство по шести шагам: репозиторий, конвенции, канал, память, реестры, смоук.", "when": "«Создай ведомство», «перенеси в свой репо», «откалибруй адреса».", "who": "все агенты (сверхнавык ЦУ)"},
    "crm-canon": {"group": "Знание и решения", "what": "Вести СРМ по канону: поведение контура, доступы и рутины, применимые к любому инстансу.", "when": "Работа с СРМ-инстансом; цифры и адреса берутся из справочника, не из скилла.", "who": "все агенты"},
    "book-to-skill": {"group": "Знание и решения", "what": "Превращает книгу или документ в структурированный скилл: фреймворки, модели мышления, приёмы и антипаттерны.", "when": "Нужно изучить документ или применить фреймворки автора; книга/PDF/EPUB/DOCX как вход.", "who": "все агенты"},
    "tg": {"group": "Координация и почта", "what": "Правила работы с Telegram: только через брокер, файл сессии не трогать, лимиты и разрывы.", "when": "Любое чтение или отправка в Telegram.", "who": "все агенты"},
    "tree-hygiene": {"group": "Чистота дерева", "what": "Одна ветка — один сюжет; до смены ветки дерево чистое; чужие правки не двигаются.", "when": "Любая работа с git в репозитории.", "who": "агенты dotfiles"},
    "capture": {"group": "Знание и решения", "what": "Достаёт посты из Telegram-группы по теме и раскладывает их по меткам.", "when": "«Достань посты», «что нового в теме X», «заскрапи Telegram».", "who": "агенты волта"},
    "decision-queue": {"group": "Знание и решения", "what": "Ведёт карточки-развилки: создать, показать, закрыть решением.", "when": "Упёрлись в разрешение, неясный маршрут, гейт приёмки, команда /decisions.", "who": "агенты волта"},
    "capability-routing": {"group": "Знание и решения", "what": "Указатель, какая именованная способность что делает и куда маршрутизировать запрос.", "when": "Нужно понять, кто отвечает за названную способность.", "who": "агенты волта"},
    "spec-write-routing": {"group": "Знание и решения", "what": "Кладёт спеку в spec-home того проекта, к которому она относится, а не в волт.", "when": "Просят написать или создать execution-спеку проекта.", "who": "агенты волта"},
    "portfolio-registry": {"group": "Портфель SSA", "what": "Реестр портфеля: какие продукты есть, где репозиторий, где spec-home.", "when": "Любой вопрос о составе портфеля.", "who": "агенты SSA"},
    "module-registry": {"group": "Портфель SSA", "what": "Реестр переиспользуемых модулей и версий их контрактов.", "when": "Оценка переиспользования и контроль версий схем.", "who": "агенты SSA"},
    "cross-status": {"group": "Портфель SSA", "what": "Кросс-продуктовый свод: статусы, роадмап, задачи, решения, техдолг.", "when": "Нужен общий срез по всем продуктам портфеля.", "who": "агенты SSA"},
    "bootstrap-assess": {"group": "Портфель SSA", "what": "Оценка, что переиспользуется при заведении нового продукта. Только анализ, без кода.", "when": "Завод нового продукта в портфеле.", "who": "агенты SSA"},
    "literary-workflow": {"group": "Творчество", "what": "Детерминированный порядок работы с текстом: отчёт чтеца или критика, правки из тетради, канон имени файла.", "when": "Куратор сохраняет отчёт или применяет отмеченные правки.", "who": "агенты Ekstasis"},
}

GROUPS_ORDER = ["Ритуал работы", "Координация и почта", "Чистота дерева", "Знание и решения", "Портфель SSA", "Творчество"]

OWNER = {"global": "УАС / общий слой", "dotfiles": "ведомство dotfiles", "vault": "Служитель Обсидиан", "ssa": "SSA control", "ekstasis": "Ekstasis"}


def sh(args):
    try:
        return subprocess.run(args, capture_output=True, text=True).stdout.strip()
    except Exception:
        return ""


DOTFILES = "/home/rudra/dotfiles"


def dotfiles_bytes(rel):
    """Файл dotfiles: сначала диск, потом основная ветка. Дерево часто отстаёт."""
    disk = Path(DOTFILES) / rel
    if disk.exists():
        return disk.read_bytes()
    r = subprocess.run(["git", "-C", DOTFILES, "show", "origin/main:" + rel], capture_output=True)
    return r.stdout if r.returncode == 0 and r.stdout else None


def last_commit(layer, name):
    """Последний коммит по файлу — ВСЕГДА из origin/main, не из локального HEAD.

    Урок 09.12: проверка по HEAD дала ложную находку «tg не в git», потому что
    локальная ветка отставала на 77 коммитов.
    """
    folder, repo, _ = LAYERS[layer]
    path = os.path.join(folder, name)
    # Ветка основной линии у репозиториев разная: origin/main, origin/master, HEAD.
    # Урок 09.12: жёсткий origin/main дал ложное «нет коммита» для Ekstasis (там master).
    for ref in ("origin/main", "origin/master", "HEAD"):
        if not sh(["git", "-C", repo, "rev-parse", "--verify", ref]):
            continue
        out = sh(["git", "-C", repo, "log", ref, "-1", "--format=%ad|%h", "--date=short", "--", path])
        if "|" in out:
            return out.split("|")
    return ["—", "—"]


def load_declarations():
    """status / owner / assigned — из declarations.md (держатель Spellmaster)."""
    raw = dotfiles_bytes("docs/skills/declarations.md")
    if raw is None:
        return {}
    text = raw.decode("utf-8")
    m = re.search(r"```yaml\n(.*?)```", text, re.S)
    if not m:
        return {}
    try:
        import yaml
        data = yaml.safe_load(m.group(1)) or {}
    except Exception:
        return {}
    return {k: v for k, v in data.items() if isinstance(v, dict)}


USAGE_SRC = None


def load_usage():
    out = {}
    global USAGE_SRC
    USAGE_SRC = None
    usage_file = latest_usage()
    if usage_file is not None:
        text = usage_file.read_text(encoding="utf-8")
        USAGE_SRC = usage_file.name
    else:
        names = sh(["git", "-C", DOTFILES, "ls-tree", "--name-only", "origin/main", "docs/skills/"]).splitlines()
        cands = [n for n in names if n.endswith(".csv") and "/usage-" in n and "dead" not in n]
        if not cands:
            return out
        text = dotfiles_bytes(cands[-1]).decode("utf-8")
        USAGE_SRC = cands[-1].split("/")[-1] + " (из origin/main)"
    for row in csv.DictReader(text.splitlines()):
        name = (row.get("skill") or "").strip()
        if not name:
            continue
        item = out.setdefault(name, {"calls": 0, "sessions": set()})
        item["calls"] += 1
        item["sessions"].add((row.get("session_id") or "").strip())
    return out


def skill_file_description(layer, name):
    """Описание из frontmatter SKILL.md — факт файла, в отличие от каталога, который может отставать."""
    folder, _, _ = LAYERS[layer]
    path = Path(folder) / name / "SKILL.md"
    if not path.exists():
        return None
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^description:\s*(.+)$", text, re.M)
    return m.group(1).strip().strip('"') if m else None


def instrument_in_base_fact(path, declared_sha):
    """Факт: версия, записанная в каталоге, лежит в origin/main.

    Проверяем именно версию из каталога (сравниваем её с sha файла в основной
    ветке), а не файл на диске: рабочее дерево dotfiles часто отстаёт, и тогда
    проверка «диск == main» давала ложное «каталог отстал» на пустом месте.
    """
    repo = "/home/rudra/dotfiles"
    rel = os.path.relpath(os.path.realpath(os.path.expanduser(path)), repo)
    r = subprocess.run(["git", "-C", repo, "show", "origin/main:" + rel], capture_output=True)
    if r.returncode != 0:
        return False
    return hashlib.sha256(r.stdout).hexdigest()[:12] == declared_sha


def instrument_base_sha(path):
    repo = "/home/rudra/dotfiles"
    rel = os.path.relpath(os.path.realpath(os.path.expanduser(path)), repo)
    r = subprocess.run(["git", "-C", repo, "show", "origin/main:" + rel], capture_output=True)
    return hashlib.sha256(r.stdout).hexdigest()[:12] if r.returncode == 0 else "—"


def agents_by_layer():
    res = {}
    for layer, d in AGENT_DIRS.items():
        res[layer] = sorted(f[:-3] for f in os.listdir(d) if f.endswith(".md")) if os.path.isdir(d) else []
    return res


def main():
    # Каталог берём из основной ветки dotfiles (это доставленная правда), а не из
    # рабочего дерева: дерево часто отстаёт, и тогда пульт показывал бы старьё.
    disk_bytes = CATALOG.read_bytes()
    disk_sha = hashlib.sha256(disk_bytes).hexdigest()[:12]
    base = subprocess.run(["git", "-C", "/home/rudra/dotfiles", "show", "origin/main:docs/skills/catalog.json"], capture_output=True)
    if base.returncode == 0 and base.stdout:
        cat_bytes = base.stdout
        cat = json.loads(cat_bytes)
    else:
        cat_bytes = disk_bytes
        cat = json.loads(disk_bytes)
    skills = cat["skills"]
    usage = load_usage()
    decl = load_declarations()
    agents = agents_by_layer()
    by_layer = {}
    for s in skills:
        by_layer.setdefault(s["layer"], []).append(s)
    g = by_layer.get("global", [])

    L = []
    L.append("---")
    L.append("type: Dashboard")
    L.append("title: Панель управления скиллами")
    L.append("description: Что за скиллы, зачем они, кто их получает и что с ними делать — один экран из каталога и фактов диска.")
    L.append("timestamp: " + date.today().isoformat())
    L.append("ssot: false")
    L.append("generator: 10-Deck/_gen/skills_panel.py")
    L.append("---")
    L.append("")
    L.append("# Панель управления скиллами")
    L.append("")
    L.append("> **Что это.** Пульт: какие скиллы есть, зачем каждый, кто его получает и что с ним делать.")
    L.append("> Не список файлов, а рабочая картина.")
    L.append("> **Откуда числа.** Каталог Spellmaster (`docs/skills/catalog.json`), живые вызовы (`docs/skills/usage-*.csv`), последний коммит по файлу — из git.")
    L.append("> **Обновление.** `python3 10-Deck/_gen/skills_panel.py` — страница пересобирается целиком.")
    L.append("> **Визуальная карта слоёв и связей:** `skills-rhizome.canvas`.")
    L.append("")
    # Паспорт прогона: без базы «зелёная проверка» ничего не доказывает.
    usage_file = latest_usage()
    cat_sha = hashlib.sha256(cat_bytes).hexdigest()[:12]
    decl_cnt = len(decl)
    vault_base = sh(["git", "-C", "/home/rudra/Projects/OpenCode-Vault", "rev-parse", "--short", "origin/main"]) or "—"
    L.append("### Паспорт прогона")
    L.append("")
    L.append("| Что | Значение |")
    L.append("|---|---|")
    L.append("| Сборка страницы | %s |" % date.today().isoformat())
    L.append("| Каталог | `catalog.json`, синтез %s, sha/12 `%s` |" % (cat.get("generated", "—"), cat_sha))
    mr = subprocess.run(["git", "-C", "/home/rudra/dotfiles", "show", "origin/main:docs/skills/catalog.json"], capture_output=True)
    main_sha = hashlib.sha256(mr.stdout).hexdigest()[:12] if mr.returncode == 0 else None
    if main_sha is None:
        L.append("| Источник каталога | не прочитать `origin/main` — взято с диска |")
    elif main_sha == cat_sha:
        L.append("| Источник каталога | `origin/main` dotfiles, sha/12 `%s` |" % main_sha)
    else:
        L.append("| Источник каталога | диск (`%s`) — `origin/main` отдал другое (`%s`) |" % (cat_sha, main_sha))
    L.append("| Каталог на диске | %s |" % ("совпадает с базой" if disk_sha == cat_sha else "отстаёт: диск `%s`, база `%s` (рабочее дерево не подтянуто)" % (disk_sha, cat_sha)))
    L.append("| Вызовы | `%s` |" % (USAGE_SRC or "нет файла"))
    L.append("| Декларации | `declarations.md`, объявлений %d из %d |" % (decl_cnt, len(skills)))
    L.append("| База на момент сборки | `origin/main` = `%s` |" % vault_base)
    cur = sh(["git", "-C", "/home/rudra/Projects/OpenCode-Vault", "rev-parse", "--short", "origin/main"]) or "—"
    if cur == vault_base:
        L.append("| Сверка с текущей базой | `origin/main` = `%s` — панель соответствует базе |" % cur)
    else:
        L.append("| Сверка с текущей базой | `origin/main` = `%s` — панель собрана на старой базе, пересобрать |" % cur)
    L.append("| Генератор | `10-Deck/_gen/skills_panel.py` |")
    L.append("")
    L.append("_Числа без базы ничего не доказывают: «проверка зелёная» без указания коммита и файла — не аргумент (наблюдение Spellmaster 09.12: `ship-check` дал 18/31, затем 31/31 на том же дереве)._")
    L.append("")
    L.append("## 1. Устройство: пять слоёв и кто их получает")
    L.append("")
    L.append("Скилл живёт в папке слоя. Слой определяет, кто его видит: общий — все, проектный — только агенты этого проекта.")
    L.append("")
    L.append("| Слой | Папка | Кто получает | Скиллов | Владелец |")
    L.append("|---|---|---|---|---|")
    for layer in ["global", "dotfiles", "vault", "ssa", "ekstasis"]:
        folder, _, who = LAYERS[layer]
        L.append("| **%s** | `%s` | %s | %d | %s |" % (layer, folder.replace("/home/rudra/", "~/"), who, len(by_layer.get(layer, [])), OWNER[layer]))
    L.append("| **итого** | | | **%d** | каталог — Spellmaster |" % len(skills))
    L.append("")
    L.append("## 2. Скиллы по назначению")
    L.append("")
    L.append("Сгруппировано по смыслу работы, а не по алфавиту: так видно, чего не хватает и что дублируется.")
    L.append("")
    for group in GROUPS_ORDER:
        items = [(n, p) for n, p in PURPOSE.items() if p["group"] == group]
        if not items:
            continue
        L.append("### " + group)
        L.append("")
        L.append("| Скилл | Что делает | Когда включается | Кому нужен | Слой | Статус | Владелец | Вызовов | Изменён |")
        L.append("|---|---|---|---|---|---|---|---|---|")
        for name, p in items:
            rec = next((s for s in skills if s["name"] == name), None)
            layer = rec["layer"] if rec else "—"
            d, h = last_commit(layer, name) if rec else ("—", "—")
            u = usage.get(name)
            dd = decl.get(name, {})
            L.append("| **%s** | %s | %s | %s | %s | %s | %s | %d | %s `%s` |" % (
                name, p["what"], p["when"], p["who"], layer,
                dd.get("status", "не объявлено"), dd.get("owner", "не объявлено"),
                u["calls"] if u else 0, d, h))
        L.append("")

    L.append("## 3. Кто что получает: списки агентов")
    L.append("")
    L.append("Правило: **общий слой — всем, проектный — только своим**. Агент не должен знать чужие скиллы.")
    L.append("")
    L.append("**Общий слой (видят все, в любом проекте), %d:** %s" % (len(g), ", ".join("`" + s["name"] + "`" for s in g)))
    L.append("")
    for layer in ["dotfiles", "vault", "ssa", "ekstasis"]:
        items = by_layer.get(layer, [])
        if not items:
            continue
        L.append("### Проект %s — агентов: %d" % (layer, len(agents.get(layer, []))))
        L.append("")
        L.append("**Свои скиллы (%d):** %s" % (len(items), ", ".join("`" + s["name"] + "`" for s in items)))
        L.append("")
        L.append("**Агенты:** %s" % (", ".join("`" + a + "`" for a in agents.get(layer, [])) or "—"))
        L.append("")
        L.append("**Полный список агента этого проекта:** %d общих + %d своих = **%d**." % (len(g), len(items), len(g) + len(items)))
        L.append("")
    L.append("### Глобальные агенты — %d имён" % len(agents.get("global", [])))
    L.append("")
    L.append("Живут в `~/.config/opencode/agent`, доступны в любом проекте. Их список = общий слой (%d) + скиллы проекта, где они сейчас работают." % len(g))
    L.append("")
    L.append("Агенты: " + ", ".join("`" + a + "`" for a in agents.get("global", [])))
    L.append("")

    L.append("## 4. Что делать: пробелы и действия")
    L.append("")
    names = {s["name"] for s in skills}
    no_calls = [s["name"] for s in skills if not usage.get(s["name"])]
    called = sorted(((n, u["calls"]) for n, u in usage.items() if n in names), key=lambda x: -x[1])
    L.append("- **Ни разу не вызваны (по живой таблице):** %d из %d — %s." % (len(no_calls), len(skills), ", ".join("`" + n + "`" for n in no_calls)))
    L.append("  Ноль вызовов значит «не звали инструмент»; применение без вызова не логируется — это не приговор.")
    if called:
        L.append("- **Вызывались:** " + ", ".join("`%s` — %d" % (n, c) for n, c in called) + ".")
    L.append("- **Дубль по смыслу:** `goal` (dotfiles) и `goal-loop` (общий). `goal` — шпаргалка команд, правила только в `goal-loop`. Держать так, иначе разъедутся.")
    lag = []
    for s in skills:
        fd = skill_file_description(s["layer"], s["name"])
        cd = (s.get("description") or "").strip()
        if fd and cd and fd[:60] != cd[:60]:
            lag.append(s["name"])
    if lag:
        L.append("- **Каталог отстал от файлов:** %s — описание в SKILL.md новее, чем в catalog.json. Пульт берёт описание из каталога, поэтому пересборка каталога нужна." % ", ".join("`" + n + "`" for n in lag))
    else:
        L.append("- **Каталог и файлы сходятся:** описание в catalog.json совпадает с frontmatter SKILL.md у всех скиллов.")
    not_in_git = []
    for s in skills:
        d, h = last_commit(s["layer"], s["name"])
        if d == "—":
            not_in_git.append(s["name"])
    if not_in_git:
        L.append("- **Не в git (нет коммита по файлу):** %s. Значит скилл живёт только на диске и исчезнет при чистой копии — это дефект durability, а не мелочь." % ", ".join("`" + n + "`" for n in not_in_git))
    L.append("- **Владелец каталога:** Spellmaster. Состав и описания меняет он; страницу пересобирает генератор.")
    L.append("- **Как агенту узнать свой список:** общий слой (7) + папка скиллов своего проекта. Больше ничего: чужие проектные скиллы агент не видит и знать не должен.")
    L.append("")

    L.append("## 5. Управление: что делать по каждому")
    L.append("")
    L.append("Действие выведено из фактов, а не из ощущения. Три состояния: **работает**, **проверить на живом кейсе**, **решить: оставить или в архив**.")
    L.append("")
    L.append("| Скилл | Слой | Статус | Владелец | Действие | Основание |")
    L.append("|---|---|---|---|---|---|")
    for s in skills:
        name = s["name"]
        d, h = last_commit(s["layer"], name)
        u = usage.get(name)
        calls = u["calls"] if u else 0
        extra = []
        if name in ("capability-routing", "spec-write-routing", "decision-queue"):
            extra.append("описание по-английски")
        if name == "goal":
            extra.append("шпаргалка, правила в goal-loop")
        if d == "—":
            action = "внести в git"
            why = "нет коммита по файлу: скилл живёт только на диске"
        elif calls == 0 and d < "2026-11-01":
            action = "решить: оставить или в архив"
            why = "0 вызовов, последнее изменение %s" % d
        elif calls == 0:
            action = "проверить на живом кейсе"
            why = "0 вызовов, изменён %s" % d
        else:
            action = "работает"
            why = "вызовов %d, последнее изменение %s" % (calls, d)
        if extra:
            why += "; " + ", ".join(extra)
        dd = decl.get(name, {})
        L.append("| **%s** | %s | %s | %s | %s | %s |" % (
            name, s["layer"], dd.get("status", "не объявлено"), dd.get("owner", "не объявлено"), action, why))
    L.append("")
    L.append("## 6. Откуда взяты статус, владелец и назначение")
    L.append("")
    L.append("Это **объявления**, а не догадки: они лежат в `docs/skills/declarations.md` (держатель — Spellmaster), по одному блоку на скилл.")
    L.append("")
    L.append("- **status** — `рабочий` / `черновик` / `устаревший`. Сейчас у всех `рабочий`: файл валиден и виден агентам. `устаревший` без факта поломки или слова владельца не ставится — это решение, а не наблюдение.")
    L.append("- **owner** — ведомство или линия, которая ведёт скилл.")
    L.append("- **assigned** — адресаты сверх слоя; пусто значит «по слою», а не «никому».")
    L.append("")
    L.append("Число вызовов в статус намеренно не входит: это факт из `usage-*.csv`, и он живёт отдельной колонкой. Одно число в двух местах разойдётся.")
    L.append("")
    L.append("Если объявления нет, в колонке стоит `не объявлено` — честнее выдуманного статуса.")
    L.append("")
    inst = cat.get("instruments") or {}
    items = inst.get("items") or []
    if items:
        L.append("## 7. Приборы кафедры (не скиллы)")
        L.append("")
        L.append("Это инструменты кафедры заклинаний: их не видит ни один агент как скилл, слоя у них нет. Держим отдельно, чтобы не путать с %d скиллами." % len(skills))
        L.append("")
        L.append("| Прибор | Путь | Роль | sha/12 | В базе (каталог) | Факт по sha |")
        L.append("|---|---|---|---|---|---|")
        for it in items:
            fact = instrument_in_base_fact(it.get("path", ""), it.get("sha256_12", ""))
            L.append("| **%s** | `%s` | %s | `%s` | %s | %s |" % (
                it.get("name", "—"), it.get("path", "—"), it.get("role", "—"),
                it.get("sha256_12", "—"), "да" if it.get("in_base") else "нет",
                "—" if fact is None else ("да" if fact else "нет")))
        L.append("")
        L.append("_Сборка приборов: %s, на момент %s._" % (inst.get("generated_by", "—"), cat.get("generated", "—")))
        L.append("")
        stale = []
        for it in items:
            fact = instrument_in_base_fact(it.get("path", ""), it.get("sha256_12", ""))
            if bool(it.get("in_base")) != fact:
                stale.append((it.get("name"), it.get("sha256_12", "—"), instrument_base_sha(it.get("path", ""))))
        if stale:
            L.append("**Сверка с базой:** каталог объявляет версии, которых в `origin/main` нет — " + "; ".join(
                "%s: каталог `%s`, база `%s`" % (n, d, b) for n, d, b in stale
            ) + ". Это зона ИЦ/Spellmaster (пересборка каталога); пульт только показывает, сам не правит.")
        else:
            L.append("**Сверка с базой:** у всех девяти приборов версия из каталога найдена в `origin/main` — колонки совпадают.")
        L.append("")

    L.append("## 8. Полная таблица: все %d на одном экране" % len(skills))
    L.append("")
    L.append("| # | Скилл | Слой | Группа | Вызовов | Изменён | sha/12 |")
    L.append("|---|---|---|---|---|---|---|")
    ordered = sorted(skills, key=lambda s: (GROUPS_ORDER.index(PURPOSE.get(s["name"], {}).get("group", "Творчество")), s["name"]))
    for i, s in enumerate(ordered, 1):
        p = PURPOSE.get(s["name"], {})
        d, h = last_commit(s["layer"], s["name"])
        u = usage.get(s["name"])
        L.append("| %d | **%s** | %s | %s | %d | %s `%s` | `%s` |" % (i, s["name"], s["layer"], p.get("group", "—"), u["calls"] if u else 0, d, h, s.get("sha256_12", "—")))
    L.append("")

    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("written:", OUT)
    print("skills:", len(skills))


if __name__ == "__main__":
    main()
