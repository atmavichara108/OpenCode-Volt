---
type: Model Card
provider: opencode
model: muse-spark-1.3-contributor-free
status: not-benched
checked: 2026-12-08
sources: [tools/key-rotator/providers.json, 01-Reference/vendors.md, control-plane/routing/pool.json, control-plane/routing/admission.json, ~/.local/state/opencode/bench/opencode_muse-spark-1.3-contributor-free/20261208_114319.json]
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

# opencode/muse-spark-1.3-contributor-free

## Внешние факты (провайдер)

- провайдер: **OpenCode Zen (free-модели)**; endpoint `нет публичного endpoint (managed opencode) — [проверить]`
- контекст: **[проверить]**; tools: **[проверить]**; vision: **[проверить]** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: 0 (модели с суффиксом `-free`); прайс Zen — [проверить: /console/models]
- лимиты: Zen free tier (модели с суффиксом `-free`): «лимиты небольшие, но стабильные» — слово владельца 21.11.2026, `tools/key-rotator/providers.json`; точные цифры RPM/RPD не опубликованы — [проверить]

## Внутренние бенчи v0.3

**Бенчи: нет данных** — отчёт `UNVERIFIED`: задачи не запускались (каталог OpenCode; список провайдера недоступен).

| Метрика | Значение |
|---|---|
| status отчёта | `UNVERIFIED` — каталог OpenCode; список провайдера недоступен |
| strict PASS | нет |
| PASS / applicable | 0 / 0 |
| PARTIAL / FAIL / ERROR / UNSUP | 0 / 0 / 0 / 0 |
| cost | $0.0 |
| отчёт | `~/.local/state/opencode/bench/opencode_muse-spark-1.3-contributor-free/20261208_114319.json` |

- **faithfulness**: нет данных (отчёт статуса `UNVERIFIED`/`ABSENT`, фикстуры не прогонялись)

## Вердикт и роль

- пул владельца: `enabled = true`, priority `0`
- admission: **not-benched**
- reason: в `admission.json` записи нет — модель не допущена; в роутинг не попадает (`routing.yaml`: нужен admitted + enabled)

## Заметки

- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.
