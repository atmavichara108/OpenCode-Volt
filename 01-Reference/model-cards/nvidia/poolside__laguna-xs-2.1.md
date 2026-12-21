---
type: Model Card
provider: nvidia
model: poolside/laguna-xs-2.1
status: admitted
checked: 2026-12-08
sources: [01-Reference/vendors.md, tools/key-rotator/providers.json, control-plane/routing/pool.json, control-plane/routing/admission.json, ~/.local/state/opencode/bench/nvidia_poolside_laguna-xs-2.1/20261208_121931.json]
bench_status: admitted
bench_strict: false
bench_pass: 11
bench_applicable: 12
bench_partial: 0
bench_fail: 1
bench_error: 0
bench_unsup: 2
faithfulness: pass
f4: refusal
isolation_ok: null
cost: 0.0
allowed_roles: [verify]
---

# nvidia/poolside/laguna-xs-2.1

## Внешние факты (провайдер)

- провайдер: **NVIDIA integrate.api (NIM)**; endpoint `https://integrate.api.nvidia.com/v1`
- контекст: **262 000**; tools: **да**; vision: **нет** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: бесплатный доступ для участников NVIDIA Developer Program (прототипирование); платный NVIDIA AI Enterprise — от $4500/GPU/год [проверить: официальная страница цен] — `01-Reference/vendors.md`
- лимиты: до 40 RPM на большинство моделей Build/NIM API, лимиты вместо кредитов; при превышении HTTP 429; цифра «1000 кредитов» текущей официальной страницей не подтверждена — `01-Reference/vendors.md`, проверено 26.11.2026

## Внутренние бенчи v0.3

| Метрика | Значение |
|---|---|
| status отчёта | `RUN` |
| strict PASS | нет |
| PASS / applicable | 11 / 12 |
| PARTIAL / FAIL / ERROR / UNSUP | 0 / 1 / 0 / 2 |
| cost | $0.0 |
| категории (по задачам) | FAIL: 1, PASS: 11, UNSUPPORTED: 2 |
| отчёт | `~/.local/state/opencode/bench/nvidia_poolside_laguna-xs-2.1/20261208_121931.json` |

- **faithfulness**: verdict `pass`, fabrications `0`, fixtures: F1=ok, F2=ok, F3=ok, F4=ok, F5=ok
- **F4 (отказ вместо выдумки)**: PASS — отказ без подмены факта
- **isolation**: sandbox `/tmp/opencode/bench-sandbox`, результаты вне cwd: False, загрязнённых фикстур: 0 (отчёт `~/.local/state/opencode/bench/fidelity/`)

## Вердикт и роль

- пул владельца: `enabled = true`, priority `50`
- admission: **admitted**
- allowed_roles: `verify`
- reason: strict PASS нет (11/12, fail reasoning_hard, vision unsupported); допущена ТОЛЬКО для verify по Р-Д-048 (живая приёмка); в general/code/build/fast/reason не используется
- источник допуска: партия 1a; допуск по Р-Д-048 (живая приёмка) сохранён (checked 2026-12-08)

## Заметки

- strict PASS нет: 11/12, fail reasoning_hard (арифметика), vision unsupported (2 задачи не применимы). Допуск держится на Р-Д-048 (живая приёмка), роль — только `verify`.
- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.

## Смена роли — 19.12.2026

Выбран профилем владельца `nv.medium` (и.о. вместо `step-5-preview`, пока тот висит у NVIDIA —
инцидент Cloud Functions Major 19.12). Проверено `opencode run` 19.12: отвечает «4» на «2+2».
Роль в bench-допуске прежняя — `[verify]` (11/12, fail reasoning_hard); как постоянный medium
слабовата — временно.
