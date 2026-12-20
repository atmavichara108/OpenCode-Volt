---
type: Research
title: telegram-capture — карта экосистемы (модернизированный инструмент) и вход для канала идей
institute: ИПТ (Институт Внедрения Передовых Технологий)
mandate: слово владельца 20.12 (расширение роли; «изучить telegram-captur… всю его экосистему»)
date: 2026-12-20
timestamp: 2026-12-20
status: v1
---

# telegram-capture: карта экосистемы

Слово владельца 20.12: «свой реестр связанный с нашим старым инструментом
telegram-captur — тебе нужно его изучить, он как то модернизировался, нужно
посмотреть всю его экосистему и проработать возможный базовый канал для приёма
идей». Это карта: что есть, где живёт, как идёт поток.

## 1. Состав экосистемы (файлы, роли)

Корень: `/home/rudra/Projects/OpenCode-Vault/tools/telegram-capture/`
(проверено 20.12: 2 770 строк .py + README + 4 JSON-артефакта + `.session`/`.env`).

| Компонент | Роль | Evidence |
|---|---|---|
| `capture.py` (11 КБ) | pull-вход: Telethon → MTProto (через Tor SOCKS5) → посты темы → JSON в stdout; фильтр по реакциям (пропуск уже обработанных); ставит 👍 (или категорийную) | `ls`/размер; skill `capture`; README |
| `classify.py` (23 КБ) | классификация: категория/repo/title/lang (правила + эвристики) | файл + I-35 (`06-Audits/2026-10-14-institute-research-telegram-capture-i35.md`) |
| `mark.py` (5 КБ) | категорийные реакции (👨‍💻/🔥/🤝/🏆/🎉, 🤔 error); continue на FloodWait | `test_mark.py`, git `9019cec8` |
| `config.py` (2.8 КБ) | `EMOJI_MAP`, `PROCESSED_REACTIONS`, темы | файл |
| `inbox_queue.py` (7 КБ) | staging-очередь JSONL + `flock`, дедуп по `message_id`, append/remove | файл; git `7da07dcf` |
| `watch.py` (5 КБ) | userbot-демон: `NewMessage → post_data → inbox_queue.append`; `--once` (pull), `--smoke` (сеть gated) | файл; git `7da07dcf` |
| `pipeline.py` (8 КБ) | детерминированный intake: flatten → classify → score → map project → upgrade path → signals с `input_digest` (sha256) | файл; git `7da07dcf` |
| `signals*.json`, `captures_*.json` | артефакты данных (captures_all 580 916 Б; signals 2026-07-12) | `ls -la` |
| `test_*.py` (8 файлов) | тесты: capture, classify, config, mark, pipeline, queue, watch, smoke | `ls` |
| `README.md` | архитектура: Telegram → capture → JSON → mark → librarian → 99-Inbox | файл |

Вход в скилл:
- `.opencode/skills/capture/SKILL.md` — скилл (доступные темы, параметры
  topic/limit/dry-run/all, схема маркировки, «librarian НЕ запускает python
  напрямую — делегирует task-агенту»);
- `.opencode/command/capture.md` — команда `/capture тема=… [limit=…]` (agent:
  librarian): шаг 1 capture.py, шаг 2 анализ, шаг 3 `99-Inbox.md`, шаг 4 mark.py.
- Выход: `99-Inbox.md` раздел «📥 Captures из Telegram» (проверено 20.12: в файле
  секция есть, `#### C-`-строк — 3; т.е. накопленный вход давно разобран).
- Карта: `tools/ecosystem-map/` (читает `signals.json`; 468 постов → 36 навыков →
  326 инструментов, 4 вкладки — git `dc6368de`).

## 2. Что «модернизировалось» (по git-истории, проверено 20.12)

| Дата | Коммит | Что добавилось |
|---|---|---|
| 2026-09-12 | `7da07dcf` | **живой слив**: `inbox_queue.py` + `watch.py` (демон NewMessage) + `pipeline.py` (multi-format, ECO-035) |
| 2026-09-22 | `d9eee0c6` | тема **Абуз** (промо-провайдеры, протокол promo-provider-protocol) |
| 2026-09-23 | `fbb06968` | флаг `--all` у capture (все непомеченные) |
| 2026-09-10 | `84710302` | полный круг: 517 постов из 11 тем → классификация → 99-Inbox → маркировка 516/517 |
| 2026-08-02 | `dc6368de` | ecosystem-map (Pip-Boy, 468 постов → 36 навыков → 326 инструментов) |

