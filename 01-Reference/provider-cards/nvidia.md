---
type: Provider Card
provider: nvidia
checked: 2026-12-08
title: NVIDIA — provider card (integrate.api / NIM)
tags: [reference, provider-card, providers, nvidia]
---

# NVIDIA — provider card (integrate.api / NIM)

> Карточка провайдера по шаблону 2026-12-08. История прежних проверок сохраняется
> в разделе «История проверок». Ключей и секретов здесь нет.

## Доступ и лимиты

| Поле | Значение |
|---|---|
| `display_name` | NVIDIA integrate.api (NIM) |
| `endpoint` | `https://integrate.api.nvidia.com/v1` (OpenAI-совместимый) |
| транспорт | `openai`; ключ — персональный NGC-ключ с сервисом Public API Endpoints (значение только в хранилище) |
| аккаунт | NVIDIA Developer Program (member since 09/26), организация re-search.wiki — `01-Reference/vendors.md` |
| тариф | бесплатный доступ участника Developer Program для прототипирования |
| лимиты | до **40 RPM** на большинство моделей Build/NIM API; лимиты вместо кредитов; при превышении HTTP 429 — `01-Reference/vendors.md`, проверено 26.11.2026 |
| спорная цифра | «1000 кредитов / 40 RPM» — кредитная модель заменена лимитами, цифра официальной страницей не подтверждена — [проверить: build.nvidia.com и справочный центр NIM] |
| рост лимита | Credit & Rate-Limit Increase Request на developer-форумах (не автоматическое расширение) — `01-Reference/vendors.md` |
| здоровье (08.12) | `ACTIVE`, 32 модели в `/v1/models`, latency 733 мс, `balance_unknown` — `control-plane/telemetry/provider-health.jsonl` (2026-12-08T11:00:17Z) |

## Каталог моделей (живой, дата)

- живой `/v1/models`: **32 модели** (probe health, 2026-12-08)
- в пуле владельца — **9 моделей** (`control-plane/routing/pool.json`): `meta/muse-glimmer-30b`, `poolside/laguna-xs-2.1`, `deepseek-ai/deepseek-v4.1-flash`, `minimaxai/minimax-m3.1-flash`, `moonshotai/kimi-k3`, `moonshotai/kimi-k3.1-pro`, `stepfun-ai/step-5-preview`, `z-ai/glm-5.3`, `z-ai/glm-5.3-flash`
- задокументированные карточки моделей: `01-Reference/model-cards/nvidia/`
- подтверждённые живые модели по `01-Reference/vendors.md` (07.12.2026): nemotron-3.5-super-vl-120b-a12b (1M ctx, tools+vision), nemotron-3-ultra-550b-a55b (1M, tools), muse-glimmer-30b (131k, tools+vision), laguna-xs-2.1 (262k, tools)
- **muse-glimmer-30b** на 08.12 в живом каталоге отсутствует (404; 32 модели) — выведена из пула автоматически

## Цены

- бесплатный Developer Program — прототипирование (лимиты, не токены) — `01-Reference/vendors.md`, проверено 26.11.2026
- NVIDIA AI Enterprise (для продакшена) — **от $4500 за GPU в год**, 90-дневный trial — [проверить: официальная страница цен] — `01-Reference/vendors.md`

## Статус/допуск моделей

| Модель | admission | Роль | Основа |
|---|---|---|---|
| `nvidia/nemotron-3.5-super-vl-120b-a12b` | admitted | general (1.0/1.0/1.0/1.0) | бенч 2026-12-03, вне пула владельца 08.12 |
| `nvidia/nemotron-3-ultra-550b-a55b` | admitted | general (reasoning 0.75) | бенч 2026-12-03, вне пула владельца 08.12 |
| `poolside/laguna-xs-2.1` | admitted | только `verify` (Р-Д-048) | бенч v0.3: 11/12, fail reasoning_hard, vision unsupported |
| `meta/muse-glimmer-30b` | absent | — | нет в `/v1/models` 08.12 |
| остальные 6 моделей пула | записи нет (`not-benched`) | — | бенча v0.3 нет |

Источник статусов: `control-plane/routing/admission.json`.

## История проверок

- **2026-12-08** — health `ACTIVE`, 32 модели; muse-glimmer отсутствует; laguna-xs-2.1 бенч v0.3 11/12, faithfulness pass (F1–F5, F4 refusal, fabrication 0).
- **2026-11-15** — матрица бенчей **v0.2** (`01-Reference/model-benchmarks/matrix.md`): laguna-xs-2.1 — tools/build/reasoning PASS; muse-glimmer — tools 1.0, build 0.8, reasoning TRUNCATED; step-5-preview — только tools; minimax-m3.1-flash — tools PASS, build/reasoning ERROR; gemma-3-4b-it и llama-guard-4-12b — FAIL/ERROR. v0.2 не пригодна для допуска.
- **2026-11-10…11** — неровное здоровье: 451/504 в пробах (`tools/key-rotator/providers.json`, notes).
- **2026-11-01** — запись вендора в реестре (контакт, продукты, квоты) — `01-Reference/vendors.md`.

## Источники

- `01-Reference/vendors.md` (запись NVIDIA, дополнение 07.12.2026)
- `tools/key-rotator/providers.json` (endpoint, quota, notes)
- `control-plane/telemetry/provider-health.jsonl` (последняя строка nvidia, 2026-12-08T11:00:17Z)
- `control-plane/routing/pool.json`, `control-plane/routing/admission.json`
- `01-Reference/model-benchmarks/matrix.md`
- `~/.local/state/opencode/bench/nvidia_*/` (отчёты v0.3)
