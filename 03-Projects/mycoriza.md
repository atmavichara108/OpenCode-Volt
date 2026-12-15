---
type: project
title: mycoriza — Микориза
repo: /home/rudra/Projects/mycoriza
spec-home: /home/rudra/Projects/mycoriza/docs/specs/
kind: система (личный проект)
stack: Markdown / Obsidian / Dataview / Templater
status: bootstrap
timestamp: 2026-12-15
---
# mycoriza — Микориза

Личная система учёта владельца: банки (выращивание), дневные логи состояния,
стеки и исследования. Хранилище Obsidian. Git — локальный репозиторий, remote не
задан (local-only).

> Карточка заполнена после Stage A бутстрапа ([[02-Methods/project-bootstrap]])
> и отражает реальное состояние репозитория на 2026-12-15.

**Окружение:** кода нет, Python-окружение не создано; папка открывается в Obsidian
как хранилище («Открыть хранилище»). Секретов и переменных нет.
**CI / проверка:** не настроено.
**Провайдер:** не используется.
**Canonical specs:** `docs/specs/` (spec-home выше) — пока пуст, создаётся с первой
спекой.

## Структура (проверено на диске, первый коммит `a3b9d83`)

| Путь | Назначение |
|---|---|
| `01_Batches/` | одна заметка = одна банка; статусы incubating → colonized → fruiting → harvested → archived |
| `02_Daily_Logs/` | одна заметка = один день |
| `03_Stacks/` | режимы и добавки (что, когда, сколько) |
| `04_Research/` | источники и конспекты; `deepseek-annotaciya.md` — исходный документ DeepSeek (данные) |
| `_templates/` | `batch.md`, `day.md` (Templater) |
| `_dashboards/` | `dashboard.md` — сводка на запросах Dataview |
| `docs/` | spec-home |

## Агенты (.opencode/agent/)

Нет — `.opencode/` в проекте не создан.

## Команды

Нет.

## Плагины (.opencode/plugins/)

Нет. Obsidian-плагины (Dataview, Templater) ставятся владельцем в Obsidian;
конфиг хранилища появится при первом открытии папки.

## Конфиг (opencode.json)

Нет — работает глобальная конфигурация.

## Решения и рамки

- Мост DeepSeek ↔ opencode не делается (слово владельца 15.12.2026): ни MCP-сервер,
  ни парсер, ни webhook.
- Наружу ничего не публикуется без слова владельца.
- Смотритель проекта — отдельная сессия (заводится с началом работы); ЦУ проект
  не курирует.

## Состояние внедрения методов

| Метод | Статус | Основание |
|-------|--------|-----------|
| [[closed-loop]] | ❌ | не применяется (нет кода) |
| [[verifier-pattern]] | ❌ | |
| [[context-as-docs]] | ❌ | |
| [[distill-pattern]] | ❌ | |
| [[memory-management]] | ❌ | |
| [[model-routing]] | ❌ | |

## Лог изменений

- 2026-12-15: бутстрап Stage A (каркас, коммит `a3b9d83`); Stage B — эта карточка,
  строка индекса, факт в памяти.
