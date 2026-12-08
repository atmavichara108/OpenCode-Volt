---
type: Provider Card
title: AnyModel — provider card
description: "Операционная карточка провайдера AnyModel. OpenAI-compatible шлюз с реферальным оффером 5M токенов за привязку Telegram. Status EMPTY: баланс скрыт (только estimated), фактическое использование не подтверждено."
tags: [reference, provider-card, providers, anymodel]
timestamp: 2026-10-07
checked: 2026-12-08
---

# AnyModel — provider card

> Каноническая операционная запись по провайдеру. Schema и lifecycle:
> [[02-Methods/promo-provider-protocol]]. Ключей API здесь нет.

## Сводка 2026-12-08 (по шаблону карточки)

> **Статус: вырезан из ротации.** Слово владельца 2026-11-18 (basis: quoted):
> «anymodel нужно выкинуть». Free-период истёк 2026-11-18, каналы сняты
> (`reaped_at: 2026-11-18` в `tools/key-rotator/providers.json`).

### Доступ и лимиты

- endpoint `https://anymodel.org/v1`; аккаунт — реферальный оффер 5M токенов за привязку Telegram.
- `skip = true`, причина: free period expired 2026-11-18 — `tools/key-rotator/providers.json` (`skip_reason`).
- факт исчерпания: 402 «Your balance has run out» (2026-11-15); free-роутер `am/*` зависает на нулевом балансе (30 с, 0 байт); usage API врёт (+2000) — не для учёта.
- здоровье (08.12): `SKIPPED skip_True` — probe не ходит, каталог не читается — `control-plane/telemetry/provider-health.jsonl`.

### Каталог моделей (живой, 08.12)

- живой каталог **не читается** (провайдер пропущен пробой).
- в пуле владельца — **нет моделей AnyModel** (`control-plane/routing/pool.json`); карточек моделей нет.
- исторический набор (2026-10-07): 90 моделей в `/v1/models`, конфигурировано 9 (`am/free`, `am/nemotron-3-ultra-550b-a55b`, `cc/claude-opus-5`, `cc/claude-sonnet-5`, `cx/gpt-6-astra`, `cx/gpt-5.6-sol`, `cx/gpt-6-luna`, `cx/gpt-6-sol`, `kmc/k3`).

### Цены

- база 5¢/1M токенов × коэффициент вендора (раздел «Prices» ниже, 2026-10-07) — исторический прайс, актуальность не проверялась — [проверить: не нужен, провайдер вырезан].

### Статус/допуск моделей

- admission: **нет записей** в `control-plane/routing/admission.json` — ни одна модель не допущена.
- в пуле владельца нет; роутинг не использует.

### История проверок

- 2026-12-08 — health `SKIPPED` (провайдер вне ротации).
- 2026-11-18 — free-период истёк, каналы сняты по слову владельца.
- 2026-11-15 — 402 «баланс исчерпан».
- 2026-09-24…25 — бенч v0.2 (ниже): `cc/claude-opus-5`, `cx/gpt-*` — tools/build/reasoning PASS; `am/free` — reasoning 0.5 FAIL; `kmc/k3` — tools 0.6 FAIL.

### Источники

- `tools/key-rotator/providers.json` (`anymodel`, `trial`, `skip_reason`)
- `control-plane/telemetry/provider-health.jsonl` (08.12)
- `01-Reference/model-benchmarks/matrix.md` (строки anymodel, v0.2)

## Probe evidence (2026-10-07)

- **Status:** EMPTY — баланс скрыт (только estimated), фактическое использование не подтверждено.
- **Models:** 90 в `/v1/models`; конфигурировано 9: `am/free`, `am/nemotron-3-ultra-550b-a55b`, `cc/claude-opus-5`, `cc/claude-sonnet-5`, `cx/gpt-6-astra`, `cx/gpt-5.6-sol`, `cx/gpt-6-luna`, `cx/gpt-6-sol`, `kmc/k3`. Вендорные префиксы: `cx/` (xAI/Cerebras), `cc/` (Claude), `kmc/` (Kimi), `am/` (Anymodel free)
- **Proxy:** не нужен
- **Risks:** reasoning-раздувание smoke-запросов; free-роутер `am/free` сжигает ~2K токенов на минимальный запрос (учитывать в лимитах); баланс скрыт (только estimated)

