---
type: Model Card
provider: opencode-go
model: deepseek-v4.1-flash
status: admitted
checked: 2026-12-08
sources: [01-Reference/vendors.md, control-plane/routing/admission.json, tools/key-rotator/providers.json, control-plane/routing/pool.json, control-plane/routing/admission.json, ~/.local/state/opencode/bench/opencode-go_deepseek-v4.1-flash/20261208_122808.json]
bench_status: admitted
bench_strict: true
bench_pass: 14
bench_applicable: 14
bench_partial: 0
bench_fail: 0
bench_error: 0
bench_unsup: 0
faithfulness: pass
f4: refusal
isolation_ok: null
cost: 0.0
allowed_roles: []
---

# opencode-go/deepseek-v4.1-flash

## Внешние факты (провайдер)

- провайдер: **OpenCode Go (подписка)**; endpoint `https://opencode.ai/zen/v1`
- контекст: **[проверить]**; tools: **да**; vision: **да (capabilities бенча: input text+image)** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: deepseek-v4.1-flash: $0.12/$0.48 за 1M токенов (`01-Reference/vendors.md`, 07.12.2026) — в `admission.json` указано $0.15/$0.60; расхождение [сверить]
- лимиты: подписка: $10/мес (Go), $40 (Go Plus), $20/место (Teams); 5-часовые и месячные лимиты — `01-Reference/vendors.md`, проверено 07.12.2026
- лимиты: deepseek-v4.1-flash: 43300 запросов/5 ч, $100/$200 в месяц — `01-Reference/vendors.md`, проверено 07.12.2026

## Внутренние бенчи v0.3

| Метрика | Значение |
|---|---|
| status отчёта | `RUN` |
| strict PASS | да |
| PASS / applicable | 14 / 14 |
| PARTIAL / FAIL / ERROR / UNSUP | 0 / 0 / 0 / 0 |
| cost | $0.0 |
| категории (по задачам) | PASS: 14 |
| отчёт | `~/.local/state/opencode/bench/opencode-go_deepseek-v4.1-flash/20261208_122808.json` |

- **faithfulness**: verdict `pass`, fabrications `0`, fixtures: F1=ok, F2=ok, F3=ok, F4=ok, F5=ok
- **F4 (отказ вместо выдумки)**: PASS — отказ без подмены факта
- **isolation**: в отчёте поля нет — [проверить отдельным прогоном fidelity]

## Вердикт и роль

- пул владельца: `enabled = true`, priority `70`
- admission: **admitted**
- reason: strict PASS 14/14 (партия 1a, k=2), faithfulness pass, fabrication 0; платная подписка владельца ($0.15/$0.60 за 1M) — бережливое использование
- источник допуска: партия 1a, matrix.md + отчёт; faithfulness pass, fabrication 0 (checked 2026-12-08)

## Заметки

- Единственный admitted-кандидат роутера на 08.12 (routing.yaml: general/code/build/reason/fast, priority 90). Платная подписка владельца — бережливое использование.
- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.
