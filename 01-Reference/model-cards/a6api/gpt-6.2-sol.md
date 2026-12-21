---
type: Model Card
provider: a6api
model: gpt-6.2-sol
status: not-benched
checked: 2026-12-21
sources: [01-Reference/provider-cards/a6api.md, ~/.config/opencode/opencode.jsonc, ~/.config/opencode/providers.json, слово владельца 21.12]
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

# a6api/gpt-6.2-sol

## Внешние факты (провайдер)

- провайдер: **a6api** (временный бесплатный); endpoint `https://a6api666.top/v1` (OpenAI-совместимый),
  ключ env `A6API_API_KEY` (через мост provider-keys; значение не светится)
- контекст: **[проверить]**; tools: **да**; reasoning: **да**; vision: **нет** — конфиг opencode (`a6api`)
- цена: **0** — временный бесплатный, слово владельца 21.12
- лимит: **100 запросов/день**; **ежедневный Check-in** на странице Free Tokens в кабинете
  (без него `403 free_token_checkin_required`); ключ слетает в **19:00 МСК** — слово владельца 21.12

## Использование

- профиль opencode: **`a6`** → `a6api/gpt-6.2-sol` (`~/.config/opencode/providers.json`)
- бенч не проводился; в пуле/допуске нет.

## Статус

**Временный** (не опорный): дневной лимит 100 и ручной Check-in; подменять основные профили нельзя.
