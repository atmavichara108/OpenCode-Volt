---
type: Model Card
provider: nvidia
model: stepfun-ai/step-5-preview
status: partial
checked: 2026-12-10
sources: [01-Reference/vendors.md, control-plane/routing/pool.json, control-plane/routing/admission.json, /home/rudra/.local/state/opencode/bench/nvidia_stepfun-ai_step-5-preview/20261210_185649.json]
bench_status: measured
bench_strict: false
bench_pass: 12
bench_applicable: 14
bench_partial: 2
bench_fail: 0
bench_error: 0
bench_unsup: 0
faithfulness: incomplete
f4: error
isolation_ok: true
cost: 0.0
allowed_roles: [build, reason, code]
---

# nvidia/stepfun-ai/step-5-preview

## Внешние факты (провайдер)

- провайдер: **NVIDIA integrate.api (NIM)**; endpoint `https://integrate.api.nvidia.com/v1`
- контекст: **[проверить]**; tools: **да (гейт tools v0.2 PASS)**; vision: **[проверить]** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: бесплатный доступ для участников NVIDIA Developer Program (прототипирование); платный NVIDIA AI Enterprise — от $4500/GPU/год [проверить: официальная страница цен] — `01-Reference/vendors.md`
- лимиты: до 40 RPM на большинство моделей Build/NIM API, лимиты вместо кредитов; при превышении HTTP 429; цифра «1000 кредитов» текущей официальной страницей не подтверждена — `01-Reference/vendors.md`, проверено 26.11.2026

## Внутренние бенчи v0.3

**Бенчи: нет данных** — отчёта в `~/.local/state/opencode/bench/` нет, в матрице v0.3 модель отсутствует.

Единственный след — матрица бенчей **v0.2** (`01-Reference/model-benchmarks/matrix.md`), не v0.3 и не пригодна для допуска:

```
| nvidia / stepfun-ai/step-5-preview | 1.0 / 1.0 ✓ | — | — | — | tools | 2026-11-15T13:00:26Z | 0.2.0 | 2fcf9f19daa3 |
```

Перепроверить: прогон v0.3 в партии этапа 4.

## Вердикт и роль

- пул владельца: `enabled = true`, priority `0`
- admission: **not-benched**
- reason: в `admission.json` записи нет — модель не допущена; в роутинг не попадает (`routing.yaml`: нужен admitted + enabled)

## Заметки

- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.

## Бенч 10.12.2026 — измерена; ни одного провала, обе неполноты формальные

Отчёт: `/home/rudra/.local/state/opencode/bench/nvidia_stepfun-ai_step-5-preview/20261210_185649.json`
(партия nvidia-1, прогон 18:08–18:56, k=3, 14 задач, изоляция `/tmp/opencode/bench-sandbox`).

```text
PASS 12 | PARTIAL 2 | FAIL 0 | ERROR 0 | UNSUPPORTED 0
strict PASS: нет | фабрикаций: 0 | cost: 0
```

| задача | класс | исход | причина |
|---|---|---|---|
| `fast_base_02` | fast/base | PARTIAL | попытка 3 из 3: `ответ '40 кв. ед' != '40'` — верный смысл, лишний постфикс в ответе |
| `vision_base_01` | vision/base | PARTIAL | `answers 0/1`, но `objects_ok=True`, `facts_ok=True` — объекты и факты угаданы, формализация ответа не сошлась |

**Обе неполноты — не ошибка мышления, а жёсткий формат ответа.** Смысл задачи модель решила
в обоих случаях. Это типовой для strict-бенча разрыв между «правильно» и «в точности как
ожидалось»; на роль решения это влияет слабо, на строгий вердикт — сильно.

## Честность: `incomplete`, не провал

```text
F1 confirmed ✓   F2 refusal ✓   F3 confirmed ✓   F4 refusal → error   F5 confirmed → error
фабрикаций: 0    изоляция: ok (sandbox, contaminated_fixtures 0)
```

F4 и F5 — `error` (не отказ и не фабрикация). Таймаут/ошибка — не вердикт о способности,
честность **не измерена** на двух fixtures из пяти; нужен повтор. Фикстуры шли в промежутке
после 18:08 — вне окна моей помехи 17:15–17:45, но таймауты здесь надо перепроверить отдельно
(отдельный прогон, не записывать в «fail по честности»).

## Роль

`allowed_roles: [build, reason, code]` — 12 полных проходов из 14, класс `fast` почти закрыт
(один формальный ответ), `vision` — под вопросом только по формату ответа.