| Поле | Значение |
|------|----------|
| `display_name` | AnyModel |
| `provider_id` | `anymodel` |
| `endpoint` | `https://anymodel.org/v1` |
| `compatibility` | OpenAI-compatible |
| `status` | ⚪ `EMPTY` (баланс скрыт, estimated) |
| `checked_at` | 2026-10-07 |
| `source` | реферальный оффер 5M токенов за привязку Telegram (post 831) |
| `account_kind` | `promotional` |
| `initial_balance` | 5,000,000 tokens (kind: `promotional`, observed_at 2026-09-23, dashboard + подтверждено пользователем) |
| `current_balance` | НЕИЗВЕСТЕН — balance ladder 404 (`/v1/dashboard/billing/subscription|usage` не существуют, нужен fallback measured-учёт) `[проверить]` |
| `models` | 90 в `/v1/models`; конфигурировано 9: `am/free`, `am/nemotron-3-ultra-550b-a55b`, `cc/claude-opus-5`, `cc/claude-sonnet-5`, `cx/gpt-6-astra`, `cx/gpt-5.6-sol`, `cx/gpt-6-luna`, `cx/gpt-6-sol`, `kmc/k3`. Вендорные префиксы: `cx/` (xAI/Cerebras), `cc/` (Claude), `kmc/` (Kimi), `am/` (Anymodel free) |
| `proxy` | не нужен |
| `expiry` | неизвестен `[проверить]` |
| `risks` | reasoning-раздувание smoke-запросов; free-роутер `am/free` сжигает ~2K токенов на минимальный запрос (учитывать в лимитах); баланс скрыт (только estimated) |

## Probe evidence (2026-09-23)

- `am/free` — 200 (2115 tok)
- `am/nemotron-3-ultra` — 200 (2163 tok)
- `cc/claude-opus-5` — 200 (9011 tok — reasoning раздувает smoke-запросы, учитывать при оценке расходов)
- balance ladder → 404, нужен fallback measured-учёт

## Capability probe evidence (2026-09-25)

- Полная матрица `task_set_hash=acd13ac0c8d9`: `cx/gpt-6-luna` — tools/build/reasoning/fast 1.0, полный прогон $0.003359 (44,792 tok).
- `cx/gpt-6-sol` — tools/build/reasoning/fast 1.0; tools+fast $0.004191, build+reasoning $0.004752.
- `cc/claude-sonnet-5` — tools/build/fast 1.0, reasoning 0.75; tools+fast $0.007997, build+reasoning $0.007983.
- Все три артефакта advisory, без ключей, 4 gates; `cx/gpt-6-luna` выбран для build/plan, `cx/gpt-5.6-sol` сохранён для general.

## Prices (база 5¢/1M × коэффициент)

| Модель | Коэффициент |
|--------|-------------|
| `cx/gpt-6-astra` | ×8 |
| `cx/gpt-6-luna` | ×1.5 |
| `cx/gpt-6-sol` | ×4 |
| `cc/claude-sonnet-5` | ×3 |
| `cc/claude-opus-5` | ×6 |
| `cx/gpt-5.6-sol` | ×4 |
| `kmc/k3` | ×3 |
| `am/nemotron-3-ultra`, `am/free` | ×0 |

## Статус

`✅ ACTIVE`. Probe пройден (3/3 smoke), 9 моделей в конфиги, auth TUI + M Code. Баланс скрыт — только estimated.

## Ссылки

- [[02-Methods/promo-provider-protocol]] — метод приёмки.
- [[01-Reference/providers]] — обзор провайдеров.
- [[01-Reference/abuse-providers-inbox]] — таблица всех промо-провайдеров.
- [[01-Reference/provider-cards/amd-radeon]] — карточка-аналог.
