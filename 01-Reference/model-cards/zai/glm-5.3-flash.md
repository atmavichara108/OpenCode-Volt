---
type: Model Card
provider: zai
model: glm-5.3-flash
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

# zai/glm-5.3-flash

## Внешние факты (провайдер)

- провайдер: **Z.AI GLM**; endpoint `https://api.z.ai/api/paas/v4`
- контекст: **[проверить]**; tools: **[проверить]**; vision: **[проверить]** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: GLM-5.3-Flash — $0.15/$0.5 за 1M токенов; аккаунт+ключ без платёжной карты — `01-Reference/vendors.md`, проверено 07.12.2026
- лимиты: квота на бесплатные модели не опубликована — [проверить: официальная страница квот] — `01-Reference/vendors.md`, проверено 07.12.2026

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