Итог: инструмент давно не односторонний скрипт — это **четырёхслойная
экосистема**: приём (capture/watch) → очередь (inbox_queue) → классификация/
pipeline (classify/pipeline/signals) → вход в волт (99-Inbox, карта,
provider-cards).

## 3. Что сейчас живёт/не живёт (факты 20.12)

- `watch.py`/`capture.py` **не запущены** (pgrep — пусто), механики таймера нет
  (systemd --user timers и crontab — упоминаний capture/telegram нет; есть
  только `portal-tg-guard-watchdog` и `permapark-tg-probe` — не этот контур).
- `inbox_queue.jsonl` в каталоге нет (очередь пуста/не используется).
- `captures_all.json` — 580 916 Б, `signals-2026-07-12.json` — 170 КБ,
  `captures_classified.json` — 134 КБ (датированы 29.09 на диске — после синхро).
- `.session` (vibeos_capture.session) и `.env` — 28672 Б и 239 Б, `.gitignore`.

То есть сейчас инструмент в состоянии «готов, но спит»; живой цикл был
прерван после сентября.

## 4. Что известно о слабых местах (дефекты, подтверждённые ранее)

Из моего разбора И-35 (14.10.2026, 129 строк, dataset 517 постов):
- **dv-hub = 0** — категория в `EMOJI_MAP` есть, `classify.py` её не производит;
- **`FINAL_FALLBACK → dotfiles`** — 31 пост (из 517) не совпал ни с одним
  правилом; из них 16 без категории ушли в дефолт (тихая потеря);
- error-бакет — 121 (23,4%), в т.ч. пустые медиа-подписи (64).

Это первая точка «антихрупкости» в системе приёма идей.

## 5. Точки стыка для базового канала идей (набросок, не решение)

Канал должен быть **нелинейным** (слово владельца 20.12) и с анти-галлюцинаци-
онными гейтами. Уже есть слои, на которые можно опереться:

1. **Приём** — telegram-capture (pull по теме) и watch (push NewMessage) уже
   разведены; очередь `inbox_queue` дедуплицирует по `message_id` и переживает
   конкурентный append (flock). Это — готовый буфер для многопоточности.
2. **Классификация** — `classify.py` + `pipeline.py` (детерминированный score
   с `input_digest` sha256, без сети). Но: дефект `FINAL_FALLBACK` → нужно
   правило «не классифицировано → в отдельный бакет, не в dotfiles».
3. **Реестр** — «свой реестр связанный с telegram-capture» (см. i2): каждая
   идея = запись (id, источник, категория, статус, план, evidence).
4. **Антигаллюцинационный гейт** — на каждом этапе: первоисточник (пост),
   пометка [факт]/[замер]/[мнение]/[не найдено], сверка с фактами репо,
   независимый verifier (как в систематических исследованиях).
5. **Внедрение** — решение/исполнение — после утверждения (ИЦ/ХПФ/ЦУ).

## 6. Вывод

Экосистема telegram-capture — зрелая: 6 компонентов, тесты, 4 слоя данных,
артефакты с digest. Её **модернизация = живой слой queue+watch+pipeline**
(сентябрь 2026). Но сейчас живой контур выключен, а `classify.py` имеет
известные тихие провалы. Для базового канала идей это точка старта: приём и
очередь уже есть, нужно добавить **нелинейную обработку** (многопоточную
очередь с категориями и статусами) и **антигаллюцинационные гейты** на
классификации/плане.

Evidence-сводка: `tools/telegram-capture/` (ls + wc: 2770 строк), git log
(6 коммитов), `pgrep` (пусто), systemd/crontab (нет), `99-Inbox.md` (секция
Captures, 3 записи), `06-Audits/2026-10-14-institute-research-telegram-capture-i35.md`
(129 строк).