---
type: Model Card
provider: amd-radeon
model: MiMo-V2.6-Flash
status: not-benched
checked: 2026-12-08
sources: [01-Reference/vendors.md, tools/key-rotator/providers.json, control-plane/routing/pool.json, control-plane/routing/admission.json]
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

# amd-radeon/MiMo-V2.6-Flash

## Внешние факты (провайдер)

- провайдер: **AMD Radeon Cloud Token Factory**; endpoint `https://developer.amd.com.cn/radeon/api/v1`
- контекст: **1 048 576**; tools: **да**; vision: **да** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: биллинг в pts за 1M токенов; цена конкретной модели — [проверить] (вендорская страница цен Token Factory)
- лимиты: 30 RPM на ключ, 120 RPM на IP, 8 одновременных запросов на ключ; шлюз — 20 RPM на аккаунт (окно 60 с) — `01-Reference/vendors.md`, проверено 07.12.2026
- лимиты: дневной кап в pts на КЛЮЧ: 1 pt/сутки, сброс 16:00 UTC (00:00 Beijing); при исчерпании HTTP 429 — `01-Reference/vendors.md`, `tools/key-rotator/providers.json` (живая проба 07.12.2026)

## Внутренние бенчи v0.3

**Бенчи: нет данных** — отчёта в `~/.local/state/opencode/bench/` нет, в матрице v0.3 модель отсутствует.

Единственный след — матрица бенчей **v0.2** (`01-Reference/model-benchmarks/matrix.md`), не v0.3 и не пригодна для допуска:

```
| amd-radeon / MiMo-V2.6-Flash | 1.0 / 1.0 ✓ | ERROR | 0.5 / 0.7 ✗ | 1.0 | tools | 2026-11-07T08:25:56Z | 0.2.0 | 2fcf9f19daa3 |
```

Перепроверить: прогон v0.3 в партии этапа 4.

## Вердикт и роль

- пул владельца: `enabled = true`, priority `12`
- admission: **not-benched**
- reason: в `admission.json` записи нет — модель не допущена; в роутинг не попадает (`routing.yaml`: нужен admitted + enabled)

## Заметки

- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.
