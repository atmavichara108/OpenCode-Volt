---
type: Model Card
provider: vercel
model: deepseek/deepseek-v4.1-flash-1214
status: not-benched
checked: 2026-12-21
sources: [01-Reference/provider-cards/vercel.md, 01-Reference/vendors.md, ~/.config/opencode/opencode.jsonc, Vercel AI Gateway catalog (MCP, 21.12.2026), vercel.com/docs/ai-gateway/token-pass]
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

# vercel/deepseek/deepseek-v4.1-flash-1214

## Внешние факты (провайдер)

- провайдер: **Vercel AI Gateway**; endpoint `https://ai-gateway.vercel.sh/v1`
- **featured-модель Token Pass** — 10× ($50 list-price на пакет $5/мес)
- контекст: **1 048 576**; max_tokens: **262 144**
- tags: `implicit-caching`, `reasoning`, `structured-output`, `tool-use`, `vision`, `open-weights`, `file-input`
- цена: каталог Vercel (21.12.2026) — вход **$0.25/1M**, выход **$1.00/1M**, cache read $0.005/1M;
  docs Token Pass list price — $0.15 / $0.60 [расхождение — проверить по фактическому списанию: usage-выписка после первых рабочих дней на пакете, сверка Ротатора]
- объявлена в конфиге opencode (блок `vercel`, коммит dotfiles `6a6c2e7`, 21.12.2026); проба 21.12 — отвечает.

## Статус

`not-benched`. Это тот же DeepSeek V4.1 Flash, что у нас был на amd-radeon (13/14 там), но бенч
на шлюзе Vercel не проводился — вердикт модели не переносится, разный транспорт.
