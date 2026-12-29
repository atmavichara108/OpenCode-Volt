---
type: Dashboard
title: OpenCode Vault — Dashboard
description: Точка входа, таблица проектов, методы, конвенции волта.
timestamp: 2026-09-01
---
# OpenCode Vault — Dashboard

> Справочник по OpenCode и моим проектам. OKF v0.1 Knowledge Bundle.
> Reference = факты об OpenCode. Methods = мои приёмы. Projects = состояние каждого проекта. Memory = контекст сессий.

## Быстрый вход
- **Визитка репозитория** → [[README]] (для внешних, GitHub)
- **Вся система в одном документе** → [[VibeOS]] (философия, методы, проекты, рост)
- Спросить базу → `/ask "..."`
- Разгрести инбокс → `/inbox`
- Извлечь посты из Telegram → `/capture <тема>`
- Сводка по проекту → `/project <имя>`
- Дистилляция пайплайнов → `/distill-pipeline`
- Единое поле решений (Deck) → [[10-Deck/deck]] (реестр Р, карточки, дашборд)
- Coordination Bridge → FROZEN BY USER 2026-08-30 (historical, не вызывать); local-first → `/android-plan`
- Capability route → `/route <свободный intent>`
- Посмотреть дорожную карту → [[DEVELOPMENT-ROADMAP]]
- Execution specs → [[docs/specs/README]] / `/spec <selector>`
- Навигация по OKF → [[index]]
- Трекер задач → [[TASKS]]

## Проекты
| Проект | Тип | Стек | OpenCode-агент особый | Карточка | Статус |
|--------|-----|------|----------------------|----------|--------|
| SERPlux | коммерция | Python / FastAPI | **6 агентов**: build, plan, collector-dev, reviewer, ui-dev, infra-dev · 5 команд | [[SERPlux]] | ✅ active |
| dv-hub | волонтёрский | TS / Hono | plan, build, reviewer, researcher, infra | [[dv-hub]] | ✅ active |
| ChaT | knowledge-operations | Markdown / Obsidian / OpenCode | curator | [[ChaT]] | 🟢 planning |
| dotfiles | система | shell/configs | **multi-agent** (8 агентов, 10 команд) | [[dotfiles]] | ✅ active |
| vault | справочник | markdown | librarian | [[vault]] | ✅ active |
| rudra-phone | инфраструктура | Kotlin/Flutter/Telegram API | — | [[rudra-phone]] | 🟢 planning |
| prod-monitor | инфраструктура | Prometheus/Python/Bash | — | [[prod-monitor]] | 🟢 planning |
| rudra-ai | mobile/ai | Kotlin/Jetpack Compose | — | [[rudra-ai]] | 🟢 planning |
| AndroidOS | umbrella mobile/ecosystem | Android / OpenCode / offline-first | planned | [[AndroidOS]] | 🟢 planning |
| drevo-mirov | dual-track (3D-платформа + ИИ-агент) | Three.js / LLM / М Код | **custodian** (5 ролей + comms пауза) | [[drevo-mirov]] | 🟡 bootstrap (Stage A+B 29.12, ждёт решений владельца) |
| recruiting-hr | коммерция | Python / mammoth / markdownify | — | [[recruiting-hr]] | 🟡 bootstrap |
| mycoriza | домашняя грибная лаборатория (личный) | Markdown / Obsidian | — | [[mycoriza]] | 🟡 стадия C (смотритель Micoriza — УАС) |
| SSA (control) | портфель / control plane | markdown / git | — | [[SSA]] | 🟡 bootstrap |
| PermaPark Event's | коммерция | Markdown / Telegram | нет (смотритель в калибровке) | [[permapark]] | bootstrap |
| seo-outreach | коммерция | Sheets / SQLite | `top` (назначен; runtime-конфиг не создан) | [[seo-outreach]] | 🟡 bootstrap |
| the_play | социальное / самокоучинг | markdown | — | [[the_play]] | 🟡 bootstrap |
| УАС | ведомство / агентский контур | models / providers / canvas | librarian (сессия-носитель) | [[uas]] · [[uas-special-rotator]] | ✅ active |

> 📊 **Сводка:** `/audit` — проверить все проекты · Таблица статусов методов ниже · Новые проекты в planning

## Reference (возможности OpenCode)
[[agents]] · [[commands]] · [[config]] · [[global-config]] · [[memory]] · [[permissions]] · [[plugins]]
[[providers]] · [[vendors]] · [[config-modes]] · [[mcode-desktop]]
[[provider-cards/linaliapi]] · [[provider-cards/justwoker]] — канонические операционные карточки провайдеров (schema: [[promo-provider-protocol]])

