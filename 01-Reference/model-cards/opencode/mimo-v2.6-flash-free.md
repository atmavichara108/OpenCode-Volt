---
type: Model Card
provider: opencode
model: mimo-v2.6-flash-free
status: not-benched
checked: 2026-12-08
sources: [tools/key-rotator/providers.json, 01-Reference/vendors.md, control-plane/routing/pool.json, control-plane/routing/admission.json]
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

# opencode/mimo-v2.6-flash-free

## Внешние факты (провайдер)

- провайдер: **OpenCode Zen (free-модели)**; endpoint `нет публичного endpoint (managed opencode) — [проверить]`
- контекст: **[проверить]**; tools: **[проверить]**; vision: **[проверить]** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: 0 (модели с суффиксом `-free`); прайс Zen — [проверить: /console/models]
- лимиты: Zen free tier (модели с суффиксом `-free`): «лимиты небольшие, но стабильные» — слово владельца 21.11.2026, `tools/key-rotator/providers.json`; точные цифры RPM/RPD не опубликованы — [проверить]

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
