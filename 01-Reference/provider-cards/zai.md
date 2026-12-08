---
type: Provider Card
provider: zai
checked: 2026-12-08
title: Z.AI GLM — provider card
tags: [reference, provider-card, providers, zai,glm]
---

# Z.AI GLM — provider card

> Карточка провайдера по шаблону 2026-12-08. История прежних проверок сохраняется
> в разделе «История проверок». Ключей и секретов здесь нет.

## Доступ и лимиты

| Поле | Значение |
|---|---|
| `display_name` | Z.AI GLM |
| `provider_id` | `zai` |
| `endpoint` | `https://api.z.ai/api/paas/v4` (OpenAI-совместимый) |
| транспорт / роли | `openai`; роли `general`, `coding` |
| аккаунт | аккаунт+ключ без платёжной карты (бесплатные модели с нулевой ценой) — `01-Reference/vendors.md`, 07.12.2026 |
| квота на бесплатные модели | **не опубликована** — [проверить: официальная страница квот] |
| здоровье (08.12) | `ACTIVE`, 13 моделей в каталоге, latency 518 мс, `balance_unknown` — `control-plane/telemetry/provider-health.jsonl` (2026-12-08T11:00:18Z) |

## Каталог моделей (живой, дата)

- живой каталог: **13 моделей** (probe health, 2026-12-08)
- в пуле владельца — **1 модель**: `glm-5.3-flash`
- карточка модели: `01-Reference/model-cards/zai/glm-5.3-flash.md`
- бесплатные модели с нулевой ценой: GLM-4.7-Flash, GLM-4.5-Flash, GLM-4.6V-Flash — `01-Reference/vendors.md`

## Цены

- GLM-5.3-Flash — **$0.15/$0.5 за 1M** токенов; GLM-5.4 — $1.4/$4.4 — `01-Reference/vendors.md`, проверено 07.12.2026
- бесплатные Flash-модели — $0 (цена, не гарантированная квота)

## Статус/допуск моделей

| Модель | admission | Основа |
|---|---|---|
| `glm-5.3-flash` | записи нет (`not-benched`) | бенча v0.3 нет; в матрице v0.2 модели нет |

## История проверок

- **2026-12-08** — health `ACTIVE`, 13 моделей; бенча нет, карточка создана по каталогу и реестру вендоров.
- **2026-12-07** — запись вендора Z.ai в реестре (продукты, цены, отсутствие опубликованной квоты) — `01-Reference/vendors.md`.

## Источники

- `01-Reference/vendors.md` (запись Z.ai)
- `tools/key-rotator/providers.json` (`zai`)
- `control-plane/telemetry/provider-health.jsonl` (2026-12-08T11:00:18Z)
- `control-plane/routing/pool.json`, `admission.json`
