---
type: Model Card
provider: nvidia
model: thinkingmachines/inkling-2-mini
status: not-benched
checked: 2026-12-21
sources: [01-Reference/vendors.md, ~/.config/opencode/providers.json, проба opencode run 19.12.2026]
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

# nvidia/thinkingmachines/inkling-2-mini

## Внешние факты (провайдер)

- провайдер: **NVIDIA integrate.api (NIM)**; endpoint `https://integrate.api.nvidia.com/v1`
- контекст: **[проверить]** (в `/models` nvidia поле context_length не отдаётся)
- цена: бесплатный доступ (NVIDIA Developer Program) — `01-Reference/vendors.md`
- лимиты: до 40 RPM на большинство моделей Build/NIM API

## Использование

- профиль opencode: **`nv.free`** — с 19.12.2026, после того как `step-5-preview` завис
  (инцидент NVIDIA Cloud Functions) — `01-Reference/vendors.md`
- **проба 19.12.2026** (`opencode run -m nvidia/thinkingmachines/inkling-2-mini`, «Сколько будет 2+2?»):
  ответ верный («2+2 = 4»), но **с посторонним текстом** (упоминает «скрипт, который запускает
  внешние прогоны opencode») — модель болтлива. Для `free`-роли допустимо, выше — нет.
- бенч не проводился.

## Status

`not-benched` — живёт как временный `nv.free`. После возвращения `step-5-preview` — пересмотреть.
