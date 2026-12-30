---
type: Provider Card
title: JustDoWork (justwoker) — provider card
description: "Операционная карточка провайдера JustDoWork (justwoker, New API/One API style). Status WORKING (через шим v4 curl-транспорт): прямое соединение с CF виснет на больших upload'ах (MTU-blackhole), шим гонит через локальный прокси. Стрим-регрессия шлюза ушла 2026-10-09. OpenAI-style /chat/completions закрыт Cloudflare. Баланс $300+."
tags: [reference, provider-card, providers, justwoker]
timestamp: 2026-10-09
checked: 2026-12-08
---

# JustDoWork — provider card

> Каноническая операционная запись по провайдеру. Schema и lifecycle:
> [[02-Methods/promo-provider-protocol]]. Ключей API здесь нет.

## Сводка 2026-12-08 (по шаблону карточки)

### Доступ и лимиты

- endpoint `https://api.justwoker.icu/v1`; **транспорт `anthropic`** — openai-путь `/chat/completions` закрыт Cloudflare, каталог и чат идут по anthropic-пути — `tools/key-rotator/providers.json`.
- шим обязателен для больших payload (MTU-blackhole, прямое соединение виснет), `SHIM_PROXY` — см. разделы ниже (2026-10-09).
- баланс: `$300+` (последнее наблюдение 2026-10-07, пользовательский отчёт) — актуальность не подтверждена — [проверить].
- лимиты/RPM вендором не опубликованы — [проверить].
- здоровье (08.12): **`ERROR http_522`**, latency **19 913 мс** — провайдер не ответил — `control-plane/telemetry/provider-health.jsonl`.

### Каталог моделей (живой, 08.12)

- живой каталог **не читается** (HTTP 522 на пробе); исторически 1 модель `claude-opus-4-8` — `tools/key-rotator/providers.json`.
- в пуле владельца — **нет моделей justwoker** (`control-plane/routing/pool.json`); карточек моделей нет.

### Цены

- вендорских цен нет в источниках — [проверить]; исторически оплата из реферального баланса `$300+`.

### Статус/допуск моделей

- admission: **нет записей** в `control-plane/routing/admission.json`.
- бенч v0.2 (2026-10-07): `claude-opus-4-8` — tools 1.0, build 1.0, reasoning 1.0 PASS, fast ERROR (v0.2 не пригодна для допуска).

### История проверок

- 2026-12-08 — health `ERROR http_522` (19.9 с) — недоступен.
- 2026-10-09 — разрешение MTU-blackhole через curl-транспорт + прокси (разделы ниже).
- 2026-10-07 — бенч v0.2 `claude-opus-4-8` (tools/build/reasoning PASS, fast ERROR); диагноз регрессии стрима.
- 2026-09-16…28 — серия probe (победа → регрессия → фикс), история сохранена ниже.

### Источники

- `tools/key-rotator/providers.json` (`justwoker`)
- `control-plane/telemetry/provider-health.jsonl` (08.12, `http_522`)
- `01-Reference/model-benchmarks/matrix.md` (строка justwoker, v0.2)

## Паспорт провайдера (2026-10-09, история)

