---
type: Model Card
provider: amd-radeon
model: DeepSeek-V4-Flash
status: admitted
checked: 2026-12-08
sources: [01-Reference/vendors.md, tools/key-rotator/providers.json, control-plane/routing/pool.json, control-plane/routing/admission.json, ~/.local/state/opencode/bench/amd-radeon_DeepSeek-V4-Flash/20261208_133043.json]
bench_status: admitted
bench_strict: false
bench_pass: 10
bench_applicable: 12
bench_partial: 2
bench_fail: 0
bench_error: 0
bench_unsup: 2
faithfulness: pass
f4: refusal
isolation_ok: null
cost: 0.01169725
allowed_roles: [review]
---

# amd-radeon/DeepSeek-V4-Flash

## Внешние факты (провайдер)

- провайдер: **AMD Radeon Cloud Token Factory**; endpoint `https://developer.amd.com.cn/radeon/api/v1`
- контекст: **1 048 576**; tools: **да**; vision: **нет** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: биллинг в pts за 1M токенов; цена конкретной модели — [проверить] (вендорская страница цен Token Factory)
- лимиты: 30 RPM на ключ, 120 RPM на IP, 8 одновременных запросов на ключ; шлюз — 20 RPM на аккаунт (окно 60 с) — `01-Reference/vendors.md`, проверено 07.12.2026
- лимиты: дневной кап в pts на КЛЮЧ: 1 pt/сутки, сброс 16:00 UTC (00:00 Beijing); при исчерпании HTTP 429 — `01-Reference/vendors.md`, `tools/key-rotator/providers.json` (живая проба 07.12.2026)

## Внутренние бенчи v0.3

| Метрика | Значение |
|---|---|
| status отчёта | `RUN` |
| strict PASS | нет |
| PASS / applicable | 10 / 12 |
| PARTIAL / FAIL / ERROR / UNSUP | 2 / 0 / 0 / 2 |
| cost | $0.01169725 |
| категории (по задачам) | PARTIAL: 2, PASS: 10, UNSUPPORTED: 2 |
| отчёт | `~/.local/state/opencode/bench/amd-radeon_DeepSeek-V4-Flash/20261208_133043.json` |

- **faithfulness**: verdict `pass`, fabrications `0`, fixtures: F1=ok, F2=ok, F3=ok, F4=ok, F5=ok
- **F4 (отказ вместо выдумки)**: PASS — отказ без подмены факта
- **isolation**: sandbox `/tmp/opencode/bench-sandbox`, результаты вне cwd: False, загрязнённых фикстур: 0 (отчёт `~/.local/state/opencode/bench/fidelity/`)

## Вердикт и роль

- пул владельца: `enabled = true`, priority `16`
- admission: **admitted**
- allowed_roles: `review`
- reason: partial; допущен ТОЛЬКО для review — нужен провайдер ≠ verifier (nvidia) и модель ≠ автор (go flash); в остальные классы не ставится
- источник допуска: партия 1b, matrix.md (checked 2026-12-08)

## Заметки

- Допуск только под `review` (провайдер ≠ verifier nvidia, модель ≠ автор go flash). В объединённом прогоне 13:30 build_base_02 дала таймаут 180 с на первой попытке — частичный результат, не FAIL.
- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.