## Сторонний софт (01-Reference/tools/)
[[tools/GTweak]] — Windows-твикер (редко, для чужой машины)
[[opencode-tui-telemetry]] — служебная строка TUI: токены/кэш/шаги/инструкции

## Methods (мои приёмы)
[[closed-loop]] · [[verifier-pattern]] · [[context-as-docs]] · [[memory-management]] · [[model-routing]] · [[capability-routing]] · [[distill-pattern]] · [[multi-agent-pipeline]] · [[tool-integration-pattern]] · [[promo-provider-protocol]] · [[peer-comms]] · [[team-protocol]] · [[incident-fix]] · [[sustainability-filter]] · [[fail-fast]] · [[tg-access]]

### Cross-project contracts
[[user-profile-contract]] · [[06-Audits/2026-08-22-androidos-open-source-first]] · [[TASKS]] T-103–T-105

### Статус внедрения методов по проектам

> **Источник правды:** карточка проекта (`03-Projects/<name>.md`). Метод-файл ссылается, не определяет.

| Метод | SERPlux | dv-hub | dotfiles | vault |
|-------|---------|--------|----------|-------|
| [[closed-loop]] | ✅ | ❌ | ✅ | ❌ |
| [[verifier-pattern]] | ✅ | ❌ | ✅ | ❌ |
| [[context-as-docs]] | ✅ | 🟡 | ✅ | ✅ |
| [[distill-pattern]] | ✅ | ✅ | ✅ | ✅ |
| [[memory-management]] | 🟡 | 🟡 | ✅ | 🟡 |
| [[model-routing]] | ✅ | ✅ | 🟡 | ➖ |
| [[capability-routing]] | ❌ | ❌ | ❌ | ❌ |
| [[multi-agent-pipeline]] | ✅ | ❌ | ✅ | ❌ |
| [[tool-integration-pattern]] | ➖ | ➖ | ➖ | 🟡 |
| [[promo-provider-protocol]] | ➖ | ➖ | 🟡 | 🟡 |

> ❌ не внедрён · 🟡 частично · ✅ внедрён · ➖ не применимо

## Шаблоны (05-Templates/)
[[05-Templates/README]] · [[05-Templates/project-card]] · [[05-Templates/method]]

## Аудиты (06-Audits/)
[[06-Audits/README]] · [[06-Audits/2026-08-02-vibecoding-layer-audit]] · [[06-Audits/2026-08-02-upgrade-planning-seed]] · [[06-Audits/2026-08-28-androidos-coordination-bridge-spec]] · [[06-Audits/2026-08-31-ecosystem-upgrade-plan-v2]]

> Аудит = подтверждённые находки + открытые вопросы + влияние на план апгрейдов.
> Отличается от Methods / Projects / Memory: датированный снимок, не
> приём/карточка/контекст сессии. Новый аудит — новый файл, не правка старого.
> **Ecosystem upgrade plan v2 (2026-08-31):** Layers × Facets matrix, OSS-first
> gate, Agent Workspace, observer, read-only MCP policy, Pip-Boy planning UI;
> Aider retired из roadmap; v1 остаётся историческим canonical.

## Runbooks (07-Runbooks/)
[[07-Runbooks/README]] · [[07-Runbooks/vibecoding-operator-handbook]] · [[07-Runbooks/ecosystem-kanban-runbook]] · [[07-Runbooks/coordination-bridge-operator-guide]] · [[07-Runbooks/vibecoding-changelog]]

## Doctrine (08-Doctrine/)
Образ корабля и триггеры доктрины: [[08-Doctrine/00-ship-image]] (целиком, один раз), [[08-Doctrine/doctrine-index]] (по интенту).

## Quests (11-Quests/) — ризомные квесты
Замена роадмапам и параллельным индексам: [[11-Quests/00-README]] (механика),
[[11-Quests/quests]] (реестр). Карта — `11-Quests/quests.canvas` (ведёт Служитель).

## Deck (10-Deck/) — капитанский мостик
Решения, ждущие слова владельца, — интерактивно в Obsidian: [[10-Deck/00-README]] (что это), [[10-Deck/decisions-deck]] (карточки), [[10-Deck/DECK.canvas]] (ризома). Агент — Служитель Обсидиан (`obsidian-servant`); ssot:false — проекция реестров.

