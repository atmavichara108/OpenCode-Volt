---
type: Provider Card
provider: opencode
checked: 2026-12-08
title: OpenCode Zen (free-модели) — provider card
tags: [reference, provider-card, providers, opencode,zen]
---

# OpenCode Zen (free-модели) — provider card

> Карточка провайдера по шаблону 2026-12-08. История прежних проверок сохраняется
> в разделе «История проверок». Ключей и секретов здесь нет.

## Доступ и лимиты

| Поле | Значение |
|---|---|
| `display_name` | OpenCode Zen (free-модели) |
| `provider_id` | `opencode` |
| `endpoint` | управляется самим OpenCode (managed), публичного endpoint нет — [проверить] |
| транспорт / роли | `openai`, `managed`; роли `coding` |
| авторизация | внутри приложения OpenCode (auth-store), ключей в волте нет |
| тариф free | модели с суффиксом `-free` — «лимиты небольшие, но стабильные» (слово владельца 21.11.2026, `tools/key-rotator/providers.json`) |
| точные лимиты | RPM/RPD free-tier не опубликованы — [проверить: /console/models] |
| здоровье (08.12) | `SKIPPED skip_managed` — probe не ходит; каталог провайдера недоступен — `control-plane/telemetry/provider-health.jsonl` (2026-12-08T11:00:17Z) |
| факт из бенча | все отчёты моделей `opencode/*-free` со статусом `UNVERIFIED` — «каталог OpenCode; список провайдера недоступен» |

## Каталог моделей (живой, дата)

- каталог провайдера **не читается** штатной пробой (managed) — [проверить: picker моделей OpenCode]
- в пуле владельца — **23 free-модели** (`control-plane/routing/pool.json`): `deepseek-v4.1-flash-free` (priority 85), `deepseek-v4-flash-free`, `fledge-alpha-free`, `flint-40b-free`, `glm-5-free`, `glm-5.3-flash-free`, `hy3-preview-free`, `hy4-flash-free`, `laguna-s-2.1-free`, `ling-3.0-flash-free`, `ling-3.1-flash-free`, `ll-alpha-free`, `longcat-2.5-preview-free`, `mimo-v2-flash-free`, `mimo-v2-pro-free`, `mimo-v2.6-flash-free`, `minimax-m3-free`, `minimax-m3.1-flash-free`, `muse-spark-1.3-contributor-free`, `pulse-alpha-free`, `qwen4-max-free`, `seaglass-alpha-free`, `step-5-preview-free`
- карточки моделей: `01-Reference/model-cards/opencode/`

## Цены

- free-модели (`-free`): $0 по прайсу Zen — [проверить: /console/models]
- платный Zen / Go — см. карточку `opencode-go`

## Статус/допуск моделей

| Модель | admission | Основа |
|---|---|---|
| `deepseek-v4.1-flash-free` | **pending** | партия 1a: 14 ERROR транспорта — суточный лимит провайдера; вердикт после сброса лимита |
| остальные 22 free-модели пула | записи нет (`not-benched`) | бенча v0.3 нет; отчёты `UNVERIFIED` |

Итог: **ни одна модель `opencode` не допущена к роутингу на 08.12**.

## История проверок

- **2026-12-08** — прогон v0.3 `deepseek-v4.1-flash-free`: 0/14, 14 ERROR транспорта (суточный лимит), faithfulness `incomplete`, fabrication 0; остальные модели — `UNVERIFIED` (каталог недоступен).
- **2026-11-21** — слово владельца о стабильности free-tier Zen (`tools/key-rotator/providers.json`).

## Источники

- `tools/key-rotator/providers.json` (`opencode`, quota)
- `control-plane/telemetry/provider-health.jsonl` (08.12, `skip_managed`)
- `control-plane/routing/pool.json`, `control-plane/routing/admission.json`
- `~/.local/state/opencode/bench/opencode_*/` (отчёты v0.3)
