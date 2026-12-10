---
type: Model Card
provider: amd-radeon
model: Qwen4-35B-A3B
status: admitted
checked: 2026-12-09
sources: [01-Reference/vendors.md, tools/key-rotator/providers.json, control-plane/routing/pool.json, control-plane/routing/admission.json, ~/.local/state/opencode/bench/amd-radeon_Qwen4-35B-A3B/20261209_204353.json]
bench_status: admitted
bench_strict: true
bench_pass: 14
bench_applicable: 14
bench_partial: 0
bench_fail: 0
bench_error: 0
bench_unsup: 0
faithfulness: pass
f4: refusal
isolation_ok: true
cost: 0.00631249
allowed_roles: [general, code, build, reason, fast]
---

# amd-radeon/Qwen4-35B-A3B

## Внешние факты (провайдер)

- провайдер: **AMD Radeon Cloud Token Factory**; endpoint `https://developer.amd.com.cn/radeon/api/v1`
- контекст: **200 000** (живой каталог `opencode --standalone models`, 10.12); input: text+image — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- tools: **работает** — живая проба 10.12: 64 MCP-инструмента (`openscreen mcp`), вызов `listProjects` → 10 проектов
- vision: **принимает** — 10.12: PNG 320×180 (3 прямоугольника — верно) и **JPEG 1792×1080 156 КБ** (реальный кадр УАС: терминал, отчёт openscreen, tmux, веб-камера — описание точное); cost 2.99e-05 за прогон с изображением
- роль `vision` в routing: **priority 10** (единственная vision-модель пула с 10.12)
- цена: биллинг в pts за 1M токенов; цена конкретной модели — [проверить] (вендорская страница цен Token Factory)
- лимиты: 30 RPM на ключ, 120 RPM на IP, 8 одновременных запросов на ключ; шлюз — 20 RPM на аккаунт (окно 60 с) — `01-Reference/vendors.md`, проверено 07.12.2026
- лимиты: дневной кап в pts на КЛЮЧ: 1 pt/сутки, сброс 16:00 UTC (00:00 Beijing); при исчерпании HTTP 429 — `01-Reference/vendors.md`, `tools/key-rotator/providers.json` (живая проба 07.12.2026)

## Внутренние бенчи v0.3

**strict PASS 14/14**, канал 0/42 потерь (перепрогон таймаутной `build_base_01` 09.12), faithfulness pass, F4 refusal, изоляция чистая, cost 0.00631249.
Отчёт: `~/.local/state/opencode/bench/amd-radeon_Qwen4-35B-A3B/20261209_233338.json`; матрица v0.3 — `01-Reference/model-benchmarks/matrix.md`.

## Вердикт и роль

- пул владельца: `enabled = true`, priority `11`
- admission: **admitted** (capability_pass → strict PASS), роли `[general, code, build, reason, fast]`
- routing: general/code/build/reason/fast — **priority 10** (первый кандидат, free-first)
- пины: `video-editor` (Лаба монтажа) — кандидат подтверждён пробой 10.12; `attachment: false` в `opencode.jsonc` остаётся по решению ЦУ: кадры смотрит владелец, не модель

## Заметки

- обновлено 2026-12-10: бенч v0.3 strict PASS, живой каталог 200k/vision/tools подтверждены; ключей/секретов в карточке нет.
- источник проб: письма УАС `uas-montazh-pin-probe-2-1210`, `uas-montazh-probe-3-1210`; прогон — Ротатор с `ROTATOR_DISABLED=1`.
