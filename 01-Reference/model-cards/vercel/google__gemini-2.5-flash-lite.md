---
type: Model Card
provider: vercel
model: google/gemini-2.5-flash-lite
status: not-benched
checked: 2026-12-21
sources: [01-Reference/provider-cards/vercel.md, 01-Reference/vendors.md, ~/.config/opencode/opencode.jsonc, Vercel AI Gateway catalog (MCP, 21.12.2026)]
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

# vercel/google/gemini-2.5-flash-lite

## Внешние факты (провайдер)

- провайдер: **Vercel AI Gateway**; endpoint `https://ai-gateway.vercel.sh/v1` (OpenAI-совместимый)
- контекст: **1 048 576**; max_tokens: **65 535** — каталог Vercel AI Gateway (MCP, 21.12.2026)
- теги: `file-input`, `reasoning`, `tool-use`, `vision`, `web-search`, `implicit-caching`, `structured-output`
- цена (каталог, 21.12.2026): вход **$0.10/1M**, выход **$0.40/1M**, cached input **$0.01/1M**; web search $35/1k (не проверялось)
- **НЕ входит в featured-модели Token Pass** → идёт по AI Gateway credits (free tier — если модель free-eligible) — `01-Reference/provider-cards/vercel.md`

## Что это значит для нас

- единственная модель, объявленная в блоке `vercel` конфига `~/.config/opencode/opencode.jsonc`
  (прописана 21.12 вместе с настройкой Vercel; смоук Ротатора 21.12 — отвечает).
- Token Pass ($5/мес, куплен 21.12) **на неё не распространяется**: пакет даёт 8 других ID
  (`deepseek/deepseek-v4.1-flash-1214`, `zai/glm-5.3-flash` и др.) — см. карточку провайдера.
- Бенч не проводился: в реестре ролей нет, в пуле нет.

## Источники

- `01-Reference/provider-cards/vercel.md` (раздел Token Pass)
- Vercel AI Gateway catalog via MCP (list_ai_gateway_models, 21.12.2026)
