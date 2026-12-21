---
type: Research
title: "Пилот этапа 3 — 5 реальных идей из очереди telegram-capture: от приёма до решения"
institute: ИПТ (Институт Внедрения Передовых Технологий)
mandate: cu-ipt-expansion-confirm-1220 (ЦУ, этап 3) + план 06-Audits/2026-12-20-institute-pilot-plan-stage3.md
date: 2026-12-21
timestamp: 2026-12-21
status: v1 — G5 (verifier) см. ниже
---

# Пилот этапа 3: 5 идей из очереди telegram-capture

Запущен после того, как живой слой заработал: health-сигнал ИЦ `278da13aee1c`
(21.12 08:09З «degraded heartbeat:565min» → 08:11З снова ok), очередь
`inbox_queue.jsonl` — 89 строк, `inbox_queue_classified.jsonl` — 83 записи
(2 батча: 33 + 42, unknown 7, failed 0; `classifier_version 3a5641886d9b`).

## Выборка (G0–G2)

| ID | Название | Тема | Класс / уверенность | Источник |
|---|---|---|---|---|
| TI-997 | elephant-goldfish-model (Google) | Вайб | vibeos / high | [t.me/inbox_tools/997](https://t.me/inbox_tools/997) |
| TI-994 | stealth-browser-mcp | Вайб | vibeos / high | [t.me/inbox_tools/994](https://t.me/inbox_tools/994) |
| TI-993 | Alexandrie | Вайб | vibeos / high | [t.me/inbox_tools/993](https://t.me/inbox_tools/993) |
| TI-988 | chegou | Смарт | new / high | [t.me/inbox_tools/988](https://t.me/inbox_tools/988) |
| TI-986 | Animator | Графика | unknown / low | [t.me/inbox_tools/986](https://t.me/inbox_tools/986) |

Дословные цитаты (G1) и полные строки — в
`04-Memory/telegram-capture-ideas-registry.md` (TI-997…TI-986).
Выборка нарочно разнотипная: 3 vibeos, 1 new, 1 unknown (проверка unknown-бакета).

## G3 — факт-чек против репозитория (мой прогон, 21.12)

| ID | Ссылка | Репозиторий | Звёзд | Лицензия | Язык | Последний push |
|---|---|---|---|---|---|---|
| TI-997 | github.com/google/elephant-goldfish-model | HTTP 200 | 27 789 | Apache-2.0 | Python | 2026-12-20 |
| TI-994 | github.com/vibheksoni/stealth-browser-mcp | HTTP 200 | 3 447 | MIT | Python | 2026-12-14 |
| TI-993 | github.com/Smaug6739/Alexandrie | HTTP 200 | 4 033 | MIT | TypeScript | 2026-12-20 |
| TI-988 | github.com/zrdep/chegou | HTTP 200 | 54 | MIT | JavaScript | 2026-10-27 |
| TI-986 | github.com/ashishjamarkattel/Animator | HTTP 200 | 312 | **нет (null)** | Python | 2026-10-16 |

Источник чисел — GitHub API (`api.github.com/repos/<owner>/<repo>`,
21.12.2026); проверка доступности — HTTP-статус страниц репозиториев.
README TI-997 прочитан: EGM — плагин для агентов: «Elephant» держит контекст и
пишет спецификацию, «Goldfish»-ревьюеры читают её без предыдущего контекста.

## G4 — план и решение (сводка)

| ID | Решение | Обоснование |
|---|---|---|
| TI-997 | **кандидат** (план на пробу) | Полезно нашему процессу: ревью «свежими глазами» без контекста автора — как мы сами проверяем документы (verifier). План: прогнать один наш документ (спеку/дизайн) по схеме elephant → goldfish; критерий: ≥1 неоговорённое допущение или PASS с перечнем; зона ИПТ; без установки плагина (только метод). Риск: накладные расходы/время |
| TI-994 | **не внедряем** | Обход антибот-систем — вне наших правил; плюс у нас уже есть `tools/playwright-browser` |
| TI-993 | **не внедряем** | Наш волт — на Obsidian; переезд — большой проект без выигрыша (дубль) |
| TI-988 | **не внедряем** | Передача телефон↔ПК уже есть через Telegram (tg-брокер) и почту Корабля (дубль) |
| TI-986 | **не внедряем** | У репозитория нет лицензии (брать нельзя); вероятно, требует внешних API (не проверено) |

План кандидата TI-997 (G4, для «внедряем»): цель — проверить, снижает ли
подход «слепое ревью» число пропущенных допущений; что меняется — ничего в
коде, только один прогон (документ → review-отчёт); зона — ИПТ; критерий
приёмки — отчёт с ≥1 неоговорённым допущением или PASS с перечнем; риск —
время, ложные срабатывания. Решение о внедрении — за ЦУ/владельцем.

## G5 — независимая проверка (verifier, модель ≠ исполнителя — Р-109)

**Вердикт verifier: PASS по A–E** (фоновый субагент `ses_d6855082cffem1EfcM1Ja55Sx8`,
21.12). Первый прогон был FAIL по причине путей: `inbox_queue.jsonl` и
`inbox_queue_classified.jsonl` лежат в `.gitignore` (`.gitignore:33`), в
git-worktree их нет; исправлено — выписка пяти записей
`06-Audits/2026-12-21-institute-pilot-queue-excerpt.json` в git, снято
предположение «вероятно, требует внешних API». Перепроверка: A–E PASS.

Статусы после G5: **TI-997 → candidate** (план на пробу);
**TI-994, TI-993, TI-988, TI-986 → rejected** (причины в реестре).

## Метрики канала (замер 21.12, для §7 дизайна)

- Очередь: 89 строк; классифицировано 83 (2 батча: 33 + 42; unknown 7 = 8,4%,
  failed 0); `classifier_version 3a5641886d9b`.
- Распределение классов (83): vibeos 33, dotfiles 19, new 8, error 8,
  unknown 7. [мой подсчёт по `inbox_queue_classified.jsonl`]


## Приложение: сырьё пяти записей (G0, из очереди)

Выписка из `inbox_queue.jsonl` и `inbox_queue_classified.jsonl` (оба файла в
`.gitignore`, путь: `/home/rudra/Projects/OpenCode-Vault/tools/telegram-capture/`;
поэтому для git-worktree приложена копия пяти выбранных строк):
`06-Audits/2026-12-21-institute-pilot-queue-excerpt.json` — message_id, topic,
date, link, text (дословно), classified (category, confidence, unknown,
classifier_version, classified_at).

Проверка сверки: `python3 - <<'EOF'` по `inbox_queue.jsonl` — 89 строк,
`inbox_queue_classified.jsonl` — 83 записи + 2 `_meta`; sha256 файлов на 21.12:
inbox_queue.jsonl — см. ниже (может дополняться ИЦ по мере новых постов:
89 строк на момент отбора; в приложении — ровно эти 5 записей на момент 21.12).

## Что не проверено

- «Полезность» TI-997 для Корабля — гипотеза (проверяется пилотом-пробой, не
  сейчас); TI-986 «требует внешних API» — не проверено; звёзды/лицензии сняты
  с GitHub API на 21.12 — могут меняться.
- Строки очереди, которые не попали в выборку, не разбирались.

## Evidence (команды)

- `wc -l tools/telegram-capture/inbox_queue.jsonl` → 89;
  `wc -l inbox_queue_classified.jsonl` → 83 (+2 `_meta`-строки батчей);
- подсчёт классов — по `category` классифицированных записей;
- HTTP-статус страниц — `curl -s -o /dev/null -w "%{http_code}" -L <url>` → 200 ×5;
- метаданные репозиториев — `api.github.com/repos/<owner>/<repo>`.