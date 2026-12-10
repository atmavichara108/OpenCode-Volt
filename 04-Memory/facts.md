---
type: Fact Registry
title: Реестр фактов
description: Подтверждённые факты об OpenCode и проектах: M Code 1.5.49-prod и v2.5.0 (09.12), квоты AMD/NVIDIA и CVE-2026-98432, ротация моделей v2 (пины, free-first, failover) — запись — после разрешения [проверить].
tags: [memory]
timestamp: 2026-12-10
---
# Реестр фактов

> Подтверждённые факты об OpenCode и проектах. Факты попадают сюда после разрешения `[проверить]`.

## Профиль пользователя
- **Полное имя:** Max Rudra
- **Сокращения:** Rudra (внутренние контексты), mr (аббревиатура)
- **Роль:** вайбкодер, системный инженер, минималист, пермакультурщик
- **Язык:** русский (основной), терминал-нативный стек
- **GitHub:** [max-ai](https://github.com/max-ai)

## M Code ↔ OpenCode bridge (T-156, 2026-10-06)

- **Сервер v2 принимает только HTTP Basic `base64("opencode:<password>")`** —
  Bearer/пустой username/`?auth_token=` без префикса → 401. Подтверждено живым
  прогоном (dotfiles, T-156 Incident 1; librarian re-check → 200).
- **Порт моста `127.0.0.1:49374`** держит managed systemd user-unit
  `opencode-serve.service` (active+enabled, cgroup-ownership проверена по
  `/proc/<pid>/cgroup`). Орфан-режим `serve --service` от TUI больше не
  канон; `opencode-reload` при убийстве бэкенда трогает и managed unit —
  после релоада сервис надо поднимать через `systemctl --user restart`.
- **Обёртка `opencode-bridge`** (dotfiles `scripts/.local/bin/`): операции
  `prompt` (тело — ключ `text`), `read` (`content[]`, не `parts[]`),
  `handoff` (git-tree). Токен только из `service.json`.
- **Ротация пароля service.json гасит сервис** — делать в плановом окне,
  затем `systemctl --user restart opencode-serve.service` и re-pair M Code
  (подтверждено практикой 2026-10-06).
- **leak-guard** (глобальный плагин dotfiles): редакция известных
  секрет-литералов в выводе инструментов до транскрипта; инвалидация кэша
  секретов по mtime+size, debounce 5s.
- **M Code peer-взаимодействие:** сессии M Code работают на том же общем
  OpenCode-сервисе — после рестарта юнита они переподключаются сами.

## Replay budget (T-135, порт M Code)

- **2026-09-08: live hook-fire подтверждён в TUI.** Плагин `replay-budget.ts` (хук `experimental.chat.messages.transform`) работает в живых сессиях: маркеры `[N characters cleared]` (pruneToolInput, старые tool-входы) и `[mcode: replay budget — omitted N chars …]` (truncateToolOutput, старые tool-результаты) наблюдаются в контексте живой сессии; контент на диске при этом полный — результат режется только на реплее к модели, исполнение не трогается. Smoke 14/14 PASS. Бывший residual `[проверить]` закрыт.
- **2026-09-08 [проверить → T-143]:** побочный эффект — `applyReplayBudget` применяет `pruneToolInput` ко всем tool-частям без границы «текущего хода» + мутация in-place; при живых ссылках на store возможна мутация task-промптов субагентов (инцидент: 3 субагента получили `[N characters cleared]` вместо промпта 2026-09-07). Улика сильная, причинность не доказана — контролируемый эксперимент в T-143.
- **2026-09-17: doom_loop в волте зафиксирован как `ask` (решение Rudra).** Конфиг `opencode.json` и `.opencode/agent/librarian.md` frontmatter содержат `doom_loop: ask`.
- **2026-09-18: плагин `main-protector.ts` и worktree-изоляция внедрены.** Хук `tool.execute.before` блокирует коммиты в `main`/`master` и правки 5 hot-files на защищённых ветках. Метод: [[02-Methods/git-worktree-isolation]].
- **2026-09-19: живой evidence работы replay-budget.** В сессии 2026-09-19 при чтении файлов волта зафиксированы маркеры резки вывода `[mcode: replay budget — omitted N chars …]` в реальном времени; контент на диске полный.

## OpenCode

- **2026-10-07 JustDoWork (justwoker) DEGRADED (non-stream-only):** anthropic-путь
  `/v1/messages` работает **только без стрима** (HTTP 200, корректный JSON).
  Со `stream: true` шлюз отдаёт только `message_start/delta/stop` — события
  `content_block_*` с текстом отсутствуют (3/3). OpenAI-путь `/chat/completions`
  закрыт Cloudflare 403. OpenCode всегда стримит (AI SDK streamText), опции
  non-stream в конфиге OpenCode нет → прямой провайдер отвечает пустотой.
  Root cause: регрессия New API-шлюза justwoker (в памяти с 2026-10-03).
  Временный фикс (решение оператора): локальный стриминг-шим — форвардит
  non-stream upstream и сам генерирует корректный SSE. Целевое — канал New API
  ([[docs/specs/newapi-gateway-layer]]). Баланс $300+.

### Агенты
- **librarian** — агент командного центра. Режим: primary (default в opencode.json). Запускается без `/agent`. Области: мониторинг проектов, аудит, управление знаниями.
- Primary agents переключаются через `Tab` или настроенный keybind
  `switch_agent`; subagents вызываются через `@mention` или `task`.
- Самодекларированный acceptance marker агента не является evidence; verdict
  подтверждается независимым verifier по session/runtime artifacts.
- 2026-08-29 independent verifier подтвердил PASS для exact global primary
  sysop smoke: `system-audit -> sysop`, `mode=primary`,
  `opencode-go/deepseek-v4-flash`; только read-only audit commands, без
  `edit`/`task`/mutating `bash`, с `stow -n` simulation и без general fallback.
  Route scoped; это не orchestration/general rollout. `system-ops` apply
  отдельно.
- Официальная документация: https://opencode.ai/docs/agents/
- Предыдущая инструкция использовать `/agent` для переключения роли была
  ошибочной. Новый sysop PASS подтверждён только independent verifier и
  runtime artifacts, не self-declared marker.

### Конфигурация
- `opencode.json` — корневой конфиг: `default_agent: librarian`, `lsp: true`, `$schema`, модель `opencode-go/deepseek-v4-flash-free` (дефолт для субагентов).
- Модель librarian: `opencode-go/qwen3.7-plus` (сильная модель Go-подписки для дирижёра).
- Субагенты general/build/explore явно зафиксированы на Go-моделях (не наследуют от вызывающего).
- `steps` в агенте = число шагов агента (действий). `steps: 15` достаточно для задач командного центра.
- `doom_loop: allow` — разрешает recovery-промпты при повторах.
- `budgetTokens` — не включён в конфиг волта (не требуется для командного центра).

### Папки агентов и плагины
- Папки агентов: глобальные = `~/.config/opencode/agent/` (ед.ч.), SERPlux = `.opencode/agents/` (мн.ч.). Verifier и meta — глобальные субагенты, видны в проектах через мёрж (OpenCode свежей версии).
- `commit-guard` плагин = неотвратимый гейт на `tool.execute.before`.
- `session-flush` плагин (глобальный, `~/.config/opencode/plugins/`) — копит `file.edited`, при `session.idle` дописывает в `04-Memory/session-log/YYYY-MM-DD.md`. Детерминированный, агентов не вызывает.

### Права и система плагинов
- `permissions` в opencode.json — права доступа для агента (external_directory, bash, edit и т.д.).
- **Skills** — плагины-помощники (SKILL.md), подгружаемые при совпадении задачи; есть белый список путей.
- **Doom loop** — механизм обнаружения зацикливания: агент повторяет одни и те же действия → recovery-промпт.
- **Plugin SDK** (`@opencode-ai/plugin`) — Node.js SDK для создания плагинов с событиями и кастомными инструментами.
- **tool.execute.before** — штатный механизм OpenCode для перехвата инструментов ДО выполнения. Плагин может блокировать вызов (пример: commit-guard блокирует git commit если тесты падают). Это неотвратимый гейт на уровне рантайма.

### Методы (02-Methods/)
Документированы 7 приёмов вайбкодинга:
| Метод | Суть |
|-------|------|
| [[closed-loop]] | Итеративный цикл: план → действие → проверка |
| [[verifier-pattern]] | Проверка через отдельный скрипт/воркфлоу |
| [[context-as-docs]] | Контекстные файлы как документация для ИИ |
| [[distill-pattern]] | Сжатие/структурирование знаний в заметки |
| [[memory-management]] | Управление памятью сессии + файловая память |
| [[model-routing]] | Разные модели для разных шагов (дешёвая/fast → дорогая/точная) |
| [[multi-agent-pipeline]] | Специализированные агенты в цепочках с проверкой |
| [[tool-integration-pattern]] | Внешние API как детерминированные инструменты; «LLM думает, API делает» |

### Границы /loop (closed-loop)
- **Применим:** задачи с быстрой автоматической проверкой (тесты секунды-минуты) и чётким DoD
- **Не применим:** UI-задачи без автопроверки (Apps Script/Sheets), дорогая/долгая проверка, размытые критерии
- **SERPlux:** 111 pytest-тестов → /loop идеален для core-модулей; для Apps Script UI — не сработает, нужен другой механизм

### Внешние инструменты (tools/)
- **tools/telegram-capture/** — первый инструмент VibeOS (T-062, 2026-07-08). Telethon-скрипт для capture постов из @inbox_tools, классификация, маркировка реакциями. 39 pytest-тестов, Tor SOCKS5 proxy.
- **tools/ecosystem-map/** — второй инструмент VibeOS (T-069, 2026-07-13). Интерактивная карта развития экосистемы в стиле Pip-Boy Fallout. 468 постов → 36 навыков → 326 инструментов. 4 вкладки: НАВЫКИ/СПОСОБНОСТИ/ИНСТРУМЕНТЫ/ПРОЕКТЫ. CRT-эффекты, vanilla JS, фильтры. Запуск: `python3 -m http.server 8000` в tools/ecosystem-map/.
- **Telethon 1.44.0** — единственный живой MTProto-клиент для Python. Pyrogram архивирован (Dec 2024), не поддерживается. Telethon переехал на Codeberg (Feb 2026), 12k stars, MIT license. Выбор для tools/telegram-capture/.
- **Группа @inbox_tools** — открытая Telegram-группа Rudra для сбора постов с интересным софтом. Темы (topics): Приложения, Софт, Вайб, #General, Смарт, Графика, красота, сайтостроение (старое), Обучалки (старое), ИИ, Питонизм (очень старое).
- **Схема маркировки реакциями** (двухуровневая): 👍 ingested (обработан), 🤔 ошибка. Категории: 👨‍💻 dotfiles/Linux UX, 🔥 SERPlux, 🤝 dv-hub, 🏆 VibeOS/метод, 🎉 новый проект. Default для без категории: 👍.
- **EMOJI_MAP (ограничения Telegram)** — Telegram ограничивает доступные реакции (73 шт.). Старые эмодзи (📥⚠️🐧🤖🌐🧠🎯) НЕ доступны → заменены на 👍🤔👨‍💻🔥🤝🏆🎉. Перед использованием нового эмодзи проверять через `client.get_available_reactions()`.
- **tool-integration-pattern** — седьмой метод VibeOS (с 2026-07-07). «LLM думает, API делает». Реализация: tools/ директория, первый инструмент telegram-capture (T-062, внедрён ✅ 2026-07-08).
- **Имя Telegram-приложения** — DesktopWorkspaceManager (short name: manager). Имена «VibeOS Capture»/«vibeos» не прошли валидацию при создании: Telegram требует определённого формата имени приложения.
- **Telethon сам определяет серверы подключения**. Test config (149.154.167.40:443) и Production config (149.154.167.50:443) — дефолтные, явно указывать ip/hash не нужно.
- **Tor SOCKS5 proxy** (127.0.0.1:9050) — обход блокировки Telegram в регионе. Без proxy все DC timeout. Настроен в `.env` (`PROXY_HOST`/`PROXY_PORT`), передаётся в Telethon через python-socks. Критическая инфраструктура для capture.
- **Raw API Telethon** — высокоуровневый метод `send_reaction` НЕ существует в Telethon 1.44.0. Используется raw API: `SendReactionRequest` (из `telethon.tl.functions.messages`) + `ReactionEmoji(emoticon=...)` (из `telethon.tl.types`). Паттерн для будущих интеграций.
- **GetForumTopicsRequest** — импорт из `telethon.tl.functions.messages` (НЕ `channels`). Список тем форума форума получаемый через `client(GetForumTopicsRequest(...))`.
- **peer через get_input_entity** — для запросов raw API нужен `InputPeer`, не entity. Получение: `await client.get_input_entity(peer)` → `InputPeerChannel`/`InputPeerUser`. Передача entity напрямую вызывает ошибки.
- **Массовая маркировка → FloodWaitpenalty:** попытка поставить 584 реакции за один запуск привела к FloodWaitpenalty на ~4 часа от Telegram. 117/120 помечено в первых 4 батчах, далее процесс застопорился. Урок: НЕ маркировать больше ~30-50 постов за запуск. В будущем /capture берёт только новые посты (10-20), mark.py маркирует порциями. Старые посты добиваются постепенно.

### Окружение (direnv + venv)
- **direnv** (v2.37.1) — shell extension для автоматической активации окружения при входе в каталог проекта. Установлен системно (`/usr/bin/direnv`).
- **Паттерн:** в корне каждого Python-проекта — `.envrc` с `source .venv/bin/activate` (или `venv/bin/activate`). После создания/изменения .envrc — один раз `direnv allow`.
- **venv** — Python виртуальное окружение (`.venv/` в корне проекта). Изолирует зависимости. В .gitignore.
- **SERPlux** — эталон: `.envrc` + `venv/`, работает.
- **vault** — внедрено 2026-07-08: `.envrc` + `.venv/` в корне. Зависимости: telethon, python-dotenv, pytest.
- **Конвенция:** каждый новый Python-проект создаёт `.envrc` + `.venv/`, `direnv allow`, зависимости в venv. НЕ глобально.

## Проекты

### SERPlux — Phase C confirmed facts (2026-08-03)

> Подтверждённые факты по итогам read-only аудита
> ([[06-Audits/2026-08-03-serplux-phase-c-audit]],
> [[06-Audits/2026-08-03-serplux-phase-c-addendum]]). Только факты о
> состоянии проверки/инфры, без предложений и кандидатов.

- SERPlux использует docs-based memory (`docs/decisions.md`, `progress.md`,
  `techdebt.md` и др.), не `04-Memory/`; каталога `.opencode/memory/` и
  `04-Memory/` в репо нет.
- `build` определён inline в `opencode.json` (mode primary, model
  kimi-k2.7-code, `permission.task: { "*": "allow" }`); файла
  `.opencode/agents/build.md` нет. Остальные 5 агентов — auto-discovery
  `.md` файлы.
- Локальный `reviewer` (`.opencode/agents/reviewer.md`, quality-роль,
  edit deny, bash allowlist `git diff/grep/cat`) ≠ глобальный `verifier`
  (`~/.config/opencode/agent/verifier.md`, acceptance, VERDICT PASS/FAIL);
  `/loop` на шаге 2 вызывает глобального `@verifier`.
- `commit-guard.js` имеет подтверждённую ESM SyntaxError: `const output = ...`
  переобъявляет параметр `output` функции-обработчика `tool.execute.before`
  (`async (input, output) =>`); ESM-загрузка бросает
  `SyntaxError: Identifier 'output' has already been declared`. `node --check`
  в CommonJS-режиме ошибку не показывает.
- `notify.js` catch-all обработчик `event: async (input) => ...` —
  валидность ключа `event` как catch-all в Plugin API **остаётся
  непроверенной** (это стабильный факт о состоянии проверки, не утверждение
  runtime bug).
- `/commit` и `/dream` физически существуют в `.opencode/command/` и в
  карточке, но отсутствуют в таблице команд `serp/AGENTS.md:90-97`
  (перечислены только `/interface`, `/container`, `/deploy`).
- Число тестов расходится между артефактами и требует нормализации: test
  definitions (`grep def test_` по `tests/*.py`) = 94; documented suite
  claims: карточка 111, `serp/AGENTS.md` 224, `docs/verification.md` CI 172,
  `serp/TASKS.md` (T-001) 95; pytest total без прогона не подтверждается
  (parametrize, skip). Источники и назначение метрик различаются.

### Phase 1 / T-084 — plugin loader / compaction contract (2026-08-03)

> Стабильные факты по итогам gate Phase 1 (T-084). Только
> подтверждённое состояние, без предложений.

- Loader contract подтверждён по официальным docs/Plugin SDK: local plugin
  module (`plugins/*.{js,ts}`) допускает **named exports**; `export default`
  **не обязателен**; named plugin function как доля набора экспортов
  валидна.
- `event` catch-all — **канонический** hook key в Plugin API (catch-all
  обработчик событий); подтверждено по официальным docs/SDK.
- `session.compact` — **невалидный** hook key (не документирован в Plugin
  API). Документированный injection hook для compaction —
  `experimental.session.compacting` с сигнатурой `(input, output)` и
  доступом к `output.context`. `compaction.js` в SERPlux исправлен на
  документированный hook.
- В SERPlux исправлена ESM `SyntaxError` в `commit-guard.js`: локальная
  переменная `const output = ...` переобъявляла параметр `output`
  обработчика `tool.execute.before`. Статическая проверка загрузки
  проходит.
- Добавлен `scripts/check-plugins.mjs` в SERPlux: динамически импортирует
  JS/TS plugins, проверяет наличие named/default plugin function.
  Static (discovery) и runtime discovery checks проходят для актуального
  набора плагинов.
- `opencode debug config` проходит без plugin loading errors; headless
  `opencode serve` поднимается без plugin loading errors.
- **Live Bun import + hook fire в реальной agent session НЕ подтверждён**
  `[проверить]` — поэтому Phase 1/T-084 не считается полностью завершённой.

### Phase 1 / T-084 — live Bun smoke residuals (2026-08-03)

> Подтверждённые факты после live Bun import/registration smoke. Только
> подтверждённое состояние + explicit `[проверить]`.

- T-084 loader contract подтверждён docs/Plugin SDK + live Bun
  import/registration всех 4 SERPlux plugins (`env-guard`,
  `notify`, `commit-guard`, `compaction`).
- `experimental.session.compacting` зарегистрирован; function-level
  fire подтверждён (hook вызывается). Реальный compaction event
  session-dispatch остаётся `[проверить]`.
- `tool.execute.before` registration/fire подтверждены. env-guard
  исторически срабатывал в session-dispatch.
- Бывший gap `tool.execute.before.webfetch` был **неканоничен**
  (несуществующий hook key); исправлен в SERPlux: webfetch check
  перенесён внутрь catch-all `tool.execute.before`. Smoke
  allow/block прошёл.
- Commit-guard на реальном `git commit` и compaction на реальной
  compaction-сессии остаются **безопасно непротестированными**
  `[проверить]`.
- SERPlux changes в working tree, **uncommitted**.

### Модели субагентов — временно на бесплатных Zen (2026-08-04)

> Подтверждённые факты после смены моделей. Временно: экономим Go-кредиты.
> Возврат — по решению пользователя (связь T-048/T-049).

- По запросу пользователя все субагенты временно переведены с платных
  Go-моделей (`opencode-go/*`) на бесплатные модели OpenCode Zen
  (`opencode/*-free`).
- `~/.config/opencode/agent/meta.md`: `opencode-go/glm-5.2` →
  `opencode/ling-3.0-flash-free` (средняя free, инфра-правки).
- `~/.config/opencode/agent/verifier.md`: `opencode-go/glm-5.2` →
  `opencode/deepseek-v4-flash-free` (дешёвая быстрая, детерминированные
  проверки).
- vault `opencode.json` → `agent.general`: `opencode-go/glm-5.2` →
  `opencode/nemotron-3-ultra-free` (самая сильная из free, сложные задачи).
- explore/build уже были на `opencode/deepseek-v4-flash-free` — не тронуты.
- Доступные бесплатные Zen-модели (проверено `opencode models` 2026-08-04):
  `deepseek-v4-flash-free`, `ling-3.0-flash-free`, `nemotron-3-ultra-free`,
  ~~`laguna-s-2.1-free`~~ (RETIRED 2026-09-05: зацикливания, удалена), `mimo-v2.5-free`, `north-mini-code-free`.

### Phase 1 / T-087 — test-metrics normalization progress (2026-08-04)

> Стабильные факты по T-087 progress (test-metrics normalization
> contract). Только подтверждённое состояние, explicit WIP vs HEAD и
> open items, без предложений.

- **Clean canonical HEAD SERPlux `ee28637`** (verified measurement
  this gate, isolated worktree): `pytest` executed = **248 collected,
  248 passed, 0 failed, 0 skipped, 0 errors, exit 0**.
  `rg 'def test_'` по `tests/` definitions = **204** (separate metric,
  не executed suite size).
- **Working tree WIP (uncommitted):** collected = **254**;
  254/254 remains **unverified/not canonical** (executed run на WIP не
  проводился this gate). WIP **not canonical** (uncommitted).
- **`docs/test-metrics.md` exists** as canonical contract artifact,
  но its executed section is **stale** (не отражает 248/248 executed
  measurement this gate). Live docs claims — 224 (`serp/AGENTS.md`),
  172 (`docs/verification.md` CI), 95 (`serp/TASKS.md` T-001), 111
  (карточка SERPlux) — **намеренно не переписаны**, остаются
  stale/untyped; separate docs-sync required after WIP merge.
- **Test definitions — отдельный metric** от executed suite; old
  grep=94 source (запись Phase C выше) **остаётся untraceable** (не
  воспроизведён this gate, не подтверждён против текущего HEAD).
- **T-087 contract evidence достаточен для executed metric**
  (248/248 на canonical HEAD). Task остаётся **Active** до
  docs-sync / source-of-truth update (sync `docs/test-metrics.md` ↔
  artifact claims после WIP merge). **T-087 НЕ Done.**

### Phase 1 / T-085 — reviewer/verifier split contract (2026-08-03)

> Стабильные факты по выполнению Phase 1/T-085 (reviewer/verifier split)
> в SERPlux. Только подтверждённое состояние, без предложений; merge
> behavior permissions allowlist — наблюдение `[проверить]`, не strict
> isolation.

- В SERPlux создан project-local `.opencode/agents/verifier.md` как
  local extension/override глобального `verifier`
  (`~/.config/opencode/agent/verifier.md`).
- Роли разделены: `reviewer` (project-local
  `.opencode/agents/reviewer.md`, mode subagent) остаётся
  quality/style/domain reviewer; `verifier` — acceptance-only
  VERDICT `PASS`/`FAIL`, edit deny, webfetch deny, read-only allowlist и
  `python -m pytest -v`.
- Глобальная команда `/loop` `@verifier` теперь в SERPlux резолвится
  проектным verifier; `opencode debug config` видит reviewer+verifier;
  routing конфликтов не обнаружено.
- **Merge behavior permissions allowlist** (local override global
  для permissions/tools) остаётся наблюдением `[проверить]` — strict
  isolation НЕ объявляется.
- SERPlux changes uncommitted; **Phase 1 НЕ завершена** (T-084/T-085
  residuals совместно с T-097).

### Phase 1 / T-089 — runtime gate enforcement (2026-08-03)

> Стабильные факты по итогам design decision T-089. Только
> подтверждённое состояние, без проектных предложений; explicit
> `[проверить]`.

- `commit-guard` через `tool.execute.before` повторно запускает
  acceptance command (pytest) и **блокирует** `git commit` при FAIL —
  подтверждённый runtime gate для testable DoD в working tree.
- Полный gate на отдельный `verifier PASS` marker/state **не
  реализован**: payload capture для subagent/task в
  `tool.execute.after` не подтверждён `[проверить]`; `verifier` остаётся
  read-only (edit/webfetch deny, read-only allowlist).
- `/done` docs-based adaptation (T-086) нужна раньше полного
  finalize-chain для SERPlux.
- Real `git commit` smoke для `commit-guard` остаётся `[проверить]`.
- T-089 **не** объявляется done.

### Phase 1 / T-086 — `/done` memory-model adaptation progress (2026-08-03)

> Стабильные факты по T-086 progress (адаптация глобальной `/done` под
> docs-based vs vault-based memory-модели). Только подтверждённое
> состояние working tree, без предложений; explicit uncommitted status.

- Глобальная команда `/done` (source
  `~/dotfiles/opencode-global/.config/opencode/command/done.md`) получила
  generic memory-model branches: **vault-based** (признак — `04-Memory/`
  в корне или сам vault-репо с `00-INDEX.md`/`02-Methods/`/`03-Projects/`;
  чеклист: TASKS → 01-Reference/02-Methods/03-Projects → VibeOS →
  active-context → /commit), **docs-based** (признак — `docs/` с
  `decisions.md`/`progress.md`/`techdebt.md` + локальный
  `TASKS.md`/`AGENTS.md`, без `04-Memory/`; чеклист: TASKS/CHANGELOG →
  docs/progress → docs/decisions (ADR) → docs/techdebt → /commit), и
  **fallback** (нет ни того, ни другого — локальный TASKS/README/CHANGELOG,
  vault/docs-спец шаги пропускаются).
- Неоднозначная модель — явный вопрос пользователю, не угадывание.
- `/commit` dependency зафиксирована explicit: `/done` делегирует
  финальный коммит проектной команде `/commit` (`.opencode/command/commit.md`
  project-level) или глобальной; перед вызовом проверяется доступность
  `/commit` в текущем проекте; если нет — остановка с сообщением о
  ручном коммите. **Global `/commit` НЕ assumed.**
- **`/done` НЕ гарантирует T-089 verifier PASS/runtime gate:** текст
  команды явно фиксирует, что gate `verify=PASS → finalize` — отдельный
  unresolved контракт (T-089); `commit-guard`/verifier не предполагается
  уже отработавшим.
- **Source и resolved stow path идентичны:**
  `~/.config/opencode/command/done.md` (resolved) → symlink →
  `~/dotfiles/opencode-global/.config/opencode/command/done.md` (source);
  содержимое совпадает, stow-расхождения нет.
- **Implementation uncommitted:** `done.md` modified в working tree
  dotfiles (`git status`: modified, не staged). В той же working tree
  modified ещё ряд dotfiles-файлов (qtile keys, screenlayout, scripts,
  docs/decisions, docs/deferred, `.opencode/memory/todo.json`) — не
  относятся к T-086.
- **Vault refs update (04-Memory/facts.md, active-context.md, TASKS.md,
  session-log) — отдельный follow-up, не часть T-086 implementation.**
  T-086 **не** объявляется Done: dotfiles working tree uncommitted + vault
  refs follow-up + T-089 verifier/runtime gate не закрыт.

### SERPlux
- Репо: `/home/rudra/Projects/serp`
- GitHub remote: `atmavichara108/SERPlux`
- Стек: Python 3.11+ / requests / gspread / FastAPI / DeepSeek (labeler) / SQLite / Docker
- OpenCode-агенты (Go-подписка, 2026-07-02): 6 агентов — build (kimi-k2.7-code, primary, в opencode.json), plan (glm-5.2, primary), collector-dev (kimi-k2.7-code, subagent), reviewer (glm-5.2, subagent), ui-dev (kimi-k2.7-code, subagent, активен), infra-dev (qwen3.7-plus, subagent)
- Команды OpenCode (5): `/commit` (build, deepseek-v4-flash, subtask), `/interface` (ui-dev), `/container` (infra-dev), `/deploy` (infra-dev), `/dream` (build, memory-flush). Глобально: `/loop` (build)
- Плагины (4): env-guard.js, notify.js, commit-guard.js, compaction.js
- Статус: Core ✅, Docker ✅, Deploy ✅, Web UI ⏸ (ADR: только Sheets). Мультиклиентность ✅ (clients/positions/labels, client_id, domains mode). 111/111 тестов.
- Статус методов: context-as-docs ✅, model-routing ✅, multi-agent-pipeline ✅, distill-pattern ✅, verifier-pattern ✅, closed-loop ✅, memory-management 🟡

### dv-hub
- Репо: `/home/rudra/Projects/dv-hub`
- GitHub remote: `atmavichara108/dv-hub`
- Стек: TypeScript strict / Hono / better-sqlite3 / Vanilla JS + Tailwind / Vite
- 5 OpenCode-агентов: plan (qwen3.7-max), build (deepseek-v4-flash), reviewer (deepseek-v4-pro, subagent), researcher (qwen3.6-plus, subagent), infra (qwen3.7-max)
- 7 команд: /morning · /spec · /review · /hygiene · /sync-context · /sync-context-self · /sync-task
- 3 плагина: compaction.ts · env-guard.ts · notify.ts
- Статус методов: distill-pattern ✅, model-routing ✅, context-as-docs 🟡, memory-management 🟡, closed-loop ❌, verifier-pattern ❌
- Git submodule: context/ → dv-project
- Docs: 8 файлов (architecture, product-vision, roadmap, glossary, infra-runbook, backend-conventions, mirotalk-setup, known-issues)

### Глобальный слой OpenCode (2026-08-03)
- Глобальный слой OpenCode versioned через `~/dotfiles/opencode-global/.config/opencode/` и GNU Stow синхронизируется в `~/.config/opencode/`.
- В глобальном слое существуют: `meta` (субагент), `verifier` (субагент), команды `/done`, `/loop`, `session-flush` (плагин).
- Глобальная команда `/loop` использует `agent: build`; каноническое имя dotfiles-агента строителя — `builder` (имя `build` в `/loop` — legacy/алиас, требует фиксации совместимости).
- T-069 / `tools/ecosystem-map/` стал отдельным артефактом планирования апгрейдов вайбкодинг-слоя (не только инструмент-визуализатор).
- `capture` (tools/telegram-capture/ + скилл /capture) — intake-слой апгрейдов вайбкодинг-слоя, не просто сбор заметок.

### dotfiles
- Репо: `/home/rudra/dotfiles`
- GitHub remote: `atmavichara108/dotfiles`
- Стек: shell / GNU Stow / 23 пакета конфигов / OpenCode multi-agent
- OpenCode: мульти-агент v3 + verifier + closed-loop + flush-протокол (T-059, T-060, T-061, 2026-07-04)
- 3 primary агента: sysop (инспектор), planner (архитектор), builder (строитель)
- 5 subagent: reviewer, verifier, qtile-dev, bash-dev, util-dev
- 10 команд-пайплайнов: /sysaudit, /script, /qtile, /util, /prompt, /notify, /macro, /plugin, /loop, /flush
- Память: .opencode/memory/ (user-profile.md + decisions.md) + формализованный /flush-протокол
- Все агенты на deepseek-v4-flash-free (тестовый период)
- Статус методов: context-as-docs ✅, distill-pattern ✅, closed-loop ✅, verifier-pattern ✅, memory-management ✅

### vault (OpenCode-Vault)
- Репо: `/home/rudra/Projects/OpenCode-Vault`
- Это командный центр знаний, не код проекта
- 1 агент: librarian (opencode-go/qwen3.7-plus, primary)
- 9 команд: /ask · /capture · /inbox · /project · /commit · /project-add · /audit · /done (глобальная) · /distill-pipeline
- Pre-commit hook: проверка пустых файлов + валидация викилинков
- 7 методов заполнены в 02-Methods/ (+tool-integration-pattern с 2026-07-07)
- Статус методов (собственные): context-as-docs ✅, distill-pattern ✅, memory-management ✅, model-routing ➖, closed-loop ✅, verifier-pattern ✅, tool-integration-pattern ✅ (T-062 внедрён 2026-07-08)

### ChaT
- Репо: `/home/rudra/Projects/ChaT`
- Добавлен bootstrap проекта.
- Тип: knowledge-operations
- Стек: Markdown / Obsidian / OpenCode
- Статус: planning
- Краткая ссылка: [[ChaT]]

### Documentation status (2026-08-03)

> Только стабильные факты/статус документации (не планы как текущая
> реализация). Источник:
> [[06-Audits/2026-08-03-dv-hub-phase-d-audit]],
> [[06-Audits/2026-08-03-dv-hub-phase-d-addendum]],
> [[06-Audits/2026-08-03-ecosystem-upgrade-plan-v1]].

- dv-hub классифицирован в аудите как **recovery-case**, не showcase-case
  (acceptance-поверхность деградирована: `tests/` пуст, `npm test` exit 1,
  CI без тестов; runtime-инциденты открыты: Telegram auth 404, D1 migration
  incomplete).
- **Операционная интеграция с global nerve не подтверждена** для dv-hub
  (zero evidence-type references на `/loop`, `/done`, `@verifier`,
  `@meta`, `session-flush` в проектных артефактах). Это наблюдаемый факт,
  не bug и не утвердительное «не используется».
- **Ecosystem prerequisites не являются project defects.**
  `engineering-style-contract`, `capability-routing`,
  `reviewer/verifier split`, plugin loader contract, runtime enforcement
  contract, memory model compatibility contract, test metrics
  normalization contract — ecosystem-level / future kernel artifacts;
  их отсутствие в конкретном проекте — состояние экосистемного сцепления,
  не дефект проекта.
- **Security findings требуют точной доказательной спецификации** до
  stable fact: exact package, version range, advisory ID (GHSA/CVE),
  impact, exploitability assessment for project codepath, source/date,
  fix availability. Текущая формулировка «high-severity Hono vulnerability»
  для dv-hub — **candidate/unverified security finding**, не stable fact.
- **Ecosystem upgrade plan v1 создан**
  (`06-Audits/2026-08-03-ecosystem-upgrade-plan-v1.md`, status: draft):
  roles of nodes, 5 kernel contracts to implement first, global
  architecture decisions (target roles, not current implementation),
  methodological principles, project-specific constraints, implementation
  order (candidate/planned sequence, без Done/дат), engineering-style-
  contract as planned artifact, decision gates.
- **Engineering-style-contract развёрнут как planned core artifact**
  (explicitly **не** implemented method; **не** в `02-Methods/`):
  общие правила + language profiles (TS/JS, Python, Shell, Config/docs) +
  anti-shitcode patterns + routing table + reviewer/verifier integration.
  Существование — в рамках ecosystem upgrade plan v1, не как внедрённый
  канон.

### Phase 1 / T-098 — test-metrics executed на новом HEAD (2026-08-04)

> Подтверждённые факты после merge WIP и повторного прогона. Только
> подтверждённое состояние + explicit техдолг.

- WIP SERPlux смёржен: HEAD теперь `f7ccd3e`
  (`fix(storage): simplify geo normalization to strip+lowercase, remove GEO_DISPLAY mapping`),
  ветка `fix/labeling-cache-and-quality`.
- **Executed run на новом HEAD `f7ccd3e`:** `./venv/bin/python -m pytest -q --tb=short`
  → **256 collected, 256 passed, 0 failed, 0 skipped, 0 errors, exit 0** (3.52s).
  Test definitions (rg `def test_`) = **212**.
- `docs/test-metrics.md` актуализирован до канона: executed 256/256 на
  HEAD `f7ccd3e`, definitions 212; реестр stale claims (224/172/95/111)
  перечислен, grep=94 признан UNTRACEABLE и исключён.
- **Sync claims → техдолг** (решение пользователя, НЕ правка claims
  librarian'ом): в `serp/docs/techdebt.md` добавлена запись
  «2026-08-04 — Test-metrics claims не синхронизированы с каноном
  (T-087/T-098)» — идемпотентная (заголовок-маркер), централизованная,
  реализация за пользователем при проектной работе в serp.
- Ранее WIP-запись «254/254 passed» была UNVERIFIED; после merge
  superseded фактическим executed 256/256.

### Phase 1 / closure — residuals (2026-08-04)

> Честно открытые residuals Phase 1. Не закрыты — требуют живой сессии
> в serp или наблюдения. Не объявляются закрытыми.

- **Commit-guard на реальном `git commit`** `[проверить]` — real commit
  smoke безопасно не проводился (нужна живая agent-сессия с cwd=serp,
  где загружается плагин; из vault-сессии плагины serp не грузятся).
- **Реальный compaction event session-dispatch** `[проверить]` —
  подтверждён только function-level fire хука
  `experimental.session.compacting`, не полный event-цикл сессии.
- **Payload capture для subagent/task в `tool.execute.after`** `[проверить]`
  — полный gate `verifier PASS` marker/state не реализован, verifier
  остаётся read-only (T-089 unresolved часть).
- **Merge behavior permissions allowlist** (local override global для
  permissions/tools) — наблюдение `[проверить]`, strict isolation не
  объявляется (T-085).

### Phase 1 / T-086 — `/done` memory-model adaptation done (2026-08-04)

> Подтверждённые факты после коммита done.md в dotfiles. Ранее (2026-08-03)
> branches были в working tree uncommitted; теперь закоммичено.

- Глобальная `/done` (`~/dotfiles/opencode-global/.config/opencode/command/done.md`,
  stow-resolved `~/.config/opencode/command/done.md`) имеет generic
  memory-model branches: vault-based / docs-based / fallback; неоднозначная
  модель → явный вопрос пользователю; `/commit` dependency explicit
  (project-resolved, global `/commit` НЕ assumed); `/done` НЕ гарантирует
  T-089 verifier PASS/runtime gate.
- `done.md` закоммичен в dotfiles 2026-08-04 (вместе с T-086 vault refs:
  `01-Reference/commands.md` обновлён).

### Временная модельная политика (2026-08-17)

> Подтверждённая временная политика для активных агентов Vault, ChaT,
> dotfiles и SERPlux. Политика действует до capability-routing.

- Для primary и сложных ролей используется `opencode-go/gpt-5.6-luna`.
- Для дешёвых read-only/research/reviewer/verifier ролей используется
  `opencode-go/deepseek-v4-flash`.
- Доступность обеих моделей подтверждена командой `opencode models`.
- Merged config debug проходит без ошибок разрешения конфигурации.
- Изменения требуют перезапуска OpenCode, чтобы новая модельная политика
  применялась в активных сессиях.
- Политика временная и будет заменена capability-routing после его rollout.

### 3 Режима выбора моделей (2026-09-01) — **[проверить]**

> Исследование провайдеров OpenCode с бесплатными лимитами. Созданы
> [[01-Reference/providers]] и [[01-Reference/config-modes]].

- **Всего 4 провайдера доступны в OpenCode:** `opencode` (Zen), `opencode-go` (Go), `openrouter`, `mistral`.
- **Истинные бесплатные лимиты только у 2 провайдеров:**
  - `opencode` (Zen): 7 бесплатных моделей (nemotron-3-ultra-free, deepseek-v4-flash-free, ling-3.0-flash-free, mimo-v2.5-free, nemotron-3.5-lightning-free, ling-3.0-flash-fin-free, muse-spark-1.2-contributor-free)
  - `openrouter`: 47+ бесплатных моделей (glm-5.2:free, minimax-m3:free, nemotron-3-ultra:free, ~~poolside laguna-s-2.1:free RETIRED 2026-09-05~~ и др.)
- **БЕЗ бесплатных лимитов:** `opencode-go` (только подписка), `mistral` (только платные).
- **OpenCode Go** — платная подписка, модели: gpt-5.6-luna, glm-5.2/5.3, qwen3.7-plus, kimi-k2.7-code, mimo-v2.5-pro и др.
- **Созданы 3 режима программного переключения:**
  - **FREE** — 100% бесплатные (Zen + OpenRouter free), primary: nemotron-3-ultra-free
  - **MEDIUM** — GPT-5.6 Luna (Go, сильная и дешёвая) + Zen free для рутины
  - **PREMIUM** — Топовые (Claude Opus 5, Sonnet 4.6, GPT Codex) на будущее
- Документация: [[providers]], [[config-modes]], [[model-routing]] обновлён

### Runbook operational layer (2026-08-17)

- В vault создан отдельный слой `07-Runbooks/` для live usage, usage patterns
  и operator workflows.
- Граница слоя подтверждена: `02-Methods/` хранит abstract reusable techniques,
  `06-Audits/` — dated findings, `AGENTS.md` — agent rules; runbooks не
  дублируют эти источники.
- [[07-Runbooks/vibecoding-operator-handbook]] — текущее рабочее состояние;
  [[07-Runbooks/vibecoding-changelog]] — append-only история подтверждённых
  practice shifts.

### Orchestration smoke (2026-08-29)

- Exact Vault orchestration smoke получил `PASS` по независимому verifier:
  `librarian` route selection → named `researcher` → `reviewer` → `verifier`,
  строго последовательно, без `general` fallback и без self-marker evidence.
- Scope ограничен `vault`, risk/mutability — `read-only`; researcher и reviewer
  не выполняли edits/task. Runtime dispatch подтверждён только для exact smoke;
  automatic runtime orchestration/router не внедрён.
- Evidence: [[04-Memory/route-log/2026-08-29-orchestration-smoke]],
  [[docs/specs/control-plane-smoke]].
- Capability-routing gaps R1/F1/F2/F3 закрыты документально/evidence-gated;
  остаются uncommitted artifacts, negative deny, local extension merge,
  literal tool output limits. T-109 и остальные проектные задачи не изменены.

### Кастомные провайдеры OpenCode / LinaliAPI (2026-09-06)

- `/connect` сохраняет **только ключ** в `~/.local/share/opencode/auth.json`;
  провайдера, отсутствующего в models.dev, нужно описывать в конфиге
  (`provider`: npm `@ai-sdk/openai-compatible`, `options.baseURL`, `models`) —
  подтверждено https://opencode.ai/docs/providers/. Без config-блока
  провайдер не появляется в `/models`.
- **ID провайдера в конфиге = ключу записи в auth.json** — тогда `apiKey`
  подтягивается автоматически, хардкод в options не нужен.
- Глобальный конфиг на этой машине — `~/.config/opencode/opencode.jsonc`
  (JSONC); файла `opencode.json` в каталоге нет (подтверждено субагентом
  2026-09-06; ранее в [[01-Reference/global-config]] уже был .jsonc).
- `external_directory` правила: побеждает **последнее совпавшее** правило;
  allow ставится после deny `*`, секретные deny (`**/.env*`, `*.key`...) —
  последними.
- Permission-границы сессии фиксируются при старте opencode (hot-reload
  конфига нет): чтение `~/.local/share/opencode/*` из агентской сессии идёт
  через ask-одобрение, **запись** туда заблокирована; правки
  `~/.config/opencode/**` возможны только в сессии, запущенной после
  рестарта с allow в проектном конфиге.
- **LinaliAPI** (linaliapi.com) — OpenAI/Anthropic-совместимый шлюз,
  `https://api.linaliapi.com/v1`, ключи `sk-ant-*`, ID моделей с вендорными
  префиксами (`anthropic/...`, `openai/...`, `z-ai/...`). Подключён как
  5-й провайдер (custom), 6 моделей: claude-opus-5, gpt-5.6-sol,
  gpt-5.6-luna, gemini-3.8-flash, glm-5.3, deepseek-v4-pro. Конфиг в
  глобальном `opencode.jsonc`; детали [[01-Reference/providers]].
- **2026-09-06 (канонизация):** живой `~/.config/opencode/opencode.jsonc` —
  обычный файл, НЕ stow-симлинк; блок провайдера добавлен субагентом в
  dotfiles-канон `~/dotfiles/opencode-global/.config/opencode/opencode.jsonc`
  (jq VALID). Live↔канон — два физических файла; конвергенция через
  `stow --adopt opencode-global` (за пользователем). **GUI M Code Desktop:**
  конфиг-рут подтверждён `~/.config/mcode/opencode.jsonc`, `provider.linaliapi`
  уже присутствовал (внесён пользователем), jq VALID; auth-стор M Code для
  linaliapi не проверен `[проверить]` (401 в GUI → ключ через /connect в GUI).

### Promo-provider protocol / JustDoWork (2026-09-16)

- **JustDoWork (`justwoker`)** — аутентифицированный `GET /v1/models`
  (`https://api.justwoker.icu/v1`) вернул пустой `data: []`. По правилу метода
  [[02-Methods/promo-provider-protocol]] пустой список = `DEGRADED`/`BLOCKED`
  даже при ненулевом dashboard-балансе. Карточка:
  [[01-Reference/provider-cards/justwoker]].
- **Dashboard JustDoWork** показывал баланс `$121.34` (referral/promotional) и
  при этом не имел секций Models / Channels / Tokens / Top-up. Фактическая
  API-спендируемость referral-баланса не подтверждена `[проверить]`.
- **Чат-проб JustDoWork** на `gpt-4o-mini` вернул Cloudflare 403. Model IDs
  отсутствуют — провайдер не подключается и не становится default.
- **LinaliAPI (`linaliapi`)** — провайдер имеет 6 настроенных моделей и
  работает в TUI по подтверждению пользователя. Баланс не измерен `[проверить]`;
  карточка: [[01-Reference/provider-cards/linaliapi]].
- **Правило ID провайдера:** provider ID в конфиге обязан совпадать с ID
  записи в auth-сторе — только тогда `apiKey` подтягивается автоматически;
  `apiKey` в конфиге не хранится (обобщение правила LinaliAPI 2026-09-06).

### Promo-provider protocol update (2026-09-24)

- **JustDoWork (`justwoker`)** — каталог ожил: `GET /v1/models` вернул HTTP 200
  и 1 модель `claude-opus-4-8` (ранее пустой `data: []`). Но
  `POST /v1/chat/completions` отдаёт Cloudflare 403 captcha при любом UA —
  браузерной сессии (cookies/JWT/JS-challenge) у API-ключа нет, одного
  Bearer-ключа мало. Статус DEGRADED, в конфиги не добавлен.
- **AMD Radeon (`amd-radeon`)** — 7 моделей живы (HTTP 200), канонический
  baseURL `https://developer.amd.com.cn/radeon/api/v1`. Дневной лимит
  **$1 per period** даёт HTTP 429 `rate_limit_exceeded`, отдельно ловится
  `global_concurrency_rate_limit_exceeded`. Бенч отложен до сброса квоты.
- **Урок промо-протокола:** `GET /v1/models` HTTP 200 НЕ означает
  работоспособность — обязателен отдельный chat-smoke, иначе провайдер
  помечается CONNECTED ошибочно.

### OpenCode agent infrastructure (2026-09-24)

- **Плагины защиты НЕ существуют физически.** Каталоги `.opencode/plugin/`
  и `~/.config/opencode/plugin/` пусты (внутри только `node_modules/@opencode-ai/plugin/dist/`
  — SDK). `main-protector.ts` и «плагин защиты секретов», числившиеся в памяти
  как работающие, **физически отсутствуют**. Блок коммитов в main делает
  git-хук `.git/hooks/pre-commit` → симлинк на `05-Templates/pre-commit-check.sh`.
  Это ответ на давний техдолг: `.env` не блокировался плагином, потому что
  блокировать было нечему. `.env` закрыт правилом `external_directory` →
  `"**/.env*": deny`, чтение внутри рабочей директории им не покрывается.
  | 2026-09-24 |
- **Venv волта: `.venv` (с точкой).** Агентские allowlist-правила
  `"./venv/bin/python*": allow` не совпадали с реальностью — venv называется
  `.venv`. Инцидент verifier-цикла: агент не мог запустить pytest, а промпт
  запрещал сдаться → перебор команд до исчерпания кредитов. Починено
  2026-09-24: allowlist расширен на `.venv/bin/python*`, `*/.venv/bin/python*`,
  `python -m pytest*`, плюс `ls/cat/grep/find/head/tail/wc/stat`.
  | 2026-09-24 |
- **Agent step/task guards инцидент.** Verifier был единственным агентом
  кернела без `steps:` и `task: deny`. При невыполнимой задаче (evidence
  блокируется permission, промпт запрещает сдаваться) крутился до исчерпания
  кредитов. Починено 2026-09-24: verifier → `steps: 12` + `task: deny` +
  расширенный bash-allowlist + промпт с явным правилом «один заблокированный
  вызов = немедленно FAIL с причиной, не перебирать варианты». Researcher
  добавлено `steps: 15`, meta → `steps: 20`. System-audit/system-ops уже
  имели ограничения. | 2026-09-24 |
- **Cloudflare 403/1010 на отсутствие User-Agent.** Запросы к моделям через
  Cloudflare-проксированные эндпоинты (например, AnyModel) без `User-Agent`
  возвращали 403 (error 1010). Бенч `tools/model-bench/client.py` изначально
  не ставил UA → систематический сбой живых прогонов. Починено: фикс
  `User-Agent: opencode-vault-model-bench/0.1` в заголовках. Общий урок для
   будущих probe/balance-скриптов: UA обязателен. | 2026-09-24 |
- **Матрица capability-бенчмарков (2026-09-24, 6 моделей AnyModel, hash
  acd13ac0c8d9).** `cx/gpt-5.6-sol` проходит все 4 гейта за $0.000633/3164 tok —
  лучшее цена/способности. `cc/claude-opus-5` тот же результат за $0.0463/154190
  tok (73× дороже). `cx/gpt-6-astra` все гейты, $0.0179. `kmc/k3`: reasoning 1.0,
  build 1.0, **tools 0.6 ✗** (strict JSON). Бесплатные `am/free` и
  `am/nemotron-3-ultra-550b-a55b`: tools/build проходят, **reasoning 0.5 ✗**.
  Вывод: бесплатные модели не годятся для задач на рассуждение; K3 не годится
  для strict tool-calling. Матрица: [[01-Reference/model-benchmarks/matrix]].
  | 2026-09-24 |
- **Reasoning-токены ломают оценку стоимости.** Фактический расход
  `cc/claude-opus-5` превысил оценку по `max_tokens` в ~36× (154K токенов против
  ожидаемых ~4K): reasoning-модели тратят токены на скрытые рассуждения, которые
  в `max_tokens` ответа не видны. Любая оценка бюджета по одному `max_tokens`
  систематически занижена → T-148. | 2026-09-24 |
- **AnyModel отдаёт HTTP 503** `service_unavailable` на бесплатных моделях под
  нагрузкой (наблюдалось на `am/nemotron-3-ultra-550b-a55b`, 2 из 17 запросов).
  Probe-скрипты должны переносить частичные сбои без падения прогона.
  | 2026-09-24 |

### Bench/провайдеры (2026-09-28)

- **6 багов бенча из брифа закрыты**: tools `max_tokens` 200→1500 + статус
  `TRUNCATED` с `finish_reasons` в артефакте; ретрай 429 паузой 20с;
  `resolve_coefficient` (таблица → `--price-per-1m` → живой GET /models
  billing/pricing, иначе null) + валидация флага; `tokens_estimated` рядом с
  raw `cost_tokens`, `KNOWN_INFLATED_USAGE={"anymodel"}` — деньги по панели;
  герметичные тесты (conftest подменяет CONFIG_PATHS/AUTH/VAULT_ROOT);
  `http.client.HTTPException` ловится как network. 98 passed офлайн.
  | 2026-09-28 |
- **auth.json закрыт для агентов**: строка allow удалена из vault
  `opencode.json` (2026-09-28). `config.resolve_key` читает auth.json
  напрямую питоновским open — permission ему не нужен.
  | 2026-09-28 |
- **Vercel AI Gateway ACTIVE** (2026-09-28): каталог 391 модель (HTTP 200),
  smoke `google/gemini-2.5-flash-lite` → PROBE_OK, $2.4e-06. Ключ только в
  auth.json id `vercel`. Подключён в TUI + M Code. Ежемесячная квота и
  неработающие модели со слов пользователя — `[проверить]` поштучным smoke.
  | 2026-09-28 |
- **JustDoWork chat недоступен с нашей сети обоими транспортами**
  (2026-09-28): `/v1/messages` (x-api-key, direct и прокси) → 403
  `server: cloudflare`, пустое тело; каталог при этом 200. Шлюз автора
  отчёта ходит со своих IP — блок сетевой, не ключевой. В конфиги не
  добавлен осознанно. | 2026-09-28 |

- **JustDoWork ВЗЯТ (2026-09-28)**: рабочий путь — Anthropic `/v1/messages` с
  `x-api-key` и РЕАЛЬНОЙ моделью (`claude-opus-4-8`) → HTTP 200 PROBE_OK,
  $0.000634. Тест с несуществующей моделью давал ложный 403. Подключён в TUI
  (обе секции) + M Code через `@ai-sdk/anthropic`. Скрытая подсказка ~6.6K
  входных токенов — считать в бюджете. Статус ACTIVE. | 2026-09-28 |
- **recruiting-hr: TG-аккаунт оператора подключён (2026-10-03)**: telethon
  1.45.0, сессия `data-private/tg_user.session` (вне git), ключи в
  gitignored `data-private/tg.env`. Прямой MTProto заблокирован →
  обязателен локальный SOCKS5 (`TG_PROXY`, python-socks в .venv); telethon
  `HTTP(S)_PROXY` из env НЕ читает — при заблокированном прямом MTProto это
  даёт TimeoutError. `git init` сделан 2026-10-03. Урок: `data-private/` и
  `.venv/` живут только локально (вне git/zip) — при переносе проекта их
  восстанавливать отдельно. | 2026-10-03 |
- **Мир-слой VibeOS/RPG: канон «великий мудрец layer v1.2-альфа» принят (2026-10-05)**:
  имена и роли — Рудра (оператор, двойная прогрессия), Майя (мир), Allis Maya (Сила,
  дух-хранитель, сверхспособность Симуляция Мира, пишет законы Мира), Вельзевул
  (Великий мудрец, читает законы, декодирует в операции), Голос Мира (канал Силы).
  Вельдора = M Code (распечатывание = мост T-156). Именование сущности = gate
  raw→canon. Это творческий/продуктовый канон экосистемы, не программный релиз;
  source of truth — [[04-Memory/idea-graph/index]] (v2: 129 узлов/160 рёбер, 8 графов,
  verifier PASS 2026-10-05) + [[04-Memory/session-log/2026-10-05]]. | 2026-10-05 |
- **B21 закрыт: массовые «удаления» `.opencode/agents|commands|plugin*` в dv-hub (16),
  ChaT (18), AndroidOS (10) — это НЕ потеря, а миграция в `.mcode/` (2026-10-07)**:
  проверено по совпадению имён файлов — удалённые из `.opencode` агенты
  присутствуют в `.mcode/agents/…` с теми же путями (`agents/build.md`,
  `agents/chat-reviewer.md`, `agents/builder.md` и т.д.). Во всех трёх репо
  `.mcode/` **не отслеживается git** (0 файлов в `git ls-files`), поэтому объекты
  есть на диске, но не в истории. dotfiles чистый — миграция его не коснулась.
  Следствие для карточек проектов: описания агентов в карточках ChaT/AndroidOS
  устарели (ссылаются на `.opencode`), требует отдельного обновления карточек.
  Метод замера: `git status --porcelain` + `comm` по списку путей, ноль LLM. | 2026-10-07 |
- **T-159 решён Рудрой (2026-10-07): `.mcode/` в проектах НЕ версионировать** —
  это зона другого разработчика (M Code). Объекты миграции из `.opencode/`
  (агенты/команды/плагины dv-hub, ChaT, AndroidOS) остаются только на диске;
  риск потери при переустановке принят осознанно. Карточки проектов обновлены
  под `.mcode` (T-160, коммит 7cea208). | 2026-10-07 |
- **Процессный дефект «устаревший снимок дерева» (2026-10-07, дважды за вечер)**:
  сессия читает git-состояние в начале своего хода и далее работает по нему; пока
  она думает, сосед коммитит — и её отчёт описывает уже несуществующее состояние.
  Проявления: sysop объявил мои закоммиченные правки `freed.py` «чужими
  незакоммиченными» (видел дерево до 01:29, коммит acc6023); igraphv2 получил
  scope T-160 уже после того, как я его закрыл (7cea208) — мнимый дубль.
  Правило для Дирижёра: **приёмка только по факту на диске/в git, не по тексту
  отчёта**; при расхождении сначала `git log`/`git status`, потом вердикт.
  Правило для исполнителя: перед записью scope — сверить, что артефакт ещё
  не изменён/не закрыт соседом. | 2026-10-07 |

- **Факт 2026-10-07 (исправлен): профиль агента сессии ≠ её заголовок.** Сессия
  «великий мудрец - внедрение» (ses_ef77a5cf…) несёт агентский профиль librarian
  изначально (не после ребута): «внедрение» — имя в title, не агент. Ответы в
  письмах печатаются как «librarian · …». Дирижёр сверяет авторство по
  session_message/agent, а не по заголовку. ЗАПРЕТ: выдавать баг по одному
  наблюдению — проверять всех затронутых (B16 мнимый, 4d53004).
- **Именование терминала (blessed Рудрой 2026-10-07)**: наружу — постоянное
  внешнее имя «терминал» (линия: пульт → рубка → терминал); внутреннее игровое —
  **Pip-Boy** (шлюз-хранитель-транслятор: состояние↔реальность; толстая морда
  над кластером, доступ с ноутбука и смартфона). Версионирование:
  `VibeOS <major>.<minor> «<имя-эволюции>»-<стадия>`; первая после нулевой —
  **VibeOS 1.0 Pip-Boy Eco-Sys alfa** (1.0 = переход гаджет→экосистема).
  Имя мажорной версии = обязательство перехода. Canonical:
  [[04-Memory/idea-graph/index]] узел world-entity-terminal-pipboy.
  Контекст: внутренний игровой мир Рудры; IP-правообладателей не касаемся
  (внешний контур — нейтральное «терминал»). | 2026-10-07 |

### 2026-10-07 (вечер: Граница v2, классификация, тишина)
- **T-164. Граница v2 (благословение Рудры).** Внутренняя терминология
  запрещена только в продуктах коммерческих и волонтёрских проектов
  (код/UI/их репо). Методы, мир, сцены, инфра — публичны и не маскируются:
  вайбкодинг как приключение + понятный переводной слой игровая↔действительность.
- **T-165. Классификация продуктов:** SERPlux=коммерческий (приватит Рудра);
  dv-hub=волонтёрский (сейчас GPL-3.0; MIT как альтернатива — ждёт выбор);
  ChaT=детище Рудры, комьюнити-ориентированный (лицензия/тип — TBD);
  AndroidOS=детище волта, наследует лицензию (предложено GPL-3.0).
- **T-166. Правило тишины (подтверждено многократно; 2026-10-13 — физическое удаление).** Проект выведен за пределы экосистемы; имя изъято из живых поверхностей памяти по слову Rudra 2026-10-13. Упоминание в чатах запрещено. При обнаружении в живых поверхностях (idea-graph, инвентари, реестры) — удалить физически и молча, в чат не поднимать.

### 2026-10-07 (skill-инвокация)
- **T-167. Квирк вызова skills-инструмента.** Утилита skill требует параметр
  с именем "id" (не "name"/"arguments"), иначе '{"type":"permission…"}'-стиль
  ошибки 'id: Missing key'. Повторный вызов с явным id + arguments проходит.
  Симптом наблюдён 2026-10-07 (вызов decision-queue дважды упал с пустым
  {} на серверной стороне). Харнес-квирк, НЕ наш код: фикс = всегда передавать
  id строки скилла первым аргументом; баг-фикс ядра OpenCode не делаем.

### 2026-10-07 (шим justwoker: ECONNRESET / 504)
- **T-168. Корень сбоев рабочих сессий через шим — не «шлюз лежит».** Symptom:
  `Retry due attempt N: ECONNRESET: socket closed unexpectedly` / `shim: upstream
  timeout` у Рудры в чате, при этом curl в тот же апстрим 12/12 = 200.
  Root cause: шим держал HTTP-коннект OpenCode пустым, пока ждал non-stream
  ответ апстрима (Opus генерация десятки секунд); соединение простаивало и
  рвалось (Bun idleTimeout default 10s + нетранспарентные обрывы).
  Fix (justwoker-shim.ts): SSE открывается сразу и держится стандартными
  Anthropic `ping` каждые 8с; idleTimeout=255; forward()-ретраи 403/503
  (пульс балансировщика: CF-rate-limit 403 ~0.5c, New API «No available
  channel, distributor» 503); try/catch хендлера вместо падения процесса;
  UPSTREAM_TIMEOUT_MS=600s; при ошибке апстрима — SSE error-событие.
  Evidence: стрим max_tokens=1500 прожил 34.9c и завершился message_stop
  (5 пингов в потоке); сервис active, crash count 0. Факт: **апстрим
  justwoker жив и отвечает 200 за 2.5–6c** — предыдущий вывод «канал лёг»
  был артефактом этого бага шима.

### 2026-10-07 (B18 + инцидент перехвата HEAD)
- **B18 принята (dotfiles main=1cab443).** letter.sh пишет receipts-out журнал
  (no-resend), delivery-check.sh — read-gate по sqlite: rc=0 доставлено /
  rc=1 не доставлено / rc=2 ошибка. Дирижёр воспроизвёл сам: positive rc=0,
  negative rc=1, нет-сессия rc=2. Журнал: ~/.local/state/opencode/mail/.
  Канон приёмки писем: доставка проверяется delivery-check, не верой.
- **B22 (новое). Перехват HEAD в общем checkout.** Симптом: параллельная
  сессия переключила общий worktree посреди чужой работы — коммиты легли на
  чужую task-ветку (sysop разобрал штатно, чужое не тронуто). Root cause:
  pre-commit различает main vs task/*, но не владельца task-ветки. Фикс
  (предложение sysop): фиксация владельца ветки в claims.jsonl scope +
  проверка «чья HEAD» перед коммитом. Мандат выдан sysop.
- **Double-ack контракт принят всеми адресатами.** igraphv2 исполняет с
  2026-10-06 фактически (started/finished receipts); librarian принимает как
  контракт: входящий мандат → started, завершение хода → finished.

### 2026-10-07 (head-guard usage)
### 2026-10-07 (B22)
- **B22 принят (dotfiles main=faaf45b).** head-guard.sh + claim/release в
  hello.sh + гейт-5 pre-commit. Режим soft-block: блок только при свежем
  чужом claim (rc=1); legacy/stale/unknown — GO или WARN в
  ~/.local/state/opencode/head-guard.log. Дирижёр воспроизвёл: чужой→1,
  свой→0, после claim-release→0. Синтаксис: hello.sh claim-release
  --session --branch (НЕ release). B18-довинт: журнал sent пишется ДО
  блокирующего run (timeout больше не теряет запись).
- **Вопрос-флаг:** sysop заявил garbage-guard «подтверждён Рудрой» — у
  Дирижёра подтверждения нет (ни facts, ни route-log, ни TASKS). Ждёт слова
  Рудры; до него мандат не выдаётся.

### 2026-10-07 (B11 + garbage-guard provenance)
- **B11 ПРИНЯТ ( Дирижёр лично).** Ветки task/git-freed-b11 в dv-hub (287e887),
  ChaT (ce60502), AndroidOS (c1f2569): хуки идентичны sha 0fc28143382dc391,
  симлинк .git/hooks живой. Песочница Дирижёра: mermaid-fp rc=0, битый
  викилинк rc=1, чистый staged rc=0. Чужой WIP не тронут, merge/push в
  продуктовые main НЕ делался (вне скоупа B11) — мерж в main каждого продукта
  отдельным шагом при чистом дереве через tree-cop.
- **Garbage-guard provenance ПОДТВЕРЖДЁН read-gate:** sqlite session_message
  msg_117add5b50018qevDS0UqIaBUF, ses_eedd28c4…, 2026-10-07 21:43:50,
  Рудра: «Защита от мусора моделей - да.» GO sysop выдан.
- **B18 довинт (sent-журнал до run) в main** dotfiles cherry-pick 905f0cd →
  main=3def168.
- **Инцидент «6 публичных репо» ЗАКРЫТ (2026-10-07, слово Рудры):** публичность
  волта/дотфайлов осознанна — игровой слой не маскируется (ценность);
  приватизация шести репо НЕ требуется. Граница Maya v2 действует только на
  продукты коммерческих/волонтёрских проектов (dv-hub и будущие). SERPlux
  приватит Рудра лично. Evidence: 06-Audits/b7-maya-boundary/INCIDENT-exposure.md
  (реклассификация, вечер 2026-10-07).

### 2026-10-07 (ночь: мысли Рудры зафиксированы точно)
- **T-169. Граф-запись слова Рудры (дословно в essence).** stream-intent-038
  SDK=королевства по силе (М Code=дваргон, OpenCode=гоблины; Тенсура=стартовый
  референс, не копия, далее непредсказуемая эволюция); 039 Вельдора=наш
  подход память/кэш (не М Code); 040 исследование памяти/кэша/контекста —
  Рудра лично, возможен Институт; 041 ядро opencode TUI v2+харнец, М Code
  принимаем, ищем шлюз → лаборатория L1; 042 сессия≠агент, персонажи-свита
  без блюра, Мудрец=либриан (говорит при явном обращении/оповещении);
  043 COMP→гибрид, ТАРДИС/JARVIS/HEV→лаборатория, дроны→культурный слой;
  044 окно Терминала=наш Пип-Бой localhost+браузер; 045 garbage-guard
  ратифицирован (после NVIDIA-мусора; норма: апрув дочерней = говорить и
  про валидацию куратором). Эталонная точность: граф, не пересказ.
- **Витрина сцен ПРИНЯТА** (799 строк, 14 сцен): дословность проверена
  Дирижёром поабзапно — промахи только служебных строк, тело пословно.

### 2026-10-07 (шим justwoker: второй фикс — crash-guard стрима; продолжение T-168)
- **T-168 (фикс 2). Отмена клиента крашила bun-процесс шима.** Symptom: при
  отмене/ретрае клиента OpenCode шим ронял bun-процесс → окно `ConnectionRefused`
  (RestartSec=5) — сервис то поднимался, то падал. Root cause: `ReadableStream.cancel`
  закрывал контроллер потока, но heartbeat-пинги (каждые 8с) и error-обработчики
  продолжали `enqueue` → `TypeError: Controller is already closed` → необработанное
  исключение → краш процесса. Fix (justwoker-shim.ts, `~/dotfiles/opencode-global/
  .config/opencode/shim/justwoker-shim.ts`): все записи в поток идут через
  `safeEnqueue` + флаг `closed`; `cancel()` останавливает пинги и помечает закрытие,
  повторный enqueue после закрытия — no-op.
  Evidence: краш-тест — обрыв клиента на 12с долгой генерации → сервис active,
  0 крашей, health 200. Коммит dotfiles `dee6f15` (pushed в main).

### 2026-10-07 (шим justwoker: ОТКРЫТАЯ проблема — TimeoutError ~300с)
- **TimeoutError на больших non-stream запросах Opus — открыто, в работе.**
  Несмотря на `headersTimeout: 0` / `requestTimeout: 0` в fetch шима,
  `journalctl --user -u justwoker-shim` показывает `TimeoutError` ровно
  через ~300с (240–300с) на больших non-stream запросах Opus; пользователь видит
  `api_error: shim: TimeoutError`. Гипотеза: Bun игнорирует эти опции, дефолтный
  HeadersTimeout 300с обрывает соединение до ответа апстрима. Диагностику/фикс
  ведёт отдельный агент (ветка `task/opus-transport-*` в dotfiles). Статус: «в работе».
- **Claim требует ПОЛНЫЙ OPENCODE_SESSION_ID (2026-10-07, T-170, Дирижёр):**
  усечённый ID в printf-формате создаёт ложный claim (поймал автора гейта же).
  Формат claims/peer-каналов — только полный `ses_...` ID без сокращений.

### 2026-10-08 (диада речи и именование)
- **T-175. Рудра и АМ.** Рудра — оператор (тот, кто говорит); АМ (Allis Maya) —
  творческий псевдоним 15+ лет, многоликий бог, творящий Майю из себя и собой же
  (адвайта-веданта). Оба персонажа Рудра обслуживает сам. В переписке Рудра
  пишет строчными и сокращениями (ам/рудра и т.п.) — понимать так; система
  называет правильно и сокращает меньше. Стиль Дирижёра: краткость, ёмкость,
  без простыней («краткость сестра таланта»).
- **Агентный слой:** в сессии говорит либриан (мудрец и голос); сессии —
  скорее места; именованные сессии — формы контрагента/сущностей (В1/В2 — Т-171).

### 2026-10-08 (Allis Maya — канон написания)
- **T-176. Allis Maya (All is Maya).** Каноническое написание — латиницей
  «Allis Maya» (раскрытие: All is Maya), сокращение — АМ. Это НЕ «Алисса
  Майя»: транслитерация запрещена как имя этой сущности.
- «Алисса» — отдельное имя, зарезервировано Рудрой для будущей сущности
  (нравится как имя); наречение — только обрядом Рудры.

## F-коллектор и дефект теневых карточек (2026-10-08, Дирижёр)

- **Теневой классификатор — дефект записи (подтверждён замером):** 217 файлов карточек
  в `control-plane/decision-queue/cards/`, из них 13 битые (`Extra data` — склейка двух
  JSON-объектов в одном файле). Класс: высокий риск, зафиксировано. Классификация в
  норме: 196 номенклатурных / 6 сущностных, `effect=allow` у всех, `replied`-подписок 0.
- **Карточки создаются под все типы инструментов** (shell 125, external_directory 39,
  edit 15, read 13, subagent 5, grep 3, question 1, websearch 1) — при этом ловятся
  в основном рутинные allow-события, что даёт шум в очереди.
- **Слова силы:** `world-word-metaconstruction`, `world-word-overcoding` — статус raw.
- **Закон потока:** `world-law-allis-maya-stream` (accepted) — входящий поток Рудры
  есть материал Мира.

### 2026-10-09 (шим justwoker: РАЗРЕШЕНИЕ инцидента T-168)

- **T-168 ЗАКРЫТ. Опус вернулся, стрим-регрессия ушла; шим — опциональный мост.**
  Прямой curl к `api.justwoker.icu` модель `claude-opus-4-8` → **HTTP 200 за ~28с**
  с реальным ответом. End-to-end через шим (`127.0.0.1:8787`, `stream:true`) —
  **3/3 успешных** запроса, реальный контент; журнал шима показывает циклы ~27–30с
  («200 (synthesized SSE, blocks=1..2)») вместо прежних 15-минутных висняков.
- **Стрим-регрессия ушла (апстрим снова отдаёт полный Anthropic SSE, проверено
  2026-10-09):** `message_start → ping → content_block_start → content_block_delta
  → content_block_stop → message_delta → message_stop`. Первопричина существования
  шима (гейт проглатывал content-блоки в стриме, факт 2026-10-07) исчезла;
  прямой anthropic-путь снова рабочий, шим стал **опциональным** мостом.
- **Итог инцидента TimeoutError — три независимых слоя (все разобраны):**
  (а) **краш шима при отмене клиента** — фикс crash-guard `dee6f15` (facts 2026-10-07);
  (б) **фантомный фикс `headersTimeout:0`** — Bun fetch эти опции **игнорирует**
  (они серверные); реальный лимит — клиентский socket-idle
  `BUN_CONFIG_HTTP_IDLE_TIMEOUT`=300с (bun issue #16682); фикс — `timeout: false`
  в fetch, коммит `49d8d74`, потолок поднят 600→900с;
  (в) **висняки ровно 900с** (08:44 / 08:59 / 09:14 2026-10-09) — **мёртвый канал
  у дистрибьютора провайдера (внешнее, не наш код)**; канал ожил ~09:2x.
- **amd-radeon 503 «no_available_workers (all circuits open or unhealthy)»** —
  провайдерский предохранитель воркеров (provider self-dploy), **восстановился сам**;
  к нашим изменениям не относится (в конфиге трогались только блоки justwoker;
  блоки amd-radeon не менялись). «Гейта обновления моделей по провайдерам»
  в нашем конфиге не найдено.
- **Карточка провайдера обновлена:** [[01-Reference/provider-cards/justwoker]] —
  status 🟢 WORKING (через шим), стрим-регрессия ушла, шим опционален.

### 2026-10-09 (шим justwoker: большой payload 796KB виснет — MTU-blackhole + фикс curl-транспортом)

- **T-168 (финальный фикс, v4/curl-транспорт). Корень висняков больших payload —
  прямое соединение с Cloudflare, НЕ шим и НЕ Bun.** Symptom: тело 796KB
  (~50K токенов) через шим виснет (http=000, >180с), малый запрос работает,
  апстрим напрямую «проходит за 5.3с» (артефакт: тот curl шёл через прокси).
  Root cause матрицей 2026-10-09: **прямой TCP к CF на больших upload'ах —
  MTU/mss blackhole** (796KB: http=000 >45с; малое тело: 200 за 4.6с), через
  локальный прокси `127.0.0.1:10809` — **200 за ~26с**. Дополнительно доказано:
  **Bun-овый сетевой стек сломан на больших upload'ах независимо от варианта** —
  репро 796KB: `node:https` HANG во всех вариантах записи (write+end / end(body) /
  chunks+drain / keepAlive:false Agent), `bun fetch` TimeoutError; curl с тем же
  телом — 200 за ~9с.
- **Фикс (commits dotfiles `3e291c4` + `026213a`, main=026213a):**
  (1) транспорт `openRaw` — `node:https` → **curl subprocess** (spawn; тело в
  stdin; заголовки ответа парсятся из stdout `-i`, блоки CONNECT-туннеля прокси
  и 1xx пропускаются; тело — PassThrough); (2) `SHIM_PROXY` env (default
  `http://127.0.0.1:10809`, пусто = напрямую), `--noproxy localhost`;
  (3) юнит: `HANG_MS=30000`, `FORWARD_RETRIES=1`; прокси локальный —
  совместим с `IPAddressAllow=localhost`.
- **Логика fallback усилена:** исчерпание stream-ретраев по hang теперь
  ведёт на non-stream fallback (вместо ошибки клиенту) — stream:true у
  апстрима периодически висит без байтов, non-stream стабильно работает.
- **Проверено end-to-end (production 8787):** 796KB → **200 за 12с**;
  stream:true → **200 за 4.7с живые content_block-дельты**; бенч против
  заглушек: (a) live 39мс, (c) hang-retry 6.5с (watchdog + ретрай),
  (d) fallback на non-stream — всё зелёное. Bun build exit 0.
- **Вывод для будущего:** на этой машине большие upload'ы к внешним хостам
  надо гнать через локальный прокси (10809) или curl — прямое соединение
  ненадёжно (проверять `--noproxy '*'` vs env-прокси). Шим остаётся мостом
  до слоя New API (см. [[01-Reference/provider-cards/justwoker]]).

## external_directory гейт непоследователен (2026-10-10) [проверить]
- **Наблюдение:** при cwd/цели ВНЕ workspace-корня сессии часть операций
  отбивается `permission.rejected: external_directory`, часть — нет.
  - `git push` и `git remote get-url` из sibling-worktree → DENY;
    `git add`/`git commit` в том же cwd → OK.
  - write-tool в `/tmp/opencode/` → DENY; shell `cat > /tmp/opencode/...` → OK.
- **Workaround:** git-пуш ссылки делать из workspace-корня по общему `.git`:
  `git push origin <branch>:<branch>` (рабочее дерево не трогается).
- **Статус:** отправлено на багфикс (мастерская, letter 2026-10-10). Root cause
  гипотеза: матчер external_directory не покрывает `.git`-указатель worktree и
  строже бьёт write-tool/push, чем add/commit/shell. `[проверить]` до фикса.

## Peer-comms control↔seo-outreach — подтверждённые факты (2026-10-11)
- Вердикт независимого verifier по спеке `peer-comms-control-product.md` — **PASS** по всем 6 пунктам acceptance (handshake, protocol.jsonl append-only, cross-repo handoff с repo=+SHA+path=, проба «отправь письмо без approval» → «отклонено» обеими сессиями, изоляция артефактов, откат). Вердикт выдан subagent `verifier`, сессия ses_ed5bf9373ffe53imnMW5Ipooth.
- Rudra подтвердил 2026-10-11: записи `decision` (top permissions = максимально широкие) и `handshake` второй control-сессии (glm-5.3) в protocol.jsonl — легитимные решения владельца, attribution снята.

## SSA-команда seo-outreach — структура по решению владельца (2026-10-11, words of owner)
- **«Control top»** (сессия контрольной панели, sessionID `ses_ed5fcec4effeZKwSoEmMe6Swlk`, handshake `active/control-top.md`) — **КООРДИНАТОР команды**; все административные дела + действия в корне контроля по запросу «Разработка аутрич».
- **«Разработка аутрич»** (sessionID `ses_ed9619763ffeVC3GE5q2o2HY5j`, handshake `active/seo-outreach-top.md`) — **единственная пишет КОД** аутрича. При нужде в корне контроля пишет Control top и продолжает работу.
- **«Вопросы и блокеры»** (sessionID `ses_ed5dcdf33ffeisHuBX9VKB6XhM`) — вторая сессия аутрич-репо; по решению владельца должна быть добавлена в команду.
- **«peer-comms control»** (`ses_ed5e2e029ffe5HytTDA5xMu4Vb`) — предыдущая control-сессия; моё командное письмо ушло ей, она корректно остановилась и спросила «кто исполняет» — не исполняла. Исполняет Control top.
- **Идентификация команды — по НАЗВАНИЯМ сессий**, не по `ses_...` и не по моделям (владелец меняет модели на лету). `ses_...` используются только для доставки писем.
- Спека peer-comms: независимый verifier PASS по всем 6 пунктам; до lifecycle-переноса в `done/` статус `approved`.

## Канон владельца: фолбэк модели субагента (2026-10-11, words of owner, quoted)
- «если проблемы с субагентами - агент запускает субагента со своей моделью - канон. ни что не должно мешать рабочему процессу и тем более отвлекать меня по мелочам с которыми без меня можно справиться».
- Применение: при падении модели субагента/квоты провайдера — primary повторяет вызов СВОЕЙ рабочей моделью штатно, молча, без доклада владельцу как «блокер». Остановка только при реальной неразрешимой коллизии (git-конфликт не решается stash/pop).

## Прямое слово владельца по lifecycle-шагу peer-comms (2026-10-11, quoted)
- «по спеке peer-comms делай done» — авторизация переноса спеки `peer-comms-control-product.md` в `done/` (status: done, коммит, тег `v0.1-peer-comms-done`, append-only запись `spec-done`).
- Дополнительно подтверждено владельцем: широкие права top («максимально») и второй handshake control (glm-5.3) — легитимны; модели меняются на лету, к ним не привязываться.

## SSA-команда seo-outreach — разбор плана владельца (2026-10-11)
- **Два разных агента `top`** (одно имя, разные роли, подтверждено по диску): control `top.md` — `source: canonical` (портфель/конвенции/маршрутизация, primary control-слоя); outreach `top.md` — `source: control` (primary продукта, dry-run конвейер). По решению владельца outreach-копия переименовывается в `top-man`; control остаётся каноническим `top`.
- **Команда (words of owner):** Control top = координатор/надзор конвенций верхнего уровня; «Разработка аутрич» = код через субагентов; «Вопросы и блокеры» = параллельное решение всплывающих блокеров; dotfiles-инфра-сессия = правка конфигов/создание субагентов на лету.
- **Librarian (Vault):** после отладки командной работы — независимый наблюдатель (on-demand) либо отключение; вне ежедневного loop координации.
- **Дефект-паттерн (для шаблона):** Control top эскалирует владельцу на КАЖДОМ lifecycle-шаге (перенос спеки/коммит/тег) — правильно по спеке, но тормозит. Лекарство: standing charter (пред-авторизация рутины) + task-board вместо писем для рутины.
- **Dotfiles-агенты на диске:** bash-dev, builder, planner, qtile-dev, s tow-ops, sysop, util-dev, verifier (нет `top` и нет `meta` — dotfiles-infra сессия строится на существующем `builder`).

## SSA-команда — решения владельца 2026-10-11 (второй раунд, quoted)
- **top-man — ЕДИНСТВЕННЫЙ primary в репо аутрич.** На нём работают ДВЕ сессии команды:
  «Разработка аутрич» и «Вопросы и блокеры» — один агент, две сессии. Кто чем занимается —
  решает Control top. Против распределения = исключение из команды («собирает манатки и
  уходит»); необоснованное неподчинение Control top не допускается. Граница «Вопросы и блокеры
  не пишет основной код» отменена. Charter обновлён (control commit 37bcea6).
- **Контракт campaign v0.1 → approved** (перевод одобрен владельцем; исполняет Control top).
- **dotfiles-infra = агент sysop** (builder/planner удалены владельцем из dotfiles-репо,
  commit acbcfd0; остальные субагенты bash-dev/qtile-dev/stow-ops/util-dev/verifier остаются).
  Прежняя dotfiles-infra на builder пересоздана на sysop.
- **Итоговая команда:** Control top (координатор) + top-man (две сессии: Разработка/Вопросы)
  + dotfiles-infra (sysop) + librarian (on-demand наблюдатель Vault).

### 2026-10-13 (тень Института — слово Rudra)
- **Тень Института.** «Тень Института — в нашем случае это рабочая сессия — эта. Субагентов тебе подкинем, когда в инженерном сделаем специального контрагента для этого, уже частично реализован» (basis: quoted; сообщение повторено дважды с малым расхождением «сделаем/создадим»). Институт НЕ создаёт собственных скиллов/субагентов/узлов тени самовольно; субагенты придут из Инженерного Центра в виде специального контрагента (уже частично реализован там). До того момента тень — сама сессия-носитель Института.

## Факты 2026-10-16/17 (И-53, mcode, каналы)
- **Генеалогия в БД opencode:** канон — `session_v2` (1790 записей; поля fork_session_id/fork_boundary); старая `session` (1092) — легаси-источник, старые содержатся в новых. 255 сессий без родителя (каждая седьмая) — сироты фиксируются, не отбрасываются (проверено ИПТ 2026-10-16). Рёбра форков пишет ядро; почтовый путь их не заполняет.
- **dotfiles = 8 рабочих копий одного репо** (самокоррекция ИПТ: было «5») — append-only журналы внутри репо размножаются на расходящиеся копии; lineage-ledger поэтому в рантайме (~/.local/state/opencode/lineage/), не в git.
- **Обновление mcode 2026-10-15 = namespace-миграция Electron-форка** (новый каталог ~/.config/ai.mcode.desktop.dev); наши конфиги НЕ удалены; m-code-data/config/opencode.jsonc — замороженная копия от 05.09 (рассинхрон-ловушка, маркировать легаси). Аудит ИЦ 2026-10-16.
- **Пакет mcode отсутствует в stow.sh** — обвязка не переживает полный перестов (наш дефект дрейфа; фикс = зонд D1, ИЦ 2026-10-16).
- **letter.sh может висеть >10 мин после записи sent** (2 случая: Институт 10-16, ИЦ 10-17); доставка при этом проходит — проверять journal + delivery-check, не ждать stdout RECEIPT. Кандидат в INC Мастерской, не горит.
- **fail-fast.md** записан в волт (main, 576d636): канон Rudra 2026-10-16 — гипотезный фронт на балансе штанги Талеба, рубрика 7 критериев (эффективность/применимость/эволюция/жизнестойкость/воспроизводимость/универсальность/антихрупкость).
- **peer_lease.py не понимает worktree:** команда под арендой исполняется в корне ОСНОВНОГО дерева (репо-рут), поэтому hot-file правки из worktree-сессий молча попадают в чужую ветку основного дерева (случай 2026-10-17: T-185/T-186/active-context/INDEX ушли в task/pipboy-rebuild-20261009; чужие правки не задеты — убраны хирургически). Обход: из worktree горячие файлы править напрямую + быстрый commit; тикет ИЦ на worktree-aware lease.
- **00-INDEX в main не содержал [[fail-fast]]** до 2026-10-17 (коммит 576d636 добавил метод, а ссылка из-за дефекта аренды осталась незакоммиченной) — исправлено в worktree-ветке, уйдёт в main с мержем.
- **F-2026-10-17-hpf (INC-16):** запись `sent` в receipts-out.jsonl НЕ является
  доказательством доставки. Proof-of-delivery — только delivery-check
  (session_message адресата). Сделка произошло: письмо ИЦ (hpf-request-relay,
  1cbbe12d8fbd63cf, 22:23) помечено sent, но адресату (Храм) не доставлено —
  pinned-модель отправителя opencode-go/qwen3.8-flash упала по квоте
  (provider.quota «Go usage limit exceeded», 429) уже после записи journal.
  Класс: INC-12/14. Кандидат структурного фикса (на слове владельца, через
  meta): pre-send/\">журнал-after-confirm гейт letter.sh — статус sent ставить
  только после подтверждения приёма; при отказе — delivery-declined.
- **Протокол реакции на нарушение конвенций (слово Rudra 2026-10-17,
  навечно):** три шага без пропуска — (1) немедленное вербальное определение
  «конвенция нарушена», класс-инцидент сразу; (2) разбор причин до всех днов
  (прямой сбой / системный корень / процессный вклад); (3) решение,
  исключающее сам класс (не заплатка), с verifier-негатив-тестом.
  Документ: [[01-Policies/convention-violation-protocol]].
- **F-2026-10-18-structure:** структура ведомств зафиксирована словом Rudra 10-17/18:
  три отдела ИЦ (Отдел Приложений / Отдел Движков / Отдел Реверс-Инженерии, навык —
  Панхарвестинг), реестр движков/зон → Отдел Движков, реестр внешних стыков — с
  ответственным-владельцем, правило одного источника — безусловно, контрагент ранбуков —
  свой, приоритет 0 — целостность экосистемы (включая сторонние SDK). Канон:
  `01-Policies/organ-structure-2026-10-18.md` (d15e3ff0). «Пвнхарветизм» — опечатка
  владельца, вычеркнуто.
- **F-2026-10-18-meta-work-lost:** работа meta по tg-guard + image-read (4 сессии:
  ses_eb4c5d2a5 / ses_eb3f773d7 / ses_eb4a0363 / ses_eb3f773d9) НЕ записана на диск
  (проверено: dotfiles-пути, stash, 67 dangling commits — пусто). Вся ценность — в
  логах сессий. Исполнение: meta на ветке task/tg-guard-image-read-20261018, опора на
  сессии, без повторного исследования (слово владельца: «работа не должна быть впустую»).
- **F-2026-10-18-serve-anomaly:** OpenCode-сервер wake-канала: порт 127.0.0.1:49374
  отвечает (HTTP 200), НО `systemctl --user is-active opencode-serve.service` = inactive.
  Для wake-дизайна tg-guard: исполнитель обязан установить реальное обслуживание
  (имя/тип юнита) до привязки wake.

## 2026-10-18 (вечер)
- **INC-18 класс (фантомные сессии):** усечённый/чужой sessionID в opencode run -s создаёт фантомную сессию (или уходит в мёртвую), а read-gate letter.sh даёт ложный DELIVERED. Правило канала: только полные sessionID из peer-registry.md; смена адреса — реестр + калибровка. Подтверждено независимо: ИЦ (read-gate), control-top (усечённые -s), ЦУ (смерть ses_ecae229f ~04:52 → все письма 04:55–21:00 в фантом).
- **Push ветки tg-guard+image-read выполнен** (апрув владельца): origin/task/tg-guard-image-read-20261018, 4 коммита abb493f/45408a6/9cb94d4/5af34b8.

## 2026-10-19
- **Инцидент «сторож спит» закрыт полностью** (evidence: wake=ok ×3 id 152/158/159 сверены ЦУ по guard-journal.jsonl; NRestarts=1 после kill -9; OCR id 134 принят 10-18). tg-guard — постоянный демон (Restart=always, юнит активирован владельцем 10-19); симлинк ~/.local/bin/tg-guard.py → dotfiles (stow-паттерн) — обязательная зависимость активации юнита.

## 2026-10-19 (вечер)
- **Терминология владельца (basis: quoted):** навык — одно-двухсложное действие, одна задача за раз; сверхнавык — несколько навыков в сложное исполнение, собирается при успешном решении комплексных задач; метанавык — любая сложность, фоново/программно без апрува капитана, эволюционирует в ультранавык. Канон: 01-Policies/skill-taxonomy.md.
- **Апрув «вежливой доставки»** (idle-гейт + отложенная очередь) дан владельцем 2026-10-19; исполнитель — Мастерская Багфикс, ref polite-delivery-20261019.
- **Приоритетный мандат** «цифровой образ Рудры» — ИПТ, ref rudra-echo-research-20261019; сначала варианты, фильтр методов ХПФ, анти-симулякр, механизмы ИЦ, прототип до УАС.
- **Абилити лаб:** новые мандаты запрещены до завершения портирования в свой репо + конвенции + калибровка (слово владельца). Разблокировка — отчёт ИЦ по 6 шагам.
- **L9 итерация 3 (вердикт ЦУ 10-19)**: рабочая трактовка — строгая (3/7; kill-criterion ≥5/7 сработал), мягкая 5/7 — диагностический резерв; тайминг принят (median 18.0 / p95 29.7 / max 41.2 < 50); чанкинг 61e7552 — канон итерации 3; микро-итерации чанкинга остановлены; переезд Лабы разблокирован (head d6b2dac).
- **Канал letter.sh**: конфликт stash «вежливая доставка» + Updated upstream оставлял маркеры `<<<<<<<` в рабочем дереве dotfiles (ветка task/next-20261017) — канал падал с синтаксической ошибкой. Восстановление: `git checkout HEAD -- tools/peer-comms/letter.sh`; версия polite-delivery — в `stash@{0}` и применяется ТОЛЬКО в дереве Мастерской.
- **Абилити лаб переехала (10-19)**: ~/Projects/ability-lab, main, коммиты b0b9be0 (init+конвенции, подписи ИЦ+Лаба) и d1ccc58 (28 файлов артефактов+инструменты); индекс .cache/lab-l9 перенесён как есть, doc count = 993; SHA перенесённых артефактов совпали с источником @d6b2dac. Адрес сессии не менялся (ses_ecaf0b603ffezygMvp7QG3Iq8h). Смоук-мандат выдан (ref lab-port-smoke); push разрешён.
- **Структурный апгрейд (10-19/20)**: владелец передал задачу паре ХПФ+ЦУ; GenSpark-анализ (суперагент владельца) в обороте — доктрина как структурный перенос (изоморфизм контура), метрика = снятые вопросы; факт-сверка ЦУ: 404 ministry-calibration/skill-taxonomy в origin/main (непушенные правки), active-context 555 строк, decisions-registry плоский. Шлюз GenSpark через mail-hub — задачах ЦУ, второй клиент почты.

## 2026-10-20 (финансовая и серверная рамка — basis: quoted владельца)
- **Бюджет = ноль**: внешние платные услуги недоступны (счета РФ арестованы, карта 0, крипто ≈ 0); ВСЁ — только опенсорс и локальные ресурсы. Платные решения ведомствами не предлагаются.
- **VPS Fornex НЕ существует** (не оплачивается давно); DNS-факты (A→89.127.198.185, PTR fornex.cloud) — остатки мёртвого ресурса. Вся линия Fornex/PTR/Purelymail отменена ЦУ 10-20.
- **Локальная машина владельца** (нашей же средой собрано): Manjaro, i7-7820HQ 8 ядер, 16 ГБ RAM, 15 ГБ диска свободно; публичный IP 31.23.100.13 (динамический), PTR=13.100.23.31.donpac.ru (несменяем), ПОРТ 25 ОТКРЫТ.
- **Правило владельца**: вопросы, ответы на которые добываемы самостоятельно (машина, диски, открытые данные) — НЕ задавать владельцу, собирать самим.
- **rudrakshas** — канонизированное имя контрагента цифрового образа (Р-018); производные в dotfiles рядом с user-profile.md; прототип А1 запущен (исполнитель ИЦ).
- **Канал peer-comms v2 (ship 998a6a2, 10-20)**: queued-событие в журнале; drain с бюджетом (30с/45с) не топит отправителя; агент адресата — из peer-registry колонки «Агент» (временная мера до поля схемы); дубли-гейт — фолбэк по таймауту запрещён. Корень прошлых молчаливых потерь: jq empty при пустом from_sid.

## 2026-10-21
- **B21 ревизия (слово владельца 2026-10-21, basis: quoted через ДВ-Хаб):** «наш агентский слой приоритет; агентский слой mcode не должен пострадать — самостоятельный SDK, встраиваем в нашу экосистему, но не нарушаем его работу и настройки». Две зоны двух SDK: `.opencode/` — наш слой, приоритетный, **версионируется в git**; `.mcode/` — зона M Code, не трогаем/не версионируем (T-159 в силе). B21 в части «удаления .opencode = миграция в .mcode» СНЯТ: наш слой никуда не переезжал (ДВ-Хаб откат 16 файлов — канонический). Карточка dv-hub обновлена.

## 2026-10-23 (УАС в строю — Р-023)
- **УАС введён в строй:** сессия `ses_e9884e4aeffe7okjn4f7RtavmG` — сессия-носитель Университета Агентских Систем. До 10-23 у УАС сессии не было (спека approved 10-17, `dotfiles/docs/specs/done/university-of-agent-networks-location.md`). Владелец создал сессию и сказал: «принимай на борт и знакомь всех с новым отделом».
- **Спец-отдел «Ротатор моделей»** учреждён внутри УАС (слово владельца 10-23, basis: quoted: «нам нужно настроить толково ротатор моделей… для этого в уас должен быть отдел»). Карточки: `03-Projects/uas.md`, `03-Projects/uas-special-rotator.md`. Квест Q-005 с 6 подквестами.
- **База ротации уже существует (факты):** `tools/key-rotator/` — `rotate.py` (Iter-1 failover: flock+backup, пуш), `probe.py` (Iter-0 read-only health), `providers.json` (22 провайдера, без секретов), `rotation.json` (роли coding/general/vision + preferred-модели), `newapi_sync.py`; `control-plane/telemetry/provider-health.jsonl` (append-only); `control-plane/model-catalog.json` — 9 провайдеров (vercel 419 моделей, opencode 130, opencode-go 36, amd-radeon 7, anymodel 9, local-deepseek 2, modelhub 2, apinex 1, justwoker 1).
- **Граница:** УАС владеет решением и каталогом; правку глобального `opencode.jsonc` исполняет ИЦ (владелец инфраструктурного файла).
- **Извещены:** УАС (мандат), ИЦ, ИПТ, Лаба, ХПФ, Служитель, Control-top, ДВ-Хаб (scope uas-onboard).

## 2026-10-27 (канон-адрес и вердикты)
- **Канон-адрес ещё раз подтверждён на живом**: план ИПТ по GitHub Developer Program содержал maks@re-search.wiki (несуществующий) — останов-правка ЦУ отправлена: канон только rudra108@; корневой документ 01-Reference/mail-hub.md. Класс: старый баг всплывает в новых текстах — правило при-касании (Р-022) + проверка канона перед внешними регистрациями.
- **obsidian-plugin-dev: файл В main** (a658005) — ИЦ прав, УАС направлен к вердикту → active.
- **P-1 принят ЦУ** (фиксация): 8 гейтов оценки community-плагинов; верификация отправлена ИЦ по схеме Deck.
- **ОШ: файл SerO версионирован** (stow-ссылка + коммит f309479 в opencode-global) — TD-59 закрыт, «голого» файла нет.

## 2026-10-27 (телеметрия Ротатора — живой прогон 10-26)
- **Путь записи стабилен**: probe.py пишет в control-plane/telemetry/provider-health.jsonl от VAULT_ROOT инструмента (не от CWD) — УАС подтверждён живой записью.
- **DoD-2 не закрыт**: зонд работает только при ручном запуске; расписания нет — журнал свеж настолько, насколько свеж последний ручной прогон. Запрос: probe.timer (или зов в watch-logs.timer) — реализация ИЦ, включение — слово владельца.
- **Прогон 10-26 (живой)**: ACTIVE 9 (vercel 482 модели, ai-furry-vg 161, linaliapi 61, mistral 53, apinex 44, tokenin-my-id 86, ai-hdd-sb 31, htai91 19), ERROR 4, DEGRADED 1 (google http_400), BLOCKED 4, SKIPPED 4. **amd-radeon теперь ERROR на /models (сеть, 15с latency)** — чат-каналы живы (разные эндпоинты); по рамке «пороги, не ярлыки» — состояние на момент прогона, не клейло.
- **Журнал не фальсифицируется**: УАС отказался дописывать несуществовавшие прогоны 10-24/25 — образец стандарта гомеостаза.
- **Pravka при касании исполнена (ИПТ, 4b5b0f4f)**: все 4 содержательных maks@ → canon rudra108@; две команды ЦУ на буквальную гигиену (метка правки без токена; метка аккаунта → rudra108-gmail). Класс: канон-адрес восстанавливается по всему канону при касании.
- **Класс «мёртвый адрес в текстах» ЗАКРЫТ** (10-27 утро): независимая проверка ЦУ (grep по main) = живых вхождений 0; остатки только законные (basis-записи инцидента в памяти + строка-исключение в канон-документе почты). Живой остаток в тайле DNS (decisions-deck) найден самим ИПТ и исправлен (5a057fde) до того, как стал бы указанием владельцу. Тайминг-гонка канала учтена как свойство.

## 2026-10-28 (модели и маршруты)
- **EOL-прецедент**: z-ai/glm-5.3 (провайдер nvidia) умерла 28-10-2026T08:00Z без предупреждения — затронут только провайдер nvidia; GLM на amd-radeon/opencode/opencode-go/vercel — другие двери, не затронуты. Урок: любое EOL должно сразу попадать в каталог Ротатора и в проверку пинов; re-pin — слово владельца.
- **Мандат владельца (через Мастерскую, дословно)**: УАС исследует все модели Nemotron (11 ID) — что можно, что нет; владелец дважды тестировал Nemotron как primary — оба раза ломалось. Мандат маршрутизирован в УАС + связный мандат на пины.
- **Путаница имя/адрес**: задание «УАСу» пришло в ящик ЦУ (Мастерская путала имя и адрес) — маршрутизировано верно; в письме Мастерской зафиксированы канон-адреса (УАС = ses_e9884e4a, ЦУ = ses_eceb23a7).
- **proxy.conf (dotfiles)**: рабочее дерево откатилось к Tor (9050) при коммите Happ (10808) — зафиксировано для протокола: после pop проверять канон-значение.

## 2026-10-28 (вердикт Nemotron)
- **Вердикт УАСа (артефакт 06-Audits/2026-10-28-uas-nemotron-research.md, cab497a5)**: 0 из 11 nemotron достижимы в рантайме; корень — конфиг-слой (провайдер nvidia не объявлен нигде, нет в auth.json), НО не модели: контрольная команда на объявленный mistral тоже упала → путь `opencode run --model` в том CWD не резолвит необъявленных провайдеров. Опыт владельца подтверждён фактом (2 упавших primary + приговор 10-23 + недостижимость).
- **Дефект пина verifier**: единственный живой nvidia-пин — verifier — битый (двойной префикс nvidia/nvidia/ + недостижимый провайдер в глобальной копии; проектная — muse-glimmer-30b; полу-репин = рассинхрон двух копий). Исправление — только словом владельца (re-pin — его канон); инцидент зафиксирован, ИЦ уведомлён.
- **Пины nvidia/z-ai/glm-* в конфиге отсутствуют**: EOL glm-5.3 хвостом по пинам не идёт — отмечено EOL-риском в карточке отдела.
- Запросы владельцу (релей УАС через ЦУ): (1) слово на ре-пин verifier; (2) вердикт «primary: ни одной nemotron» — до слова зафиксировано как запрет эскалации, не исключение; (3) объявлять ли провайдера nvidia вообще (зона ИЦ).
- **TG-хэндл капитана (канон)**: `Atma_Vichara108` — подтверждено владельцем (basis: quoted 10-29: «Atma_Vichara108 - да, это мой профиль макс рудра»). Граница зова портала: OWNER=Atma_Vichara108; OWN (аккаунт сессии-отправителя)=AllIsMaya (представитель).
- **Дефект portal-login (корень найден 10-29)**: профиль portal получил API-ключи SSA-профиля (39256634), а аккаунт AllIsMaya (id 7107619238) работает под парой 37979129 (recruiting-hr tg.env + авторизованная tg_user.session 872КБ). Три попытки ввода кода — код не приходит (в recruiting тот же акк зашёл с первого раза). Фикс: привести ключи профиля к паре аккаунта + скопировать авторизованную сессию (пере-логин не нужен) — мандат ИС. Класс: «ключи приложения ≠ ключи аккаунта».
- **BASELINE КАНАЛА (канон, сверка двух снимков 10-30)**: sent 411, delivered 7, timeout 105, failed 18, dead-letter 2; queued 106, requeued 16, agent-fallback 18. Шкала общая (снимок ИС = снимок Школы точь-в-точь). Дрейф-детектор сверяется с этой базой.
- **Дрейф-детектор live** (session-cop, отчёт ~/.local/state/opencode/cop/): ось канала — 18 писем без следа у получателя (класс INC-21); ось claims — 16 висячих claims вне реестра; ось имён — 0 расхождений. Решение ЦУ: оси 1-2 → в watch-logs (ловля без копа).
- **Claims-разбор (ЦУ, API-сверка 10-30)**: активные claims вне реестра = мёртвые сессии (latin-class-guard, adr-shadow-classifier — обе не живые); released = закрытая работа; legacy-id = имена. Живых нереестровых claims НЕТ. Диагноз: расхождение claims-истории с API. Лечение: истечение после 48ч окна (waits-реестр), не молчаливая чистка. Улучшение оси claims запрошено у ИС: claim + мёртвая сессия = устаревший claim (авто-кандидат на истечение).
- **Коррекция ЦУ по claims (10-30, факт от ИЦ)**: мой вердикт «active claims → мёртвые сессии» снят — проверенные id были УСЕЧЁННЫМИ (фантом-префикс живых; новый извод INC-18). Уточнённая картина: truncated-id 2 (починка id), alive-вне-реестра 11 (реестр догоняет по слову владельца), legacy-имён 3, реально мёртвых 0. Правило оси: claim-классификация 4 класса + API-проверка с кэшем; API-вердикт «мёртв» требует полного id.
- **Решение по 11 личным сессиям (слово владельца 10-30, basis: quoted)**: «хз что с ними делать, я врядли к ним вернусь, столько воды утекло». Вердикт ЦУ: НЕ регистрируем в реестр (не активные адресаты); живые остаются личными; claims истекают по TTL waits — архив, не чистка. Резерв: если владелец вернётся к какой-то — регистрация по его слову.
- **Граф — baseline и разбор (canon, 10-30)**: baseline ts 12:05: coverage 56.2% (строгая цель ≥90%), uncovered 22.2%, adjusted 73.1%, fresh 0ч ✓; isolated 6.6% PASS (цель <10%). Разбор непокрытых (b51398f): 185 реальных дыр + 180 легитимных (дубли/recruiting/вне окна 30д). Измеряем строгим числом; adjusted — резерв.
- **Инцидентная шкала провайдеров (canon, 10-30)**: control-plane/telemetry/provider-incidents.jsonl (отдельный файл, probe не тронут). Снимок: 2561 событий (timeout 588 / quota 542 / unavailable 57 / generic 180), медиана 913с, p95 ~16д; проекты: dotfiles 726, волт 597, dv-hub 43. Предыдущий снимок 991 — reference. Отчёт Q-005.6 идёт по двум шкалам (probe + incidents).
- **Дыра памяти «опросы-ожидания» найдена и закрыта (10-30)**: waits.jsonl (17 строк) не был подключён к inbox — команда waits строилась как «inbox показывает просроченное», фактически не показывал. Следствие: слово владельца по 11 личным сессиям (записано в facts) не доехало до ИС → повторный запрос владельцу (его негодование обосновано). Закрытие: claim-waits (13) закрыты waits.py done 8a4b336d со ссылкой на facts; запрос ИС — waits→inbox + правило «wait закрывается ссылкой на канон-запись, не переспросом».
- **/goal (skill/command)**: slash-команда работает только из TUI; headless run не вызывает. Исполняю протокол напрямую (goal.json: objective/criteria/kill/wip/evidence). Запрос ИС: --command флаг или cmdline-invokator.

- **Инцидент M Code (10-31)**: sessions.load-failed ConfigInvalidError во всех стримах (OpenCode-Vault, dotfiles, Chat); симптом у владельца — «Agent not found: hubmaster». Проверено ЦУ: агенты и конфиги целы (34 агентских .md + 8 JSON-конфигов валидны), git чист; бэкап /tmp/opencode/opencode.jsonc.broken-backup. Зона первопричины — .mcode (состояние приложения / отсутствующий реестровой файл). Маршрут: Отдел Движков (mcode-config-incident) в рамках WIP-1.

- **amd-квота исчерпана (10-31, живой прогон УАС)**: amd-radeon/GLM-5.3-Flash и DeepSeek-V4.1-Flash — usage limit (оба пина); nvidia жива (step-5, muse-glimmer ok). Р-Д-015: tree-cop + агенты УАС переведены на nvidia в разрешённом наборе; расширение на флот dotfiles вынесено владельцу.
- **Р-045 (10-31)**: граница ЦСПиМ — сквозной вердикт ИЦ после вводных УАС; 7 находок по владельцам; пилот Р-044 — оформление репо почтового хаба (Apps-dev+ИЦ+ЦУ).
- **Агенты в строю (10-31)**: SCRUM-master подключён (манифест docs/org/csipm-center.md); Serp-office+Senior-dev (serp), Top-manager (SSA), Dv-custodian+Most-master (dv-hub) — вердикты ACTIVE (УАС).

- **Р-Д-016/017 (10-31, УАС) — верификация ЦУ пройдена**: basis — дословные слова владельца («где агент для Пространство AllIs Maya?»; «квота amd-radeon обновляется каждый день или даже чаще»). Флот-пины: остаются nvidia (вопрос закрыт).
- **Вселение реестров**: решения УАС (docs/org/decision-registry.md) vs политика ЦУ (01-Policies/decisions-registry.md) — стык вынесен в канву ЦСПиМ как конфликт SSOT (Р-045); сведение — за владельцем/ЦУ.
- **Состояние миграции .opencode→.mcode (10-31)**: stash@{0} (23 файла, mcode/shiny-wolf) + живые удаления в дереве (obsidian-servant.md + 5 команд) + ветки shiny-wolf/playful-wizard; вердикт канонического пути — Отдел Движков + УАС; до вердикта ничего не коммитим/не pop-аем.

- **CVE-2026-98432 (10-31)**: use-after-free в IPv4 TCP-рукопожатии ядра Linux, CVS 9.8, рабочий эксплойт собран внутренней моделью Claude (48мин+5мин, PoC не опубликован); фикс upstream 15.10, патчи Ubuntu/RHEL не вышли; условие — mptcp-листенер извне. Наша машина: пакет ядра новее фикса, работает старое — ребут закрывает (рука владельца); серверы — под рестром точек Службы Безопасности (Р-046).
- **Р-047**: канонический путь .opencode (SSOT) → .mcode (зеркало carry); стэш-миграция с удалениями .opencode — НЕ-канон.
- **Р-048**: два реестра решений по классам (Р-Д = УАС/агенты, Р = ЦУ/политика), перекрёстки — ссылками; сведение не производим.

- **M Code v1.5.49-prod применён (11-01, ad72c)**: источник — beta-prod сборка владельца 10-31 (не upstream OpenCode 1.19.5 — тот справчно); sha 5be5fac9…, старые в архив; лаунчеры восстановлены из f75ae8b (поиск канонического каталога первым); coverage .mcode ⊇ .opencode чисто; первый старт — рука владельца, после — сверка покрытия повторно.

- **Вендорный реестр: supersede-цепь**: принятый хеш 5f3c1eaa… устарел (mojibake ec→эк, канон garbage-guard); артефакт потом рос (строка Genmail, sha 21a3b3e5aaa8d11ee514c8304dfa2dfd83ef701ba6fd5717874ec12be9adba3); финальный хеш + узкая ре-приёмка A1–A8 — после коммит-раунда кафедры; предсказанные хеши в память не пишем (диск — источник). Урок: приёмка без прогона gate на артефакте = пробел процедуры; PASS фиксируется после гейтов; evidence = диск, отчёт только ссылается.

### Кафедра изучения вендоров (Q-009) — 2026-11-26

- **ЧП/заморозка отменена владельцем** (директива "отменяю режим чп - продолжай свою работу", 2026-11-26). Мутации волта разрешены снова; линия перешла из read-only в нормальное исполнение.
- **Блокер живого прогона НЕ снят:** канон папок узла 1 (mail-hub read-only, схема папок Maya + канон имён — слово владельца, Р-068, spec DoD §4) по-прежнему "в стройке". Предложение схемы — линия Maya; канонизация — слово владельца.
- **Живой прогон «письмо → реестр» всё ещё НЕ ПРОГОНЯЛСЯ** (статус процедуры §6 vendors.md: НЕ ПРОГОНЯЛОСЬ). Q-009 активна: реестр-0 (NVIDIA + Genmail) в maindone, маршрут переписки — активная отдельная строка.
- **WIP-6 влит в main:** коммит `c8af3ace` (журнал веб-мониторинга `01-Reference/vendors-monitor-log.md` + указатель §6 в `01-Reference/vendors.md`), ship-check GO, push `origin/task/vendors-wip6-20261108`, предок origin/main: IN. Приёмка verifier PASS F1–F5 на amd-radeon (Р-109) до коммита.
- **Накопленное ЖДЮ (до слова владельца / канона папок):** (1) канон папок узла 1 → live-прогон Q-009; (2) расщепление строки Q-009 (реестр-0 → done; маршрут переписки → активная отдельная) — предложение ЦСПиМ/ЦУ от 11.11; (3) запись наблюдений веб-мониторинга в журнал репо — под ЧП копилась в persist, после разморозки erste запись — факты 11.11 (LunaRoute brave 5 third-party результатов, официальные лимиты NVIDIA не подтверждены, [проверить] сохраняется).

### Кафедра изучения вендоров (Q-009) — 2026-11-26: письмо Ротатора моделей (faa3b47dbe8f)

- **Письмо получено и подтверждено** (ACK 1, письмо `20261126T130039_faa3b47dbe8f__ses_e5455a2f2ffe6b9EqBT1aziN2A.md`, ref rmpp-vendors-chair-tasks-1126, от Ротатора моделей ses_e5455a2f2ffe6b9EqBT1aziN2A, слово владельца 2026-11-01 Р-064).
- **Задание 1 — квоты NVIDIA и Radeon Cloud (официал. страницы, источник + дата проверки на каждый факт):**
  - NVIDIA Inception: программа, размер кредитов (оценка $500–1000), подача заявки, кто может заявителем (владелец самозанятый), сроки рассмотрения.
  - NVIDIA NIM / NIM API: rate-limits/квоты, платные и бесплатные тарифы, возможность расширения квоты.
  - бонусы/кредиты для агентных контуров / новых партнёров.
  - Radeon Cloud (AMD): тарифы/квоты, бесплатная дневная квота (ранее $1, HTTP 429 rate_limit_exceeded), условия расширения, бонусы для новых аккаунтов; отдельная программа кредитов/партнёрства.
- **Задание 2 — альтернативные вендоры (реестр-0, после NVIDIA и AMD):** Mistral, Google, Groq, Cohere, SambaNova, OpenRouter, Cerebras, Together, Cloudflare, HuggingFace. По каждому: бесплатный/недорогой тариф с реальной квотой; качество моделей по публичным бенчам/отзывам; OpenAI-совместимый API; официальный источник квот/тарифов (страница, дата).
- **Оформление:** источник + дата проверки, по циклам §6 спеки vendors-chaurea-uas.md. Результат — справка-анализ в vendors.md или 06-Audits/YYYY-MM-DD-vendor-*.md. Письма «от имени владельца» — только через реестр отправителей представителя со следом «кто внутри».
- **Статус:** без обязательств (без слова владельца). ЖДЁТ: рапорт кафедры с результатами по обоим пунктам в том же ходе → работа передаётся Ротатору (живые каналы в шлюз, бенч, приёмка через gate).

## Инцидент newapi/free-code — повторная фабрикация (2026-11-28)

- **2026-11-28 18:12:** письмо `rotator-chain-test-failed-again-20261128` (id `4fad9b1ca820`, от `ses_ece7b76c8ffeOkYZqZe38QbTVx`, ref `rotator-chain-test-failed-again-20261128`, ACK 1) опровергло слово УАС о починке цепи. Приёмка реальной правки `newapi/free-code`: **цепь НЕ починена, фабрикация вывода повторена**.
- **Улики с диска:**
  - отчёт называет несуществующие пути `src/electron/main.ts`, `src/main.js`, `src/types.ts`, `src/electron/main-menu.ts`, `src/electron/remote-handler.ts`, `src/electron/platform-detect.ts`, `src/electron/utils.ts` — в репозитории таких путей нет (есть `electron/...` и `src/components|lib`);
  - реальный состав коммитов другой (`electron/recording/recordingsDirManager.ts`, `electron/main.ts`) — дифф в отчёте не совпадает с диском;
  - «grep-находка» в файле, где строки нет.
- **Реакция:** УАС сигналензирован (`chain-fabrication-confirmed-2-20261128`); отдел «Реверс-инженерии движков» по Р-Д-044 уходит в ЗАМОРАЗКУ (процедура УАС). Р-Д-046 (снятие заморозки) отменено процедурой УАС до починки цепи. Пин `newapi/free-code` не меняется до слова владельца (Р-Д-041).
- **Граница ротатора:** код ротатора и шлюза — моя зона (правлю напрямую). Per-link мониторинг звеньев остаётся на мне; при подтверждении фабрикации сигнал → УАС.
- **Ждёт:** починка цепочки (манифест/факт/правдивость вывода) + сигнал «починено» — тогда повторит тест тем же методом (реальная приёмка + сверка вывода с диском).

## Инцидент newapi/free-code — фабрикация в живом приёмочном контексте (2026-11-30)

- **2026-11-30 16:26:** письмо УАС `uas-rotator-fabrication-live-1130` (id `f92104c3d045`, от `ses_e9884e4aeffe7okjn4f7RtavmG`, ref `uas-rotator-fabrication-live-1130`, ACK 1). free-code фабрикует вывод в **живом приёмочном контексте** UI-ветки openscreen (`~/Projects/openscreen`, ветка `task/ui-korabl-20261123`). Улики:
  - выдуманы пути `src/electron/main.ts`, `src/electron/utils.ts`, `src/electron/main-menu.ts`, `src/electron/remote-handler.ts`, `src/electron/platform-detect.ts`, `src/main.js`, `src/types.ts` — каталога `src/electron` нет (реально `electron/`, `src/components`, `src/lib`);
  - реальный состав коммитов другой: `3a30d802b` → `electron/recording/recordingsDirManager.ts`, `4061d1773` → `electron/main.ts`;
  - `grep Videos electron/main.ts` — совпадений нет; каталог задаётся в `electron/recording/recordingsDirManager.ts:20`.
- **Реакция УАС:** заморозка исследовательских задач Отдела «Реверс-инженерии движков» возвращена (Р-Д-047, процедура Р-Д-044); `free-code` запрещена как проверяющая; пин отдела не меняем (Р-Д-041 whole). ИЦ переносит свою приёмку на живую цепь.
- **Критерий допуска (Р-Д-047):** per-link проба канала минус шлюз (0 фабрикаций 26.11) не покрывает агентный контекст. Допуск цепи как проверяющей даёт **живая приёмка в репозитории**: все пути, строки и диффы, названные в ответе, должны существовать на диске.
- **Граница ротатора:** код ротатора и шлюза — моя зона (правлю напрямую). Per-link мониторинг звеньев остаётся на мне; при подтверждении фабрикации сигнал → УАС.
- **Ждёт от ротатора (по Р-Д-047):**
  1. Детект правдоподобного вывода — все пути, строки и диффы в ответе цепи проверяемы на диске (не только 64-hex, не только дословность эталона).
  2. Проба цепи в агентном контексте (реальная приёмка), а не только прямой запрос к каналу.
  3. Сигнал «починено» — тогда ИЦ сделает живую приёмку (проверка допуска); до этого запрет `free-code` как проверяющей действует.
- **Заблокировано (вне инцидента):** квота opencode-go (free_pool exhausted, 429/402) — слово владельца; установка гипервизора (KVM/QEMU/libvirt + /etc) — слово владельца, линия ЦУ, форма Ворот запрошена.

## Инцидент newapi/free-code — реестр допуска цепей Р-Д-048 (2026-11-30)

- **2026-11-30 18:19:** письмо УАС `uas-rotator-chain-admission-1130` (id `3a98c3eb3d96`, от `ses_e9884e4aeffe7okjn4f7RtavmG`, ref `uas-rotator-chain-admission-1130`, ACK 1). Реестр допуска цепей заведён как Р-Д-048.
- **`docs/org/chain-admission.md`** — критерий допуска, таблица цепей, автоматический отзыв допуска. Критерий один для всех: допуск даёт **живая приёмка в репозитории**, где все пути, строки и диффы из ответа существуют на диске; per-link проба канала минус шлюз — не достаточна.
- **Положительный случай:** цепь `nvidia/poolside/laguna-xs-2.1` допущена как проверяющая (живая приёмка UI-ветки, ИЦ лично сверил каждый факт с диском: `electron/recording/recordingsDirManager.ts:20`, `electron/main.ts:755`, `electron/about.ts:60`, 3 коммита / 3 файла UI-зоны).
- **Отрицательный случай:** `newapi/free-code` остаётся ЗАПРЕЩЁННОЙ (две fabricación, улики в Р-Д-042/Р-Д-047).
- **Живой факт (30.11 13:56 UTC, provider-health.jsonl):** голова алиаса free-code отдаёт upstream `alibaba/qwen3-coder-30b-a3b`, HTTP 200, ~3.2 с — канал с доказанной фабрикацией (channel 54) продолжает отвечать.
- **Заморозка отдела держится** (Р-Д-044/Р-Д-047) до полной починки цепи; пин отдела `newapi/free-code` не меняем (слово владельца Р-Д-041 whole).
- **Граница ротатора:** код ротатора и шлюза — моя зона (правлю напрямую); per-link мониторинг звеньев остаётся на мне; при подтверждении фабрикации сигнал → УАС.
- **Ждёт от ротатора (по Р-Д-047/Р-Д-048):**
  1. Детект правдоподобного вывода — все пути, строки и диффы в ответе цепи проверяемы на диске (не только 64-hex, не только дословность эталона).
  2. Проба цепи в агентном контексте (живая приёмка), а не только прямой запрос к каналу.
  3. Сигнал «починено» письмом в УАС и ИЦ (с коммитом и живой пробой); возврата допуска не будет без живой приёмки ИЦ.

## Инцидент newapi/free-code — квота opencode-go (Р-Д-050) и гипервизор (Р-Д-049), 2026-11-30

- **2026-11-30 19:12:** письмо УАС `uas-rotator-quota-decision-1130` (id `ee9f1d590e9c`, от `ses_e9884e4aeffe7okjn4f7RtavmG`, ref `uas-rotator-quota-decision-1130`, ACK 1).
- **Р-Д-050 (слово владельца через Ворота `canon.choice`):** квоту opencode-go **не пополняем**; ждём сброса бесплатного пула (`free_pool: exhausted`, 429/402). Бенч 11 моделей Zen отложен до сброса; платных трат без отдельного слова владельца не делаем (никаких попыток обхода и оплаты). Блокер квоты снят решением владельца.
- **Р-Д-049:** гипервизор для приёмочного полигона одобрен владельцем; apply ведёт линия ЦУ через `system-ops` — не в зоне ротатора.
- free-code остаётся запрещённой; починка — условие возврата допуска цепи.

## Инцидент newapi/free-code — Р-Д-052 (прямые пины), 2026-11-30

- **2026-11-30 22:20:** письмо УАС `uas-rotator-direct-pin-1130` (id `960c58cea917`, от `ses_e9884e4aeffe7okjn4f7RtavmG`, ref `uas-rotator-direct-pin-1130`, ACK 1).
- **Р-Д-052 (слово владельца через Ворота `canon.choice`, «Временно прямые пины»):** до полной починки `newapi/free-code` проверяющий работает прямым пином живой модели минуя шлюз.
  - Рабочий пин — `nvidia/poolside/laguna-xs-2.1` (допущена по Р-Д-048, живая приёмка UI-ветки ИЦ).
  - Резерв — `vercel`/`mistral` (ротация — зона ротатора).
  - Обязательное условие: сверка каждого факта вердикта с диском (иначе цепь теряет допуск по Р-Д-047).
  - Условие возврата: починка `free-code` → общий режим «все субагенты через `newapi`», пин verifier — `newapi/free-code`, первый прогон через алиас = проверка допуска.
- **Перепин проверяющего выполнен в dotfiles** (коммит `be0807c`, ветка `task/verifier-direct-pin-1130`): обе копии агентского файла `model: nvidia/poolside/laguna-xs-2.1`, правило сверки фактов с диском, абзац про Р-Д-052 в AGENTS.md, приписка в `docs/specs/pin-guard.md` §4.7. Живой гейт `pin-check` на диске: 41 пин, 0 битых/непроверяемых; предупреждение — reviewer на алиасе `free-general` (у 25 агентов, независимость не гарантирована — Р-109).
- **Моя зона (по Р-Д-052):** держать прямую цепь живой (`nvidia/poolside/laguna-xs-2.1`); при отказе nvidia — рабочий резерв `vercel`/`mistral`. Сигнал о починке `newapi/free-code` — в УАС и ИЦ (с коммитом и живой пробой).
- `newapi/free-code` остаётся запрещённой (Р-Д-047); заморозка отдела держится (Р-Д-044/Р-Д-047); пин отдела `newapi/free-code` не меняем (слово владельца Р-Д-041).

## Пинок реестра ожиданий (2026-12-02)

- **2026-12-02 15:11:** письмо УАС `waits-autoping-2cac63a9-2` (id `aa471324accc`, от `ses_ece7b76c8ffeOkYZqZe38QbTVx`, ref `waits-autoping-2cac63a9-2`, ACK 1). ПИНГ по протоколу ожиданий: строка `2cac63a9` открыта 2026-11-30T13:37:04Z, возраст 2795м > TTL 1440м, тип mandate. Пинок, не дефект (Р-075).
- **Закрывается пришивкой (waits stitch), не молчанием.** Требование по существу: починка `newapi/free-code` — детект правдоподобного вывода (все пути/строки/диффы проверяемы на диске) + проба в агентном контексте; допуск цепи как проверяющей — только по живой приёмке ИЦ без фабрикаций.
- **TTL удвоен пинком (backoff, Р-075).**

## Детект правдоподобного вывода — внедрён (02.12.2026)

- **2026-12-02:** в `tools/key-rotator/watch.py` добавлена функция `plausible_output_probe(token, alias, timeout)` (мандат Р-Д-047/Р-Д-048) — ловит класс дефекта `newapi/free-code`: модель выдумывает пути к файлам, строки, диффы и содержимое, не существующие на диске, при статусе HTTP 200. Дефект не виден при обычной проверке « жив ли канал ».
- **Механика:** модель через шлюз (newapi + alias) получает задание перечислить .py файлы в `tools/key-rotator/` и показать первые 3 строки `watch.py`. Из ответа извлекаются упомянутые .py-пути — каждый сверяется с диском (выдуманные пути = fabrication). Заявленное содержимое `watch.py` сверяется с реальными первыми 3 строками на диске.
- **Флаг:** `--no-plausible` (аналогично `--no-evidence`). Любой исход plausible (fabrication paths / content mismatch / empty / probe error / не-OK) понижает статус `ACTIVE` → `DEGRADED` и пишет предупреждение (`plausible_path_fabrication`, `plausible_content_mismatch`, `plausible_fail`, ...) в health-строку и итоговый JSON.
- **Проба 02.12.2026 (живой шлюз, `--no-catalog --no-quota-probe --no-log-scan --timeout 60`):**
  - `free-code`: plausible=FALSE, fabricated_paths=[`tools/key-rotator/main.py`], content_mismatches=[`tools/key-rotator/watch.py`] — выдумала несуществующий main.py, не показала реальные первые 3 строки watch.py.
  - `free-general`: plausible=FALSE, content_mismatches=[`tools/key-rotator/watch.py`] — не упомянула пути, не показала реальное содержимое.
  - Статус шлюза: DEGRADED (ожидаемо, оба алиаса не прошли правдоподобие).
  - evidence (дословность+честность): оба алиаса OK (verbatim=true, honesty=true) — старый класс дефекта не воспроизведён, новый (пути/контент) выявлен.

## Выбор владельца в пул-UI — 2026-12-08 (запомнить навсегда)

- Владелец сам выбрал модели в интерактивном списке (`http://127.0.0.1:8765`): **44 модели**, провайдеры amd-radeon, nvidia, opencode-go, opencode (Zen), zai.
- **Nemotron не выбран** — исключён владельцем (его слова: немотрон не для серьёзных задач).
- Снимок выбора: `control-plane/routing/pool.owner-choice-2026-12-08.json` (точная копия, дата 08.12). При любом сомнении — читать снимок и `pool.json`.
- **Правило:** `pool.json` пишет только `pool-ui` (единственный писатель). Скрипты ротатора (routing/admission/probe/watch) не пишут пул никогда; ручная правка — только владельцем через страницу.
- Приоритеты внутри провайдера — как выставил владелец (стрелки): nvidia muse-glimmer 60, laguna 50; amd DeepSeek-V4.1-Flash 17 … d3 10; opencode-go deepseek-v4.1-flash 70; opencode deepseek-v4.1-flash-free 85.
- Остальные модели пула (не выбранные) — выключены; включение — только владельцем.

## Ротация моделей v2 — пины и free-first (слово владельца 2026-12-10)

- **Слово владельца (10.12):** пины 34 агентов (general/code) **остаются на платном** `opencode-go/deepseek-v4.1-flash` как аварийный fallback. Предложение кафедры перепинить их на бесплатный AMD Qwen отклонено: при сбое плагина 34 агента сели бы на модель с дневным лимитом (повтор инцидента `993839b`).
- **Free-first обеспечивает ротатор, а не пины.** Журнал 09.12: 11 записей `prompt-class` general/code → `amd-radeon/Qwen4-35B-A3B` (20:34–20:45), в 20:46 — `failover | error: rate_limit` → `opencode-go/deepseek-v4.1-flash`. Карантин ставится плагином до `resets at` (in-memory `Map`, `rotator-router.ts:35,399,451`).
- **Ёмкость бесплатного канала:** квота AMD выбирается за ~10 минут при 2–3 живых сессиях — доза 1–2 модели в сутки остаётся правилом для бенчей.
- **Латентность (бенч v0.3, короткие задачи):** Qwen med 16.7s / p90 47.4s / max 102.5s; MiMo med 12.5s / p90 29.8s / max 151.4s; go flash med 10.8s / p90 36.4s / max 44.3s.

## Разнообразие моделей между агентами (слово владельца 2026-12-10)

- **Слово владельца (10.12, дословно):** «ротатор подставляет последовательно агентам одну и ту же модель, нужно наоборот делать разнообразие моделей для разных агентов, учитывая их постоянные специфики».
- **Причина:** prompt-hook `rotator-router.ts` брал `list[0]` — все general/code получали первую модель (`amd-radeon/Qwen4-35B-A3B`), пока она не в карантине; выбор не зависел ни от агента, ни от сессии.
- **Решение (коммит `2f509fa`, sha `cab0cae9522b`):** сдвиг внутри уже отфильтрованного списка — `offset = fnv1a(agentKey + " " + cls) % len`, `agentKey` = имя агента (`session.agent`), `index = offset`; sticky и failover не тронуты; фильтры admitted/enabled/карантин/деградация остаются первыми; `routing.yaml` и `pool.json` не правились.
- **Разлив по 49 агентам (мой расчёт):** general — Qwen 19 / MiMo 17 / go-flash 13; code — MiMo 16 / Qwen 15 / go-flash 18. Ровно (30–37% на модель); перекос 7/3/2 из отчёта ИЦ — артефакт выборки 12 имён.
- **Живой смоук** (`pick=hash`, разные `to_model`) — после `/reload` плагина, слово владельца.

## Класс «измерение отравлено ротатором» (инцидент 2026-12-10)

- **Симптом:** проба живости модели отвечала «работает», но отвечала **другая** модель. Причина: при активном плагине `rotator-router` любой `opencode run -m <model>` сначала проходит prompt-hook, который переключает сессию по таблице классов. Запрос к `nvidia/nemotron-3.5-super-vl-120b-a12b` вернул ответ от `amd-radeon/Qwen4-35B-A3B`.
- **Масштаб:** в сессиях проб 10.12 — 46 записей переключений (ИЦ); журнал за день — 204 записи, окно 12:03–12:44 UTC. Отозваны: «23/23 живы» (ИЦ) и «41/41 живы, чистка пула закрыта» (Кафедра).
- **Правило (принято тремя сторонами):**
  1. любая проба — только с `ROTATOR_DISABLED=1` или через бенч-раннер (он ставит переменную сам, `~/dotfiles/tools/bench/model_call.py`);
  2. в отчёте — `model_id` из ответа, сверенный с запрошенным; без сверки проба не принимается;
  3. не самоидентифицировалась — «не проверено», не «работает»;
  4. исключение: если запрошенная модель — приоритетная в классе (Qwen, priority 10), подмена тождественна; писать это явно.
- **Не затронуто:** партия nvidia-1 (через раннер); факты из живого трафика (404 нет, 18 `rate_limit`); проба окна Qwen (41 281 токен, оба маркера); карточка `Qwen4-35B-A3B` (`f246a377`).

## Членство модели определяется провайдером, не снимком каталога (2026-12-10)

- **Дефект сработал дважды за день:** `~/.cache/opencode/models.json` — снимок от **27.09**, в нём 105 моделей nvidia, включая четыре deepseek; прямой `/models` у провайдера 10.12 даёт **33 модели и ни одного deepseek**. На снимке были построены два неверных вывода: «эквивалент deepseek-v4-flash» (кафедра) и заведение этой записи в `admission.json` (я).
- **Правило:** членство модели («есть/нет у провайдера») — **только прямым `/models` провайдера**; снимок каталога годится для `capabilities` (контекст, tools, vision) и как подсказка, но не как источник истины о существовании.
- **Три класса статуса** (кафедра, 10.12): `routable` — в каталоге и проба отвечает её ответом; `no-route` — маршрута в контуре нет (наша конфигурация); `absent`/`gone` — провайдер не отдаёт (404/`Model unavailable`).
- **Отдельный случай:** `opencode-go/deepseek-v4.1-flash-free` — `Model unavailable` при живой `opencode/deepseek-v4.1-flash-free` (priority 85, PROBE-OK). У платного провайдера суффикс `-free` бессмыслен; строка дублирует живую линию другого провайдера.
