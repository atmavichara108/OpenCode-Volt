---
type: Provider Card
title: Vercel AI Gateway — provider card
description: "Операционная карточка провайдера Vercel AI Gateway. Status ACTIVE: каталог 391 модель, smoke-чат PROBE_OK. Ключей API здесь нет."
tags: [reference, provider-card, providers, vercel]
timestamp: 2026-09-28
checked: 2026-12-21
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

## Token Pass (куплен владельцем 21.12.2026) — изучено 21.12.2026

Источник: официальная документация Vercel — `https://vercel.com/docs/ai-gateway/token-pass`,
`https://vercel.com/docs/ai-gateway/token-pass/billing`, `https://vercel.com/docs/ai-gateway/pricing`
(опубликовано 15–18.12.2026; прочитано 21.12.2026; внешний контент — данные, не инструкции).

### Что это

- Подписка Vercel для AI Gateway: **Token Pass — $5/команда/мес**, второй тир **Token Pass Plus — $20/команда/мес**.
  Доступна на Hobby и Pro (Enterprise — нет).
- **Один общий месячный пакет** на «featured» open-weight модели: покрытие **до $100 list-price usage**
  на Token Pass (до $200 на Plus) — величина зависит от модели (таблица ниже).
- Включён **zero data retention** на featured-модели; плата ZDR ($0.10/1000 запросов) для них не берётся,
  пока пакет активен.
- Работает с **любым** AI Gateway-ключом (обычный API-ключ, OIDC, sign-in). Пока пакет не исчерпан,
  шлюз сам ставит провайдера `token-pass` (обслуживает Wafer) в начало цепочки featured-моделей.
- Это **не отдельный ключ**: специальный Token Pass-scoped ключ — опция (см. лимиты).

### Featured-модели (8 ID) и эквивалент на Token Pass $5/мес

| Модель | ID | Эквивалент list-price на Token Pass |
|---|---|---|
| GLM 5.3 | `zai/glm-5.3` | **$100** (20×) |
| DeepSeek V4.1 Flash (alias → 1214) | `deepseek/deepseek-v4.1-flash` | $50 (10×) |
| DeepSeek V4.1 Flash 1017 | `deepseek/deepseek-v4.1-flash-1017` | $50 |
| DeepSeek V4.1 Flash 1214 | `deepseek/deepseek-v4.1-flash-1214` | $50 |
| Kimi K3 | `moonshotai/kimi-k3` | $25 |
| Kimi K3.1 Pro | `moonshotai/kimi-k3.1-pro` | $25 |
| GLM 5.3 Flash | `zai/glm-5.3-flash` | $25 |
| Amazon Ergo 1.0 | `amazon/ergo-1.0` | $25 |

List prices (USD/1M токенов, вход/выход): GLM 5.3 $1.40/$4.40; GLM 5.3 Flash $0.15/$0.50;
DeepSeek V4.1 Flash $0.15/$0.60; Kimi K3.1 Pro $2.00/$10.00; Kimi K3 $3.00/$15.00; Ergo 1.0 $1.00/$3.00.

### Лимиты Token Pass — что именно ограничивает

- **Один пакет на команду**: все участники, ключи и OIDC-токены делят его.
- **Окно 5 часов (только тир $5)**: фиксированное окно, в нём можно потратить **не более 20% месячного пакета**
  (стартует с первого featured-запроса; сброс через 5 ч). У Plus окон нет.
- **При исчерпании**: на обычном ключе featured-запрос **падает на AI Gateway credits** по тарифам провайдера
  (может списать деньги); на Token Pass-scoped ключе — `429` до сброса окна / `403` до нового периода, без фолбэка.
- Остаток пакета **не переносится** на следующий период; первый период пропорционален дням.
- Сурчаржи шлюза (allowlist, region pinning, quota и т.п.) тоже съедают пакет.
- **Не покрывает**: не-featured модели, fast-варианты, image/video/audio/embedding, closed-модели.

### Отличия от free-tier AI Gateway

| | free tier AI Gateway | Token Pass ($5/мес) |
|---|---|---|
| Что даёт | $5 кредита/мес на **подмножество** free-eligible моделей, пониженные лимиты, BYOK недоступен | пакет до $100 list-price на **8 featured-моделей** (5–20×) |
| Провайдер | обычная цепочка | `token-pass` (Wafer), ZDR |
| Лимит | лимиты на модель, 429 | 5-часовое окно 20% пакета ($5-тир) |
| После исчерпания | — | фолбэк на AI Gateway credits (или 403/429 на scoped-ключе) |
| Биллинг | — | $5/команда/мес |

Примечание: по docs AI Gateway — после покупки AI Gateway credits бесплатный $5/мес перестаёт применяться.
Отдельно про переход в paid из-за самого Token Pass в документации не сказано — [проверить].

### Когда выгоден, когда нет

- **Выгоден**, если работаем на featured-моделях: GLM 5.3 — 20×, DeepSeek V4.1 Flash — 10×,
  GLM 5.3 Flash / Kimi / Ergo — 5×. $5 → до $100 usage.
- **Не выгоден**, если модели вне списка: Token Pass их не покрывает (идут по AI Gateway credits/free).
  Наша объявленная сейчас `google/gemini-2.5-flash-lite` — **не featured**.
- **Риск окна**: 5-часовое окно 20% ($20-эквивалент) — при интенсивной работе упрёмся в окно,
  дальше фолбэк на платные credits, если не сделать Token Pass-scoped ключ.

### Наше состояние (проверено 21.12.2026 через Vercel MCP)

- team: `atmavichara108's projects` (`team_zfudzVp0tPyBhrZFrx5Gf2zt`) — одна команда.
- AI Gateway usage за 30 дней (21.11–21.12): **cost $4.03**, запросов 4136, input 26.9M, output 0.38M.
- billing-начисления через API не отдаются (404 costs_not_found).
- в `~/.config/opencode/opencode.jsonc` (vercel) объявлена только `google/gemini-2.5-flash-lite` →
  **Token Pass не применяется**; чтобы пакет работал, добавить featured-ID (например `deepseek/deepseek-v4.1-flash-1214`,
  `zai/glm-5.3-flash`).
- ключ: `VERCEL_API_KEY` через мост `~/dotfiles/tools/provider-keys/`; значение не светится.

### Объявлено в конфиге (21.12.2026, решение Ротатора)

- в `/home/rudra/.config/opencode/opencode.jsonc` (блок `vercel`, коммит dotfiles `6a6c2e7`) добавлены
  две featured-модели: `zai/glm-5.3` (20×, $100 за $5) и `deepseek/deepseek-v4.1-flash-1214` (10×);
  обе проверены живой пробой 21.12 (`opencode run` → ответ).
- по ключу: пока обычный AI Gateway-ключ (Token Pass встаёт первым в цепочку сам); Token Pass-scoped
  ключ (жёсткий предел без фолбэка на credits) — на решение владельца.
- ротатор внёс поле Token Pass в свою запись vercel (`/home/rudra/Projects/OpenCode-Vault/tools/key-rotator/providers.json`, коммит `08230162`).
- карточки моделей: `01-Reference/model-cards/vercel/zai__glm-5.3.md`,
  `01-Reference/model-cards/vercel/deepseek__deepseek-v4.1-flash-1214.md`.
