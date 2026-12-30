---
type: Provider Card
title: a6api — provider card (временный бесплатный GPT по API, daily check-in)
description: "Операционная карточка провайдера a6api: временный бесплатный доступ, gpt-6.2-sol, 100 запросов/день, ежедневный Check-in (слетает 19:00 МСК). Ключей API здесь нет."
tags: [reference, provider-card, providers, a6api]
timestamp: 2026-12-21
checked: 2026-12-21
---

# a6api — provider card

> Каноническая операционная запись по провайдеру. Ключей API здесь нет.

## Сводка 2026-12-21

### Доступ и лимиты

- endpoint: `https://a6api666.top/v1` (OpenAI-совместимый), base URL из кабинета a6api.cc;
  ключ: env `A6API_API_KEY` (реестр `~/dotfiles/tools/provider-keys/registry.json`, secret_file `a6api.key`).
- **временный бесплатный провайдер** — слово владельца 21.12: `gpt-6.2-sol`, **100 запросов/день**.
- **ежедневный Check-in**: без Check in на странице Free Tokens (в кабинете) ключ отвечает
  `403 free_token_checkin_required`; **слетает в 19:00 МСК** — слово владельца 21.12.
- профиль opencode: `a6` → `a6api/gpt-6.2-sol` (`~/.config/opencode/providers.json`).
- в `tools/key-rotator/providers.json` записи нет; в `control-plane/model-catalog.json` — модель
  `gpt-6.2-sol` без цены.

### Модели

| модель | tools | reasoning | vision | примечание |
|---|---|---|---|---|
| `gpt-6.2-sol` | да | да | нет | единственная в конфиге; bench не проводился |

### Статус

**Временный** (не опорный): 100 запросов/день и ручной Check-in; при исчерпании — просто пауза до
следующего дня. Подменять им основные профили нельзя.

### Источники

- `~/.config/opencode/opencode.jsonc` (блок `a6api`)
- `~/.config/opencode/providers.json` (профиль `a6`)
- `~/dotfiles/tools/provider-keys/registry.json`
- слово владельца 21.12 (письмо Ротатора `8b0fc0db5392`)
