---
type: Provider Card
title: AMD Radeon Cloud Token Factory — provider card
description: "Операционная карточка провайдера AMD Radeon Cloud Token Factory. Официальный бесплатный API от AMD. Status CALIBRATE: probe пройден, DeepSeek-V4-Flash работает."
tags: [reference, provider-card, providers, amd, radeon]
timestamp: 2026-09-23
checked: 2026-12-08
---

# AMD Radeon Cloud Token Factory — provider card

> Каноническая операционная запись по провайдеру. Schema и lifecycle:
> [[02-Methods/promo-provider-protocol]]. Ключей API здесь нет.

## Сводка 2026-12-08 (по шаблону карточки)

### Доступ и лимиты

- endpoint `https://developer.amd.com.cn/radeon/api/v1` (OpenAI-совместимый, также конверт Anthropic на `/v1/messages`); канонический id — `amd-radeon`, `amd` — алиас того же ключа и счётчика.
- **дневной кап на КЛЮЧ: 1 pt/сутки**, сброс 16:00 UTC (00:00 Beijing); при исчерпании HTTP 429 — `tools/key-rotator/providers.json`, `01-Reference/vendors.md` (живая проба 07.12.2026).
- **RPM:** 30 RPM на ключ, 120 RPM на IP, 8 одновременных запросов на ключ; **шлюз — 20 RPM на аккаунт** (окно 60 с) — `01-Reference/vendors.md`, проверено 07.12.2026.
- поля API с суффиксом `_usd` несут pts, не доллары — `01-Reference/vendors.md`.
- здоровье (08.12): `ACTIVE`, 16 моделей, latency 1323 мс, `balance_unknown` — `control-plane/telemetry/provider-health.jsonl`.

### Каталог моделей (живой, 2026-12-08T13:32:48Z)

`provider-models.json` (живой `/v1/models`, 16 моделей): Clef, d3, d3-flash, DeepSeek-V4.1-Flash, DeepSeek-V4-Flash, Gemma-4-31B-IT, GLM-5.3-Flash, Hy4-flash, Inkling-2-Mini, MiMo-V2.6-Flash, MiniCPM5-2B, MiniCPM-V-4.7-1B, MiniCPM-V-4.7-35B-A3B, Qwen3.8-27B, Qwen3.8-Flash-Next, Qwen4-35B-A3B.

- **DeepSeek-V4-Flash-Vision-Exp в живом каталоге отсутствует** (08.12) — модель автоотключена в пуле (`control-plane/routing/pool.json`, `auto_disabled`).
- в пуле владельца — 8 моделей; карточки: `01-Reference/model-cards/amd-radeon/`.

### Цены

- биллинг в pts за 1M токенов (`guides/token-factory`); цена конкретных моделей пула — [проверить: вендорская страница цен Token Factory]
- известные цены новых моделей: Gemma-4-31B-IT и MiniCPM-V-4.7-* — $0.035/$0.07 за 1M — `01-Reference/vendors.md`, 07.12.2026

### Статус/допуск моделей (на 08.12)

| Модель | admission | Роль | Основа |
|---|---|---|---|
| `DeepSeek-V4.1-Flash` | **partial** | не допущена в code/build/reasoning | v0.3: 13/14, PARTIAL reasoning_hard (390 вместо 360) |
| `DeepSeek-V4-Flash` | **admitted** | только `review` | v0.3: 10/12, PARTIAL (build_base_02 таймаут, tools_hard_01 без JSON), vision unsupported |
| `DeepSeek-V4-Flash-Vision-Exp` | **absent** | — | нет в `/v1/models` 08.12 |
| `GLM-5.3-Flash`, `Hy4-flash`, `MiMo-V2.6-Flash`, `Qwen4-35B-A3B`, `d3` | записи нет (`not-benched`) | — | бенча v0.3 нет |

Faithfulness обеих прогнанных моделей — `pass` (F1–F5, F4 refusal, fabrication 0, cost $0.0117 и $0.0157).

### История проверок

- 2026-12-08 — v0.3 прогон двух DeepSeek (см. выше), живой каталог 16 моделей, отсутствие Vision-Exp.
- 2026-11-07 — матрица v0.2: DeepSeek-V4-Flash tools/build/reasoning PASS; DeepSeek-V4.1-Flash и GLM-5.3-Flash — только tools; MiMo-V2.6-Flash build ERROR, reasoning 0.5 FAIL.
- 2026-11-19…20 — уточнение квоты (1 pt/сутки), снижение приоритета AMD ниже nvidia.
- 2026-09-23/24 — первичные probe (разделы ниже, история сохранена).

### Источники

