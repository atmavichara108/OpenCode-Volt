---
type: Model Card
provider: opencode-go
model: gpt-6-luna
status: not-benched
checked: 2026-12-08
sources: [01-Reference/vendors.md, control-plane/routing/admission.json, tools/key-rotator/providers.json, control-plane/routing/pool.json, control-plane/routing/admission.json]
bench_status: not-benched
bench_strict: null
bench_pass: null
bench_applicable: null
bench_partial: null
bench_fail: null
bench_error: null
bench_unsup: null
faithfulness: null
f4: null
isolation_ok: null
cost: null
allowed_roles: []
---

# opencode-go/gpt-6-luna

## Внешние факты (провайдер)

- провайдер: **OpenCode Go (подписка)**; endpoint `https://opencode.ai/zen/v1`
- контекст: **[проверить]**; tools: **[проверить]**; vision: **[проверить]** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: deepseek-v4.1-flash: $0.12/$0.48 за 1M токенов (`01-Reference/vendors.md`, 07.12.2026) — в `admission.json` указано $0.15/$0.60; расхождение [сверить]
- лимиты: подписка: $10/мес (Go), $40 (Go Plus), $20/место (Teams); 5-часовые и месячные лимиты — `01-Reference/vendors.md`, проверено 07.12.2026
- лимиты: deepseek-v4.1-flash: 43300 запросов/5 ч, $100/$200 в месяц — `01-Reference/vendors.md`, проверено 07.12.2026

## Внутренние бенчи v0.3

**Бенчи: нет данных** — отчёта в `~/.local/state/opencode/bench/` нет, в матрице v0.3 модель отсутствует.

В матрице v0.2 (`01-Reference/model-benchmarks/matrix.md`) модели тоже нет.

## Вердикт и роль

- пул владельца: `enabled = true`, priority `0`
- admission: **not-benched**
- reason: в `admission.json` записи нет — модель не допущена; в роутинг не попадает (`routing.yaml`: нужен admitted + enabled)

## Заметки

- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.
