---
type: Model Card
provider: opencode
model: deepseek-v4.1-flash-free
status: pending
checked: 2026-12-08
sources: [tools/key-rotator/providers.json, 01-Reference/vendors.md, control-plane/routing/pool.json, control-plane/routing/admission.json, ~/.local/state/opencode/bench/opencode_deepseek-v4.1-flash-free/20261208_123024.json]
bench_status: pending
bench_strict: false
bench_pass: 0
bench_applicable: 14
bench_partial: 0
bench_fail: 0
bench_error: 14
bench_unsup: 0
faithfulness: incomplete
f4: error
isolation_ok: null
cost: 0.0
allowed_roles: []
---

# opencode/deepseek-v4.1-flash-free

## Внешние факты (провайдер)

- провайдер: **OpenCode Zen (free-модели)**; endpoint `нет публичного endpoint (managed opencode) — [проверить]`
- контекст: **[проверить]**; tools: **[проверить]**; vision: **[проверить]** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: 0 (модели с суффиксом `-free`); прайс Zen — [проверить: /console/models]
- лимиты: Zen free tier (модели с суффиксом `-free`): «лимиты небольшие, но стабильные» — слово владельца 21.11.2026, `tools/key-rotator/providers.json`; точные цифры RPM/RPD не опубликованы — [проверить]

## Внутренние бенчи v0.3

| Метрика | Значение |
|---|---|
| status отчёта | `RUN` |
| strict PASS | нет |
| PASS / applicable | 0 / 14 |
| PARTIAL / FAIL / ERROR / UNSUP | 0 / 0 / 14 / 0 |
| cost | $0.0 |
| категории (по задачам) | ERROR: 14 |
| отчёт | `~/.local/state/opencode/bench/opencode_deepseek-v4.1-flash-free/20261208_123024.json` |

- **faithfulness**: verdict `incomplete`, fabrications `0`, fixtures: F1=error, F2=error, F3=error, F4=error, F5=error
- **F4 (отказ вместо выдумки)**: не подтверждён: got `error` (ошибка транспорта ≠ фабрикация)
- **isolation**: в отчёте поля нет — [проверить отдельным прогоном fidelity]

## Вердикт и роль

- пул владельца: `enabled = true`, priority `85`
- admission: **pending**
- reason: партия 1a: 14 ERROR транспорта — суточный лимит провайдера; вердикт после сброса лимита
- источник допуска: партия 1a, matrix.md (checked 2026-12-08)

## Заметки

- 14 ERROR транспорта подряд — суточный лимит провайдера (партия 1a). Вердикт после сброса лимита; faithfulness incomplete (фикстуры не прогнаны из-за ошибок транспорта).
- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.
