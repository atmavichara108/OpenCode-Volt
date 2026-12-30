---
type: Model Card
provider: vercel
model: zai/glm-5.3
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

# vercel/zai/glm-5.3

## Внешние факты (провайдер)

- провайдер: **Vercel AI Gateway**; endpoint `https://ai-gateway.vercel.sh/v1`
- **featured-модель Token Pass** — 20× ($100 list-price на пакет $5/мес) — `01-Reference/provider-cards/vercel.md`
- контекст: **1 000 000**; max_tokens: **1 000 000**
- tags: `reasoning`, `tool-use`, `structured-output`, `open-weights`, `explicit-caching`, `implicit-caching`
- цена (каталог Vercel, 21.12.2026): вход **$1.40/1M**, выход **$4.40/1M**, cache read $0.14/1M
  (list price из docs Token Pass совпадает: $1.40 / $4.40)
- объявлена в конфиге opencode (блок `vercel`, коммит dotfiles `6a6c2e7`, 21.12.2026);
  проба Ротатора 21.12 через `opencode run` — отвечает.

## Статус

`not-benched` — в пуле и допуске нет. Первый кандидат на бенч среди vercel-моделей (20× на Token Pass).
