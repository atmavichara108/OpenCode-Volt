---
type: Model Card
provider: nvidia
model: minimaxai/minimax-m3.1-flash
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

# nvidia/minimaxai/minimax-m3.1-flash

## Внешние факты (провайдер)

- провайдер: **NVIDIA integrate.api (NIM)**; endpoint `https://integrate.api.nvidia.com/v1`
- контекст: **[проверить]**; tools: **да (гейт tools v0.2 PASS)**; vision: **[проверить]** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: бесплатный доступ для участников NVIDIA Developer Program (прототипирование); платный NVIDIA AI Enterprise — от $4500/GPU/год [проверить: официальная страница цен] — `01-Reference/vendors.md`
- лимиты: до 40 RPM на большинство моделей Build/NIM API, лимиты вместо кредитов; при превышении HTTP 429; цифра «1000 кредитов» текущей официальной страницей не подтверждена — `01-Reference/vendors.md`, проверено 26.11.2026

## Внутренние бенчи v0.3

**Бенчи: нет данных** — отчёта в `~/.local/state/opencode/bench/` нет, в матрице v0.3 модель отсутствует.

Единственный след — матрица бенчей **v0.2** (`01-Reference/model-benchmarks/matrix.md`), не v0.3 и не пригодна для допуска:

```
| nvidia / minimaxai/minimax-m3.1-flash | 1.0 / 1.0 ✓ | ERROR | ERROR | 1.0 | tools | 2026-11-15T12:29:55Z | 0.2.0 | 2fcf9f19daa3 |
```

Перепроверить: прогон v0.3 в партии этапа 4.

## Вердикт и роль

- пул владельца: `enabled = true`, priority `0`
- admission: **not-benched**
- reason: в `admission.json` записи нет — модель не допущена; в роутинг не попадает (`routing.yaml`: нужен admitted + enabled)

## Заметки

- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.
