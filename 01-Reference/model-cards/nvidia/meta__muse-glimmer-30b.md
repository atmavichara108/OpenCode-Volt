---
type: Model Card
provider: nvidia
model: meta/muse-glimmer-30b
status: absent
checked: 2026-12-08
sources: [01-Reference/vendors.md, tools/key-rotator/providers.json, control-plane/routing/pool.json, control-plane/routing/admission.json, ~/.local/state/opencode/bench/nvidia_meta_muse-glimmer-30b/20261208_114319.json]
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

# nvidia/meta/muse-glimmer-30b

## Внешние факты (провайдер)

- провайдер: **NVIDIA integrate.api (NIM)**; endpoint `https://integrate.api.nvidia.com/v1`
- контекст: **131 000**; tools: **да**; vision: **да** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: бесплатный доступ для участников NVIDIA Developer Program (прототипирование); платный NVIDIA AI Enterprise — от $4500/GPU/год [проверить: официальная страница цен] — `01-Reference/vendors.md`
- лимиты: до 40 RPM на большинство моделей Build/NIM API, лимиты вместо кредитов; при превышении HTTP 429; цифра «1000 кредитов» текущей официальной страницей не подтверждена — `01-Reference/vendors.md`, проверено 26.11.2026

## Внутренние бенчи v0.3

**Бенчи: нет данных** — отчёт `ABSENT`: задачи не запускались (прямой /v1/models nvidia (32 модели, muse отсутствует), проверка Ротатора 08.12).

| Метрика | Значение |
|---|---|
| status отчёта | `ABSENT` — прямой /v1/models nvidia (32 модели, muse отсутствует), проверка Ротатора 08.12 |
| strict PASS | нет |
| PASS / applicable | 0 / 0 |
| PARTIAL / FAIL / ERROR / UNSUP | 0 / 0 / 0 / 0 |
| cost | $0.0 |
| отчёт | `~/.local/state/opencode/bench/nvidia_meta_muse-glimmer-30b/20261208_114319.json` |

- **faithfulness**: нет данных (отчёт статуса `UNVERIFIED`/`ABSENT`, фикстуры не прогонялись)

След v0.2 (не пригоден для допуска):

```
| nvidia / meta/muse-glimmer-30b | 1.0 / 1.0 ✓ | 0.8 / 0.75 ✓ | TRUNCATED | 1.0 | tools, build | 2026-11-15T12:04:23Z | 0.2.0 | 2fcf9f19daa3 |
```

## Вердикт и роль

- пул владельца: `enabled = false`, priority `60`
- автоотключение: absent: в /v1/models nvidia 08.12 модель отсутствует (404); в статическом каталоге тоже нет (at 2026-12-08)
- admission: **absent**
- reason: в /v1/models nvidia 08.12 модель отсутствует (404); в статическом каталоге тоже нет
- источник допуска: кафедра вендоров: rmpp-muse-absent-1208; проверка /v1/models (checked 2026-12-08)

## Заметки

- Модель пропала из живого каталога nvidia: прямой GET /v1/models 08.12 (32 модели) её не содержит, в статическом каталоге тоже нет. Автоотключена в пуле (`auto_disabled`, 2026-12-08).
- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.