## Ведомства
Структура и адреса: [[01-Policies/organ-structure-2026-10-18|organ-structure]] · [[04-Memory/peer-registry]] (канон адресации) · [[02-Methods/ministry-calibration]] (модель калибровки, 6 шагов).

> **Methods** = abstract reusable techniques. **Audits** = dated findings.
> **Runbooks** = live usage and operator workflows.

## Execution specs
[[docs/specs/README]] · [[docs/specs/ecosystem-registry]] · [[docs/specs/mcp-readonly]]

> Канонический `spec-home` каждого проекта задаётся в его карточке
> (`03-Projects/<name>.md`, поле `spec-home`), а не списком здесь. `docs/specs/`
> в этом Vault — spec-home только для Vault-owned specs.
> Проекты с repo-local spec-home (задано карточкой, вне Vault):
> - **SERPlux** — `/home/rudra/Projects/serp/docs/specs/` (authoritative;
>   Vault SERPlux files — archived legacy artifacts).
> - **seo-outreach** — `/home/rudra/Projects/SSA/products/seo-outreach/docs/specs/`
>   (execution-spec `seo-outreach-mvp-v0.1.md`, статус `proposed`).
> Specs не являются evidence выполнения.
> **Ecosystem registry spec (2026-08-31):** canonical schema Layers × Facets,
> lifecycle IDEA→RETIRED, card schema, one-source/multiple-projections;
> canonical данные — `tools/ecosystem-map/registry.json`.
> **MCP read-only spec (2026-08-31):** контракт ecosystem-state MCP;
> implementation BLOCKED; preferred path — custom tool `ecosystem-snapshot`.

## Temporary (98-Temporary/)
[[98-Temporary/README]] — сырые файлы от пользователя на экстракцию; обрабатываются и удаляются (не источник правды, не смешивать с `99-Inbox/`)

## Инструменты (tools/)
`tools/telegram-capture/` — извлечение постов из Telegram (T-062)
`tools/ecosystem-map/` — Pip-Boy карта экосистемы → **Kanban control plane** (T-069 → v3 multi-view T-121 → расширение 2026-08-31, T-129; action-механизм v5 T-140): SKILLS-граф + MATRIX/KANBAN/DEPS/ACCEPTANCE/TASKS/PROJECTS/AGENTS/BLOCKERS/WORKSPACE поверх canonical `registry.json` + generated snapshot; Observer: `python3 tools/ecosystem-map/observer.py`. Runbook: [[07-Runbooks/ecosystem-kanban-runbook]].
`tools/playwright-browser/` — браузерный тул (T-134): JS-рендеринг, ARIA-снапшот→element-ref, персистентные сессии. `PYTHONPATH=.venv/lib/python3.14/site-packages python3 tools/playwright-browser/browser.py ...`
`tools/verify-cache/` — гейты волта с tree-hash кэшем (P6 #33): пустые .md + битые викилинки. `python3 tools/verify-cache/verify.py` (команда `/verify`)
`tools/peers/` — файл-реестр ролей сессий (P6 #31): `python3 tools/peers/peer_role.py claim/list/holds/release`

## Память (04-Memory/ — OKF sub-bundle)
[[active-context]] · [[facts]] · [[session-log/2026-06-27]] · [[session-log/2026-06-29]] · [[session-log/2026-06-30]] · [[session-log/2026-08-14]] · [[session-log/2026-08-29]] · [[04-Memory/index]] · [[04-Memory/log]]

## Конвенции
- Метод описывается ОДИН раз в `02-Methods/`. Карточки только ссылаются `wikilink`.
- Карточка = реальное состояние репо (агенты/команды/скрипты/окружение), не копия кода.
- Новое знание → `99-Inbox.md` → оформляется через `/inbox`.
- Память сессии → `04-Memory/` → читается при старте, пишется по ходу и в конце.
- Статусы внедрения: ❌ нет · 🟡 частично · ✅ внедрено
- Неподтверждённые факты по OpenCode помечать `[проверить]`.
- Reference — выжимка, источник правды доки opencode.ai (с датой проверки).
- Аудит (`06-Audits/`) — датированный снимок: подтверждённые находки + открытые
  вопросы + влияние на план апгрейдов. Новый аудит — новым файлом, не правкой
  старого; seed — каркас, не финальный план.
- ВСЕГДА думать и отвечать на русском, если не указано иное.
- **Словарь сущностей (Р-123):** каждое упоминание ветки/коммита/куска/модуля в решении/отчёте — указатель на диск со строкой в `01-Reference/glossary.md` (что/где/как проверить). Голый id без строки в словаре — дефект. Новый термин — сначала в словарь.