| Поле | Значение |
|------|----------|
| `display_name` | JustDoWork |
| `provider_id` | `justwoker` |
| `endpoint` | `https://api.justwoker.icu/v1` |
| `compatibility` | Anthropic-style; OpenAI-style заблокирован CF |
| `status` | 🟢 `WORKING` (через шим v4/curl-транспорт, 2026-10-09); шим обязателен для больших payload — прямое соединение с CF виснет на больших upload'ах (MTU-blackhole) |
| `checked_at` | 2026-10-09 |
| `source` | реферальная программа JustDoWork |
| `account_kind` | `user/promotional referral` |
| `initial_balance` | `$300+` (displayed в dashboard), kind `referral/promotional` |
| `current_balance` | `$300+` (последнее наблюдение 2026-10-07, пользовательский отчёт) |
| `models` | 1 модель: `claude-opus-4-8` |
| `proxy` | обязателен для больших payload: `SHIM_PROXY=http://127.0.0.1:10809` (прямое соединение виснет на больших upload'ах) |
| `expiry` | неизвестен `[проверить]` |
| `risks` | **прямое соединение с CF виснет на больших upload'ах** (MTU-blackhole: 796KB → http=000 >45с напрямую, через прокси — 200 за ~26с; матрица 2026-10-09) — шим с curl-транспортом через прокси обязателен для больших контекстов. stream:true у апстрима периодически висит без байтов — шим фолбэчит на non-stream. OpenAI-путь закрыт CF |
| `next_action` | шим (v4, curl-транспорт + SHIM_PROXY) — рабочий мост; перевод провайдера каналом New API ([[docs/specs/newapi-gateway-layer]]) — при подъёме слоя снять шим |
| `config_targets` | TUI + M Code через `@ai-sdk/anthropic`; в конфиге — шим-baseURL |

## Probe evidence (2026-10-09, MTU-blackhole + curl-транспорт; вечерний фикс)

- **Матрица соединений (тело 796KB):** напрямую к CF — http=000 >45с; через
  прокси `127.0.0.1:10809` — 200 за ~26с; малое тело напрямую — 200 за 4.6с.
  Классический MTU/mss blackhole: большие сегменты не доходят.
- **Bun-сетевой стек сломан на больших upload'ах** (репро 796KB): `node:https`
  HANG во всех вариантах записи, `bun fetch` TimeoutError; curl — 200 за ~9с.
- **Шим v4 (curl-транспорт, `3e291c4`+`026213a`):** production 8787 →
  796KB **200 за 12с**, stream:true **200 за 4.7с живые дельты**;
  бенч (a)/(c)/(d) зелёный.

## Probe evidence (2026-10-09, РАЗРЕШЕНИЕ)

- **Прямой curl к апстриму** `POST /v1/messages`, модель `claude-opus-4-8` →
  **HTTP 200 за ~28с**, реальный ответ.
- **End-to-end через шим** (`127.0.0.1:8787`, `stream:true`) → **3/3 успешных**,
  реальный контент; журнал шима: циклы ~27–30с, строки
  «200 (synthesized SSE, blocks=1..2)».
- **Стрим-регрессия (SSE без content_block) ушла,** но `stream:true` у апстрима
  периодически висит без байтов (2026-10-09 вечер: прямой curl stream:true —
  0 байтов за 60с, потом ожил) — шим держит hang-детектор (30с) и фолбэчит
  на non-stream.
- **amd-radeon:** 503 «no_available_workers (all circuits open or unhealthy)» —
  провайдерский предохранитель, сам восстановился; к правкам конфига не относится.

## Probe evidence (2026-10-07, диагноз; статус регрессии снят 2026-10-09)

Проверено вживую (curl напрямую в upstream, ключ из auth.json):

- **`POST /v1/messages`, `stream` отсутствует/false** → **HTTP 200**, корректный
  JSON: `{"content":[{"type":"text","text":"ACK"}], ...}` — non-stream работает.
- **`POST /v1/messages`, `stream: true`** → HTTP 200, но SSE содержит **только**
  `message_start` → `message_delta` → `message_stop`. События
  `content_block_start` / `content_block_delta` / `content_block_stop`
  (в которых лежит текст) **отсутствуют**. 3/3 попытки, один раз пустое тело.
  → шлюз проглатывает content-блоки в стриме; текст до клиента не доходит.
- **`POST /v1/chat/completions`** (Bearer и x-api-keyhop) → **HTTP 403 Cloudflare**,
  путь закрыт полностью; `/v1/completions` → 401.
- **`GET /v1/models`** (Bearer) → 200, `["claude-opus-4-8"]`, `supported_endpoint_types: ["anthropic","openai"]`.

**Root cause:** регрессия New API-шлюза justwoker на стриминговом
anthropic-пути. Зафиксирована в памяти ещё 2026-10-03 («SSE-блоки режутся,
плагин невиновен»).

**Почему это блокер для OpenCode:** OpenCode всегда использует стриминг
(AI SDK `streamText`); опции «отключить стрим» в конфиге OpenCode нет (проверено
по официальной схеме `https://opencode.ai/config.json`). Поэтому прямой провайдер
`justwoker` в OpenCode отвечает пустотой.

## Временный мост: локальный стриминг-шим (2026-10-07) → опционален (2026-10-09)

Решение оператора: до подъёма слоя New API поднять локальный шим-прокси.

- Шим принимает стрим-запрос от OpenCode → форвардит в upstream **non-stream** →
  сам генерирует корректный SSE (с `content_block_start/delta/stop`, включая
  tool_use-блоки). Non-stream запросы проксируются прозрачно.
- provider-блок `justwoker` в `opencode.jsonc` смотрит на шим
  (`baseURL: http://127.0.0.1:<PORT>/v1`), пакет `@ai-sdk/anthropic` сохранён.
- **2026-10-09:** стрим-регрессия апстрима ушла → шим больше не обязателен,
  стал **опциональным мостом**. Решение о снятии/сохранении — за оператором;
  целевое — канал New API.

## Связь с гибридной архитектурой New API (2026-09-28)

justwoker — key-based провайдер (`transport: anthropic` в `tools/key-rotator/providers.json`,
roles coding/general, priority 15). По [[docs/specs/newapi-gateway-layer]]
целевое состояние — **канал New API** (`newapi/<alias>`), а не отдельный
provider-блок. Шим — переходное решение; bench-gate (`probe ACTIVE → model-bench
PASS → канал`) для permanent-варианта сохраняется.

## Probe evidence (2026-09-28, победа до регрессии)

- **`POST /v1/messages`** (заголовок `x-api-key`, модель `claude-opus-4-8`,
  `max_tokens: 8`) → **HTTP 200**, ответ `PROBE_OK`, usage `input_tokens: 6655`
  (скрытая подсказка ~6.6K — учитывать в учёте), `output_tokens: 3`, cost `0.000634`.
- Ключ: Bearer для каталога + x-api-key для chat — один ключ, разные заголовки.
- **Зависимость рантайма:** пакет `@ai-sdk/anthropic` НЕ встроен в opencode и сам
  не ставится — без него провайдер молча отсутствует в списке моделей
  (`opencode models | grep justwoker` пуст при валидном конфиге). Фикс на чистой
  машине: `cd ~/.config/opencode && bun add @ai-sdk/anthropic`.

## Probe evidence (2026-09-28)

- **`GET /v1/models`** → HTTP 200, `["claude-opus-4-8"]` (каталог жив).
- **`POST /v1/chat/completions`** (Bearer-ключ) → HTTP 403 Cloudflare.
- **`POST /v1/messages`** (x-api-key, напрямую и через прокси) → HTTP 403
  `server: cloudflare`, пустое тело.

## Probe evidence (2026-09-28, мобильная сеть оператора)

- **`GET /v1/models` с телефона** → DNS/TCP/TLS проходят, HTTP 200.
- **`POST /v1/chat/completions` с телефона** → та же Cloudflare 403
  `Attention Required!`. Первый POST дал `000`, повтор — стабильный 403.
- **Итог:** блок chat глобальный, не IP-специфичный.

## Probe evidence (2026-09-24)

- **`GET /v1/models`** → HTTP 200, 1 модель `claude-opus-4-8` (ранее пустой `data: []`).
- **`POST /v1/chat/completions`** → HTTP 403 Cloudflare challenge (три варианта UA).
- **В конфиги не добавлен** — подключать нечего, пока chat отдаёт капчу.

## Probe evidence (2026-09-16)

- **`GET /v1/models` с auth** вернул `data: []` — пустой список моделей.
- **Dashboard** показывает баланс `$121.34` (referral/promotional), секций
  Models / Channels / Tokens / Top-up нет.
- **Чат-проб** на `gpt-4o-mini` → Cloudflare 403.

## Статус

`🟢 WORKING (через шим, 2026-10-09)`. Прямой curl к апстриму `claude-opus-4-8` →
HTTP 200 за ~28с с реальным ответом; end-to-end через шим (`stream:true`) — 3/3
успешных, циклы ~27–30с вместо прежних 15-минутных висняков. **Стрим-регрессия
апстрима ушла:** гейт снова отдаёт полный Anthropic SSE (`message_start → ping →
content_block_* → message_delta → message_stop`) — первопричина шима исчезла.
Временный фикс (шим) остаётся как **опциональный** мост; целевое — канал New API.

**Инцидент TimeoutError — ЗАКРЫТ (три слоя):** (а) краш шима при отмене клиента —
crash-guard `dee6f15`; (б) фантомный фикс `headersTimeout:0` — Bun fetch
игнорирует эти опции (серверные), реальный лимит — клиентский socket-idle
`BUN_CONFIG_HTTP_IDLE_TIMEOUT`=300с (bun #16682), фикс — `timeout: false` в fetch,
коммит `49d8d74`, потолок 600→900с; (в) висняки ровно 900с (08:44/08:59/09:14
2026-10-09) — мёртвый канал у дистрибьютора провайдера (внешнее), канал ожил ~09:2x.
См. [[04-Memory/facts]] (T-168, раздел 2026-10-09 — РАЗРЕШЕНИЕ).

**Шим (2026-10-07, вечер):** стабилен по крашам — crash-guard стрима `dee6f15`
закрыл краш bun-процесса при отмене клиента. Ранее открытый `TimeoutError`
закрыт 2026-10-09 (см. выше).

## Ссылки

- [[02-Methods/promo-provider-protocol]] — метод приёмки.
- [[docs/specs/newapi-gateway-layer]] — гибридная архитектура (шим = временный мост).
- [[01-Reference/providers]] — обзор провайдеров.
- `tools/key-rotator/providers.json` — запись провайдера (probe-слой).
- [[04-Memory/facts]] · [[04-Memory/active-context]]
## Веб-исследование ИПТ (2026-10-29, ref justwoker-research; письмо 8b1b8ffd5283)

Кто это: JustDoWork — community relay station на панели New API
(QuantumNous/new-api) за Cloudflare; оператор анонимен, официального сайта/
ToS/SLA нет, домен .icu. Класс «free-credit relay»: панели живут неделями,
каталоги прямо предупреждают «keep a second base URL ready».

- **Кредиты**: регистрация GitHub OAuth (аккаунт 365+ дней) + Turnstile;
  бонус $50–80; ежедневный чек-ин ~$22–30 (расхождение по источникам/датам);
  баланс во внутренних юнитах ≠ доллары, конвертация скрыта.
- **GitHub zhonggy/justwoker** — скрипт авто-чек-инов (Qinglong), не оператор.
- **Почему модели исчезают**: оператор вручную курит каталог по группам
  ключей; статус сайта флапает (ai-relay: «unavailable» 10-10; ai-coding-
  welfare: «reachable» 10-29); «заявленное ≠ выданное» (каталоги рекламируют
  opus 4.8/5 — по факту у нашего ключа 1 модель).
- **Расхождения с нашей базой**: OpenAI-путь каталоги называют рабочим, наш
  живой тест — 403 Cloudflare (база сильнее); чек-ин $30 — верх диапазона.

**Вердикт**: только экспериментальный канал низкого приоритета (в ротаторе
priority 15), никогда критичным; секреты/чувствительное не слать (релей видит
весь трафик; канон Р-Д-006). Ре-пин стратегических агентов на amd/nvidia
исполнен (реестр Р-Д-008). Карточка дополнена, вопрос «кто такой» закрыт.
