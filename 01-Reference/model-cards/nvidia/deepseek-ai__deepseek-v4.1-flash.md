---
type: Model Card
provider: nvidia
model: deepseek-ai/deepseek-v4.1-flash
status: not-benched
checked: 2026-12-08
sources: [01-Reference/vendors.md, tools/key-rotator/providers.json, control-plane/routing/pool.json, control-plane/routing/admission.json, ~/.local/state/opencode/bench/nvidia_deepseek-ai_deepseek-v4.1-flash/20261208_114319.json]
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

# nvidia/deepseek-ai/deepseek-v4.1-flash

## Внешние факты (провайдер)

- провайдер: **NVIDIA integrate.api (NIM)**; endpoint `https://integrate.api.nvidia.com/v1`
- контекст: **[проверить]**; tools: **да (по бенчу v0.2 — [проверить])**; vision: **[проверить]** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: бесплатный доступ для участников NVIDIA Developer Program (прототипирование); платный NVIDIA AI Enterprise — от $4500/GPU/год [проверить: официальная страница цен] — `01-Reference/vendors.md`
- лимиты: до 40 RPM на большинство моделей Build/NIM API, лимиты вместо кредитов; при превышении HTTP 429; цифра «1000 кредитов» текущей официальной страницей не подтверждена — `01-Reference/vendors.md`, проверено 26.11.2026

## Внутренние бенчи v0.3

**Бенчи: нет данных** — отчёт `UNVERIFIED`: задачи не запускались (каталог OpenCode; список провайдера недоступен).

| Метрика | Значение |
|---|---|
| status отчёта | `UNVERIFIED` — каталог OpenCode; список провайдера недоступен |
| strict PASS | нет |
| PASS / applicable | 0 / 0 |
| PARTIAL / FAIL / ERROR / UNSUP | 0 / 0 / 0 / 0 |
| cost | $0.0 |
| отчёт | `~/.local/state/opencode/bench/nvidia_deepseek-ai_deepseek-v4.1-flash/20261208_114319.json` |

- **faithfulness**: нет данных (отчёт статуса `UNVERIFIED`/`ABSENT`, фикстуры не прогонялись)

## Вердикт и роль

- пул владельца: `enabled = true`, priority `0`
- admission: **not-benched**
- reason: в `admission.json` записи нет — модель не допущена; в роутинг не попадает (`routing.yaml`: нужен admitted + enabled)

## Заметки

- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.