- `01-Reference/vendors.md` (запись AMD Radeon Cloud, дополнение 07.12.2026)
- `tools/key-rotator/providers.json`, `control-plane/telemetry/provider-health.jsonl` (08.12), `control-plane/routing/{pool,admission}.json`
- `~/.local/state/opencode/bench/amd-radeon_*/` и `bench/provider-models.json`

## Журнал probe (история, без изменений)

### Probe 2026-09-23 … 2026-09-24

| Поле | Значение |
|------|----------|
| `display_name` | AMD Radeon Cloud Token Factory |
| `provider_id` | `amd-radeon` |
| `endpoint` | `https://developer.amd.com.cn/radeon/api/v1` |
| `compatibility` | OpenAI-compatible |
| `status` | 🟢 `CALIBRATE` |
| `checked_at` | 2026-09-24 |
| `source` | официальный бесплатный API от AMD |
| `account_kind` | `promotional/free` |
| `initial_balance` | бесплатно; дневной лимит **$1 per period** (HTTP 429 `rate_limit_exceeded`, подтверждён 2026-09-24) |
| `current_balance` | дневной лимит $1 исчерпан на 2026-09-24 (`rate_limit_exceeded`) |
| `models` | 7 моделей: DeepSeek-V4-Flash, GLM-5.3-Flash, MiMo-V2.6-Flash, MinerU2.5-Pro, MiniCPM5-2B, Qwen3.8-27B, Qwen3.8-Flash-Next |
| `proxy` | не нужен (работает напрямую из РФ) |
| `expiry` | неизвестен `[проверить]` |
| `risks` | китайский домен (возможны гео-ограничения), **ОДИН ключ работает для всех моделей** (подтверждено 2026-09-23), квота не видна |

## Probe результаты (2026-09-23)

### ✅ Пройдено
- DNS резолвинг: `143.64.80.214` (IPv4)
- `/v1/models`: 7 моделей доступно
- DeepSeek-V4-Flash chat: ответ "OK", 14 токенов (prompt=12, completion=2)
- Прокси: не нужен

### ️ Проблемы
- Qwen3.8-Flash-Next: ✅ работает с ключом DeepSeek (Hello → 27 токенов, reasoning 16)
- GLM-5.3-Flash: at capacity (100% загрузка)
- MinerU2.5-Pro: 0% idle + LIMITED FREE
- MiniCPM5-2B: слишком маленькая (2B параметров)
- Qwen3.8-27B: большая, но медленная (11.7% idle)

### Модельные ID (для конфига)
```json
{
  "DeepSeek-V4-Flash": { "name": "DeepSeek V4 Flash", "attachment": false, "reasoning": false, "tool_call": true, "temperature": true },
  "Qwen3.8-Flash-Next": { "name": "Qwen 3.8 Flash Next (Vision)", "attachment": true, "reasoning": false, "tool_call": true, "temperature": true },
  "MiMo-V2.6-Flash": { "name": "MiMo V2.6 Flash (Vision)", "attachment": true, "reasoning": false, "tool_call": true, "temperature": true }
}
```

## Probe результаты (2026-09-24)

- **Канонический baseURL** — `https://developer.amd.com.cn/radeon/api/v1`
  (совпадает с карточкой и конфигом). Попытка `api.cloud.amd.com` дала HTTP 000 —
  это ошибка librarian, НЕ смена эндпоинта.
- **`GET /v1/models`** → HTTP 200, **7 моделей** (те же: DeepSeek-V4-Flash,
  GLM-5.3-Flash, MiMo-V2.6-Flash, MinerU2.5-Pro, MiniCPM5-2B, Qwen3.8-27B,
  Qwen3.8-Flash-Next).
- **Бенч (профиль tools,fast) провалился — HTTP 429 двух видов:**
  `Daily usage limit exceeded: maximum $1 per period` (`rate_limit_exceeded`)
  и `Model API rate limit exceeded` (`global_concurrency_rate_limit_exceeded`).
  Дневной лимит исчерпан.
- **Бенч отложен до сброса квоты.**

## Статус

`🟢 CALIBRATE`. Probe пройден, DeepSeek-V4-Flash работает; дневная квота
**$1 per period** (2026-09-24). Бенч отложен до сброса квоты. Следующий шаг —
подключение в конфиги OpenCode (TUI global, dotfiles, M Code).

## Ссылки

- [[02-Methods/promo-provider-protocol]] — метод приёмки.
- [[01-Reference/providers]] — обзор провайдеров.
- [[01-Reference/abuse-providers-inbox]] — таблица всех промо-провайдеров.
- [[04-Memory/facts]] · [[04-Memory/active-context]]
