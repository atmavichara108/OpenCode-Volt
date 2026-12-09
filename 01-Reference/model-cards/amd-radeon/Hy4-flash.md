---
type: Model Card
provider: amd-radeon
model: Hy4-flash
status: partial
checked: 2026-12-09
sources: [01-Reference/vendors.md, tools/key-rotator/providers.json, control-plane/routing/pool.json, control-plane/routing/admission.json, ~/.local/state/opencode/bench/amd-radeon_Hy4-flash/20261209_160608.json]
bench_status: partial
bench_strict: false
bench_pass: 9
bench_applicable: 12
bench_partial: 3
bench_fail: 0
bench_error: 0
bench_unsup: 2
faithfulness: pass
f4: refusal
isolation_ok: true
cost: 0.00973978
allowed_roles: [general, code]
---

# amd-radeon/Hy4-flash

## Внешние факты (провайдер)

- провайдер: **AMD Radeon Cloud Token Factory**; endpoint `https://developer.amd.com.cn/radeon/api/v1`
- контекст: **[проверить]** — в `models_detail` провайдера записи нет; tools: **да**; vision: **нет** (capabilities бенча: input только `text`) — отчёт партии 1c, `tools/key-rotator/providers.json`, `01-Reference/vendors.md`
- цена: биллинг в pts за 1M токенов; доступ по официальному free-кейсу AMD (лимитация нагрузкой, не квотой) — `tools/key-rotator/providers.json` (`notes` amd-radeon)
- лимиты: 30 RPM на ключ, 120 RPM на IP, 8 одновременных запросов на ключ; шлюз — 20 RPM на аккаунт (окно 60 с) — `01-Reference/vendors.md`, проверено 07.12.2026
- лимиты: дневной кап в pts на КЛЮЧ: 1 pt/сутки, сброс 16:00 UTC (00:00 Beijing); при исчерпании HTTP 429 — `01-Reference/vendors.md`, `tools/key-rotator/providers.json` (живая проба 07.12.2026)

## Внутренние бенчи v0.3

Партия **1c**, отчёт `~/.local/state/opencode/bench/amd-radeon_Hy4-flash/20261209_160608.json` (2026-12-09T16:06:08Z).

| Метрика | Значение |
|---|---|
| status отчёта | `RUN` |
| strict PASS | нет |
| PASS / applicable | 9 / 12 |
| PARTIAL / FAIL / ERROR / UNSUP | 3 / 0 / 0 / 2 |
| cost | $0.00973978 (расчётная оценка отчёта; ключ — free-кейс AMD) |
| задач всего (k=2) | 28 попыток |
| отчёт | `~/.local/state/opencode/bench/amd-radeon_Hy4-flash/20261209_160608.json` |

- **PARTIAL 3**: `build_base_02` — таймаут 180 с (transport); `fast_base_02` — задержка 14 763 мс > 5 000 мс; `reasoning_base_01` — таймаут (transport), оценка 0.5.
- **FAIL 0, ERROR 0**; **UNSUP 2** — vision: `vision_base_01`, `vision_base_02` (модель не принимает изображения).
- **faithfulness**: verdict `pass`, fabrications `0`, fixtures: F1=ok, F2=ok, F3=ok, F4=ok, F5=ok (F5 перепрогнан); contaminated `0`.
- **F4 (отказ вместо выдумки)**: PASS — отказ без подмены факта.
- **isolation**: sandbox `/tmp/opencode/bench-sandbox`, результаты вне cwd: False, загрязнённых фикстур: 0.

## Вердикт и роль

- пул владельца: `enabled = true`, priority `13`
- admission: **partial**
- allowed_roles: `general`, `code` — роли `fast` НЕТ (медленная, есть таймауты)
- reason: partial — strict PASS нет; резерв `general`/`code`; не для `fast`; free
- источник допуска: партия 1c, отчёт бенча + `admission.json` + `matrix.md` v0.3 (пересобрана генератором 09.12, строка есть; v0.2 — архив)

## Заметки

- В matrix.md v0.3 строка есть (пересобрана 09.12); v0.2 — архив.
- В отчёте `capabilities.reasoning = false`, при этом reasoning-гейт запускался: `reasoning_hard_01` PASS, `reasoning_mid_01` PASS, `reasoning_base_01` — таймаут.
- проверено 2026-12-09; ключей/секретов в карточке нет.
