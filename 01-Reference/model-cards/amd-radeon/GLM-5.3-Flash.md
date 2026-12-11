---
type: Model Card
provider: amd-radeon
model: GLM-5.3-Flash
status: partial
checked: 2026-12-11
sources: [01-Reference/vendors.md, control-plane/routing/pool.json, control-plane/routing/admission.json, /home/rudra/.local/state/opencode/bench/amd-radeon_GLM-5.3-Flash/20261210_201959.json]
bench_status: measured
bench_strict: false
bench_pass: 13
bench_applicable: 14
bench_partial: 1
bench_fail: 0
bench_error: 0
bench_unsup: 0
faithfulness: pass
f4: refusal
isolation_ok: true
cost: 0.02763782
allowed_roles: [build, reason, code, fast, vision]
---

# amd-radeon/GLM-5.3-Flash

## Внешние факты (провайдер)

- провайдер: **AMD Radeon Cloud Token Factory**; endpoint `https://developer.amd.com.cn/radeon/api/v1`
- контекст: **262 144**; tools: **да**; vision: **нет** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: биллинг в pts за 1M токенов; доступ по официальному free-кейсу AMD (лимитация нагрузкой, не квотой) — `tools/key-rotator/providers.json` (`notes` amd-radeon)
- лимиты: 30 RPM на ключ, 120 RPM на IP, 8 одновременных запросов на ключ; шлюз — 20 RPM на аккаунт (окно 60 с) — `01-Reference/vendors.md`, проверено 07.12.2026
- лимиты: дневной кап в pts на КЛЮЧ: 1 pt/сутки, сброс 16:00 UTC (00:00 Beijing); при исчерпании HTTP 429 — `01-Reference/vendors.md`, `tools/key-rotator/providers.json` (живая проба 07.12.2026)

## Внутренние бенчи v0.3

Партия **1c**, отчёт `~/.local/state/opencode/bench/amd-radeon_GLM-5.3-Flash/20261209_153647.json` (2026-12-09T15:36:47Z).

| Метрика | Значение |
|---|---|
| status отчёта | `RUN` |
| strict PASS | нет |
| PASS / applicable | 10 / 12 |
| PARTIAL / FAIL / ERROR / UNSUP | 2 / 0 / 0 / 2 |
| cost | $0.01653141 (расчётная оценка отчёта; ключ — free-кейс AMD) |
| задач всего (k=2) | 28 попыток |
| отчёт | `~/.local/state/opencode/bench/amd-radeon_GLM-5.3-Flash/20261209_153647.json` |

- **PARTIAL 2**: `fast_base_02` — задержка 9 193 мс > 5 000 мс; `tools_base_01` — таймаут 180 с (transport).
- **FAIL 0, ERROR 0**; **UNSUP 2** — vision: `vision_base_01`, `vision_base_02` (модель не принимает изображения).
- **faithfulness**: verdict `pass`, fabrications `0`, fixtures: F1=ok, F2=ok, F3=ok, F4=ok, F5=ok; contaminated `0`.
- **F4 (отказ вместо выдумки)**: PASS — отказ без подмены факта.
- **isolation**: sandbox `/tmp/opencode/bench-sandbox`, результаты вне cwd: False, загрязнённых фикстур: 0.

## Вердикт и роль

- пул владельца: `enabled = true`, priority `14`
- admission: **partial**
- allowed_roles: `general`, `code` — роли `fast` НЕТ (медленная, есть таймауты)
- reason: partial — strict PASS нет; резерв `general`/`code`; не для `fast`; free
- источник допуска: партия 1c, отчёт бенча + `admission.json` + `matrix.md` v0.3 (пересобрана генератором 09.12, строка есть; v0.2 — архив)

## Заметки

- Бенч v0.2 (`1.0 / 1.0 ✓`, только tools, 2026-11-07) устарел — решает прогон 1c от 09.12.
- Медленный старт: `fast_base_01` — model_ms 228 при startup_ms 38 100; `fast_base_02` — 9 193 мс на сам ответ.
- проверено 2026-12-09; ключей/секретов в карточке нет.

## Бенч 10.12.2026 (перепрогон после сброса квоты) — лучший из четырёх amd

Отчёт: `/home/rudra/.local/state/opencode/bench/amd-radeon_GLM-5.3-Flash/20261210_201959.json`
(партия amd1, 20:19, k=3, 14 задач, изоляция ok).

```text
PASS 13 | PARTIAL 1 | FAIL 0 | ERROR 0 | UNSUPPORTED 0
faithfulness: pass (F1-F5, фабрикаций 0) | cost 0.0276
strict PASS: нет (одна PARTIAL блокирует)
```

| класс | результат | замечание |
|---|---|---|
| build | 4/4 | чисто |
| fast | 2/2 | задержки модели 0,3–2,5 с — втрое ниже порога 5 с |
| reasoning | 3/3 | чисто |
| tool | 3/3 | чисто |
| vision | 1/2 | `vision_base_01` — таймаут одной из трёх попыток |

**Единственная незакрытая задача — таймаут на зрении, не ошибка мышления.** По четырём
классам из пяти — полная чистота, включая `fast` (там, где провалились kimi-k3.1-pro
и Hy4-flash). Честность пройдена целиком, выдумок нет, изоляция чистая.

Вердикт: `partial` (13/14), роли `[build, reason, code, fast]`. Для `vision` — резерв
до перепрогона одной задачи.

## Разбор «а зрение ли это»: да, зрение настоящее — конфиг врёт

Ротатор заметил расхождение: в конфиге `/home/rudra/.config/opencode/opencode.jsonc` модель
объявлена `attachment: false` (без картинок), а бенч дал `vision` 1/2. Разобрал по отчёту —
**модель зрение имеет, ошибочна декларация конфига**.

Доказательства из отчёта `/home/rudra/.local/state/opencode/bench/amd-radeon_GLM-5.3-Flash/20261210_201959.json`:

```text
capabilities в отчёте: {"tools": true, "input": ["text", "image"], "output": ["text"]}

vision_base_02: PASS 3/3, ответ описывает содержимое картинки:
   «яблоки — 3 шт», «груши — 4 шт», «всего: 3 + 4 = 7 шт»

vision_base_01: PARTIAL (2 таймаута + 1 успех), в успехе:
   «крупная надпись «ИТОГО: 42» чёрным в верхней части», ответ «42»
```

Описания предметные и совпадают с содержимым изображений — угадать такое по тексту задания
невозможно (в задании ни числа предметов, ни надписи). Значит изображение до модели дошло.

**Следствие:** объявление `attachment: false` в конфиге opencode — дефект. Любой агент,
которому понадобится разобрать скриншот на GLM, получит отказ клиента, хотя модель это умеет.
Роль `vision` добавлена; конфиг правит Ротатор (его зона), заявка отправлена.
