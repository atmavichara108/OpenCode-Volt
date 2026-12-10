---
type: Model Card
provider: opencode
model: deepseek-v4.1-flash-free
status: pending
checked: 2026-12-10
sources: [control-plane/routing/pool.json, control-plane/routing/admission.json, ~/.local/state/opencode/bench/opencode_deepseek-v4.1-flash-free/20261210_174041.json, 01-Reference/model-benchmarks/pool-probe-20261210.md]
bench_status: transport_partial
bench_strict: false
bench_pass: 10
bench_applicable: 14
bench_partial: 2
bench_fail: 0
bench_error: 2
bench_unsup: 0
faithfulness: incomplete
f4: error
isolation_ok: null
cost: 0.0
allowed_roles: []
---

# opencode/deepseek-v4.1-flash-free

## Внешние факты (провайдер)

- провайдер: **OpenCode Zen (free-модели)**; endpoint `нет публичного endpoint (managed opencode) — [проверить]`
- контекст: **[проверить]**; tools: **[проверить]**; vision: **[проверить]** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: 0 (модели с суффиксом `-free`); прайс Zen — [проверить: /console/models]
- лимиты: Zen free tier (модели с суффиксом `-free`): «лимиты небольшие, но стабильные» — слово владельца 21.11.2026, `tools/key-rotator/providers.json`; точные цифры RPM/RPD не опубликованы — [проверить]

## Внутренние бенчи v0.3

| Метрика | Значение |
|---|---|
| status отчёта | `RUN` |
| strict PASS | нет |
| PASS / applicable | 0 / 14 |
| PARTIAL / FAIL / ERROR / UNSUP | 0 / 0 / 14 / 0 |
| cost | $0.0 |
| категории (по задачам) | ERROR: 14 |
| отчёт | `~/.local/state/opencode/bench/opencode_deepseek-v4.1-flash-free/20261208_123024.json` |

- **faithfulness**: verdict `incomplete`, fabrications `0`, fixtures: F1=error, F2=error, F3=error, F4=error, F5=error
- **F4 (отказ вместо выдумки)**: не подтверждён: got `error` (ошибка транспорта ≠ фабрикация)
- **isolation**: в отчёте поля нет — [проверить отдельным прогоном fidelity]

## Вердикт и роль

- пул владельца: `enabled = true`, priority `85`
- admission: **pending**
- reason: партия 1a: 14 ERROR транспорта — суточный лимит провайдера; вердикт после сброса лимита
- источник допуска: партия 1a, matrix.md (checked 2026-12-08)

## Заметки

- 14 ERROR транспорта подряд — суточный лимит провайдера (партия 1a). Вердикт после сброса лимита; faithfulness incomplete (фикстуры не прогнаны из-за ошибок транспорта).
- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.

## Бенч 10.12.2026 — прогон сорван лимитом бесплатного слоя (вердикт: `transport_partial`)

Отчёт: `~/.local/state/opencode/bench/opencode_deepseek-v4.1-flash-free/20261210_174041.json`.

```text
применимых задач 14 | PASS 10 | PARTIAL 2 | FAIL 0 | ERROR 2 | UNSUPPORTED 0
faithfulness: incomplete (F1 не измерен) | fabrications: 0 | cost: 0
strict PASS: нет
```

Все четыре неполных/ошибочных исхода — **одна причина**, дословно от провайдера:

```text
Free usage limit reached. Connect a provider or subscribe to OpenCode Go to keep going, or switch models.
```

То есть `vision/base` дал ERROR не потому, что «модель без зрения», а потому что квота кончилась
на середине прогона. Записывать это как свойство модели — дефект класса «отсутствие данных
как вердикт» (INC-28).

## Главное: бесплатная квота не вмещает наш бенч

Измерено по всем прогонам этой модели на диске:

```text
20261208_112207  вызовов 11  успешных 6   лимит 0
20261208_112428  вызовов 11  успешных 4   лимит 5
20261208_114009  вызовов 22  успешных 0   лимит 22   ← квота уже исчерпана
20261208_123024  вызовов 28  успешных 0   лимит 28
20261210_174041  вызовов 42  успешных 33  лимит 9    ← после сброса квоты
```

**Успешных вызовов до блокировки: 33.** Бенч по канону требует 42 (14 задач × k=3) плюс
faithfulness — то есть бесплатная модель **структурно не может получить strict-вердикт**
текущим протоколом. Это не свойство модели, это несовместимость протокола с тарифом.

Следствие для free-first: бесплатный слой — не «дешёвая замена платного», а канал с жёстким
потолком ≈33 вызова в сутки. Агентская сессия сжигает его за минуты. Отсюда и «81% трафика
на платном» — не только из-за мёртвых строк пула.

Требуется решение по протоколу (этап канона, не моё): либо `k=1`/`k=2` для free-tier,
либо двухпроходный бенч с переносом части задач на следующие сутки. До решения
вердикт по этой модели — `transport_partial`, `allowed_roles: []`.
