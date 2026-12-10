---
type: Model Card
provider: amd-radeon
model: MiMo-V2.6-Flash
status: admitted
checked: 2026-12-09
sources: [01-Reference/vendors.md, tools/key-rotator/providers.json, control-plane/routing/pool.json, control-plane/routing/admission.json, ~/.local/state/opencode/bench/amd-radeon_MiMo-V2.6-Flash/20261209_204353.json]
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
isolation_ok: true
cost: 0.0160125
allowed_roles: [general, code, build, reason, vision]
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

## Пробы изображений (10.12)

- PNG (320×180, 3 прямоугольника, 1.5 МБ за 3 кадра) — **видит**, описания верные.
- **JPEG 1792×1080 156 КБ (реальный кадр) — `NO_IMAGE`.** Для монтажа не годится: экспорт даёт JPEG.
- Последствие: роль `vision` снята из `allowed_roles`, класс `vision` в `routing.yaml` переведён на `Qwen4-35B-A3B` (коммит `3274768d`).
- `ECONNRESET` 10.12 — однократный, на трёх последующих прогонах не воспроизведён (транзиент транспорта, не модель).
