---
type: Provider Card
provider: opencode-go
checked: 2026-12-08
title: OpenCode Go (подписка) — provider card
tags: [reference, provider-card, providers, opencode-go,zen]
---

# OpenCode Go (подписка) — provider card

> Карточка провайдера по шаблону 2026-12-08. История прежних проверок сохраняется
> в разделе «История проверок». Ключей и секретов здесь нет.

## Доступ и лимиты

| Поле | Значение |
|---|---|
| `display_name` | OpenCode Go (подписка) |
| `provider_id` | `opencode-go` |
| `endpoint` | `https://opencode.ai/zen/v1` (OpenAI-совместимый) |
| транспорт / роли | `openai`; роли `coding`, `general` |
| тариф | **$10/мес** (Go), **$40** (Go Plus), **$20/место** (Teams); 5-часовые и месячные лимиты — `01-Reference/vendors.md`, проверено 07.12.2026 |
| лимиты моделей | deepseek-v4.1-flash — 43300 запросов/5 ч, $100/$200 в месяц; deepseek-v4-pro — 1040 запросов/5 ч, $15/$60 — `01-Reference/vendors.md`, 07.12.2026 |
| здоровье (08.12) | `ACTIVE`, 83 модели в каталоге, latency 537 мс, `balance_unknown` — `control-plane/telemetry/provider-health.jsonl` (2026-12-08T11:00:16Z) |
| ключи | два кандидата в хранилище: первый истёк (`api_key_expired`), второй живой; резолв по 401/403 — `tools/key-rotator/providers.json` |

## Каталог моделей (живой, дата)

- живой каталог: **83 модели** (probe health, 2026-12-08)
- в пуле владельца — **3 модели**: `deepseek-v4.1-flash` (priority 70), `deepseek-v4.1-flash-free`, `gpt-6-luna`
- карточки моделей: `01-Reference/model-cards/opencode-go/`
- вне пула, но в admission: `deepseek-v4-pro` — pending (платная $0.66/$1.98 за 1M, бережное использование; слово владельца 07.12)

## Цены

- `deepseek-v4.1-flash`: **$0.12/$0.48 за 1M** — `01-Reference/vendors.md` (07.12.2026); в `admission.json` указано **$0.15/$0.60** — расхождение [сверить: /console/models]
- `deepseek-v4-pro`: $1.74/$3.48 list, $15/$60 в месяц — `01-Reference/vendors.md`
- free-модели Go/Zen (`-free`): $0; точный дневной лимит не опубликован — [проверить]

## Статус/допуск моделей

| Модель | admission | Роль | Основа |
|---|---|---|---|
| `deepseek-v4.1-flash` | **admitted** | general / code / build / reason / fast (routing.yaml, priority 90) | strict PASS 14/14 (k=2), faithfulness pass, fabrication 0 |
| `deepseek-v4.1-flash-free` | записи нет | — | отчёт `UNVERIFIED` (каталог недоступен) |
| `gpt-6-luna` | записи нет | — | бенча v0.3 нет |
| `deepseek-v4-pro` (вне пула) | pending | — | платная, ждёт выбора владельца и пробы |

Единственный допущенный кандидат роутера на 08.12 — `deepseek-v4.1-flash` (`control-plane/routing/routing.yaml`).

## История проверок

- **2026-12-08** — `deepseek-v4.1-flash`: strict PASS 14/14, cost $0, faithfulness pass (F1–F5, F4 refusal, fabrication 0). Ранее `deepseek-v4.1-flash-free` — 14 ERROR транспорта (суточный лимит).
- **2026-12-07** — запись вендора OpenCode Go / Zen в реестре (тарифы, лимиты, модели) — `01-Reference/vendors.md`.

## Источники

- `01-Reference/vendors.md` (запись OpenCode Go / Zen, 07.12.2026)
- `tools/key-rotator/providers.json` (`opencode-go`, quota, notes)
- `control-plane/telemetry/provider-health.jsonl` (2026-12-08T11:00:16Z)
- `control-plane/routing/pool.json`, `admission.json`, `routing.yaml`
- `~/.local/state/opencode/bench/opencode-go_*/` (отчёты v0.3)
