---
type: Model Card
provider: amd-radeon
model: DeepSeek-V4-Flash-Vision-Exp
status: absent
checked: 2026-12-08
sources: [01-Reference/vendors.md, tools/key-rotator/providers.json, control-plane/routing/pool.json, control-plane/routing/admission.json, ~/.local/state/opencode/bench/amd-radeon_DeepSeek-V4-Flash-Vision-Exp/20261208_114319.json]
bench_status: absent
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

# amd-radeon/DeepSeek-V4-Flash-Vision-Exp

## Внешние факты (провайдер)

- провайдер: **AMD Radeon Cloud Token Factory**; endpoint `https://developer.amd.com.cn/radeon/api/v1`
- контекст: **1 048 576**; tools: **да**; vision: **да** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: биллинг в pts за 1M токенов; цена конкретной модели — [проверить] (вендорская страница цен Token Factory)
- лимиты: 30 RPM на ключ, 120 RPM на IP, 8 одновременных запросов на ключ; шлюз — 20 RPM на аккаунт (окно 60 с) — `01-Reference/vendors.md`, проверено 07.12.2026
- лимиты: дневной кап в pts на КЛЮЧ: 1 pt/сутки, сброс 16:00 UTC (00:00 Beijing); при исчерпании HTTP 429 — `01-Reference/vendors.md`, `tools/key-rotator/providers.json` (живая проба 07.12.2026)

## Внутренние бенчи v0.3

**Бенчи: нет данных** — отчёт `ABSENT`: задачи не запускались (провайдер amd-radeon: 16 моделей, прямой /models; модели нет).

| Метрика | Значение |
|---|---|
| status отчёта | `ABSENT` — провайдер amd-radeon: 16 моделей, прямой /models; модели нет |
| strict PASS | нет |
| PASS / applicable | 0 / 0 |
| PARTIAL / FAIL / ERROR / UNSUP | 0 / 0 / 0 / 0 |
| cost | $0.0 |
| отчёт | `~/.local/state/opencode/bench/amd-radeon_DeepSeek-V4-Flash-Vision-Exp/20261208_114319.json` |

- **faithfulness**: нет данных (отчёт статуса `UNVERIFIED`/`ABSENT`, фикстуры не прогонялись)

След v0.2 (не пригоден для допуска):

```
| amd-radeon / DeepSeek-V4-Flash-Vision-Exp | ERROR | — | — | — | — | 2026-11-07T08:07:15Z | 0.2.0 | 2fcf9f19daa3 |
```

## Вердикт и роль

- пул владельца: `enabled = false`, priority `15`
- автоотключение: absent: в /v1/models amd-radeon 08.12 отсутствует (16 моделей, Vision-Exp нет) (at 2026-12-08)
- admission: **absent**
- reason: в /v1/models amd-radeon 08.12 отсутствует (16 моделей, Vision-Exp нет)
- источник допуска: прямой GET /v1/models amd-radeon (checked 2026-12-08)

## Заметки

- Отсутствует в живом каталоге amd-radeon 08.12 (16 моделей, Vision-Exp нет) — автоотключена в пуле.
- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.
