---
type: Provider Card
title: Vercel AI Gateway — provider card
description: "Операционная карточка провайдера Vercel AI Gateway. Status ACTIVE: каталог 391 модель, smoke-чат PROBE_OK. Ключей API здесь нет."
tags: [reference, provider-card, providers, vercel]
timestamp: 2026-09-28
checked: 2026-12-08
---

# Vercel AI Gateway — provider card

> Каноническая операционная запись по провайдеру. Schema и lifecycle:
> [[02-Methods/promo-provider-protocol]]. Ключей API здесь нет.

## Сводка 2026-12-08 (по шаблону карточки)

### Доступ и лимиты

- endpoint `https://ai-gateway.vercel.sh/v1` (OpenAI-совместимый); ключ только в auth.json (id `vercel`), в `.env` отсутствует.
- **free tier неполный:** часть zero-price моделей отдаёт HTTP 403 «Free tier users do not have access» (reflection/beam, reflection/beam-free, humansand/ampersand-v0.1); stealth/glyph-cluster требует Pro с купленными кредитами — `tools/key-rotator/providers.json`.
- работают и бесплатны (`usage.cost = 0`, `market_cost = 0`): `recursive/flint-v1.0`, `nvidia/nemotron-3.5-lightning-free` — там же.
- точная сумма бесплатного ежемесячного кредита и RPM **не опубликованы** — [проверить: официальная страница квот] — `01-Reference/vendors.md`, 07.12.2026.
- BYOK на free недоступен, обязателен способ оплаты; при превышении HTTP 429 — `01-Reference/vendors.md`.
- здоровье (08.12): `ACTIVE`, **531 модель** в каталоге, latency 697 мс, `balance_unknown` — `control-plane/telemetry/provider-health.jsonl`.

### Каталог моделей (живой, 08.12)

- 531 модель (probe health); `01-Reference/vendors.md` на 07.12 указывает 494 — каталог растёт, расхождение дат, не ошибка.
- в пуле владельца — **нет моделей Vercel** (`control-plane/routing/pool.json`); карточек моделей нет.
- известные рабочие кандидаты: `recursive/flint-v1.0` (пин verifier 19.11, живая сессия), `nvidia/nemotron-3.5-lightning-free` (только tools, build ERROR — как замена не годится).

### Цены

- бесплатные модели — `usage.cost = 0`; платные списывают баланс (пример: qwen-3-14b) — `tools/key-rotator/providers.json`.
- точные цифры тарифа — [проверить: страница Vercel AI Gateway].

### Статус/допуск моделей

- admission: **нет записей** — модели Vercel в `control-plane/routing/admission.json` отсутствуют, роутинг их не использует.
- вердикт реестра: частично подходит, планировать нельзя (квоты не опубликованы) — `01-Reference/vendors.md`.

### История проверок

- 2026-12-08 — health `ACTIVE`, 531 модель.
- 2026-12-07 — запись вендора в реестре (бесплатный кредит не опубликован, BYOK недоступен).
- 2026-11-19 — пин verifier на `recursive/flint-v1.0`; nemotron-lightning — только tools.
- 2026-09-28 — probe: 391 модель, smoke `google/gemini-2.5-flash-lite` → `PROBE_OK` (раздел ниже).

### Источники

- `01-Reference/vendors.md` (запись Vercel AI Gateway)
- `tools/key-rotator/providers.json` (`vercel`, quota, notes)
- `control-plane/telemetry/provider-health.jsonl` (08.12)

## Паспорт провайдера (2026-09-28, история)

| Поле | Значение |
|------|----------|
| `display_name` | Vercel AI Gateway |
| `provider_id` | `vercel` |
| `endpoint` | `https://ai-gateway.vercel.sh/v1` |
| `compatibility` | OpenAI-compatible |
| `status` | ✅ `ACTIVE` |
| `checked_at` | 2026-09-28 |
| `source` | аккаунт пользователя, ключ только в auth.json id `vercel` (в `.env` отсутствует) |
| `account_kind` | `user` с заявленной ежемесячной квотой `[проверить]` — часть моделей со слов пользователя не работает |
| `initial_balance` | неизвестен `[проверить]` |
| `current_balance` | неизвестен `[проверить]` — usage smoke-ответа несёт `cost`/`market_cost`, истина для денег — панель биллинга |
| `models` | 391 в `/v1/models`; подключена 1: `google/gemini-2.5-flash-lite` |
| `proxy` | не нужен |
| `expiry` | неизвестен `[проверить]` |
| `risks` | заявленная monthly-квота не сверена; пользователь сообщает, что часть моделей не работает — расширять список моделей только после smoke каждой |
| `next_action` | smoke-план: дешёвые модели по одной (`tools,fast`), при отказе фиксировать код/тело ошибки в карточку |
| `config_targets` | TUI `vercel` + M Code `vercel` — подключены (auth по id из auth.json, `apiKey` в конфигах нет) |

## Probe evidence (2026-09-28)

- **`GET /v1/models` с auth-ключом** → HTTP 200, **391 модель**.
- **Smoke-чат** `google/gemini-2.5-flash-lite`, `max_tokens: 32` → HTTP 200,
  ответ `PROBE_OK`, `finish_reason: stop`, usage `total_tokens: 12`,
  `cost: 2.4e-06`, `is_byok: false`.
- Ключ резолвится из auth.json (`vercel`), в `.env` переменной нет — туда не добавлять.

## Статус

`✅ ACTIVE`. Каталог и chat проверены живыми запросами. Расширение моделей —
только через индивидуальный smoke.
