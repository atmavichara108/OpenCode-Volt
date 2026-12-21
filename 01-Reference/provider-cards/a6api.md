---
type: Provider Card
provider: a6api
checked: 2026-12-21
title: a6api — provider card (временный бесплатный GPT по API, daily check-in)
tags: [reference, provider-card, providers, a6api]
---

# a6api — provider card (временный бесплатный GPT по API)

> Заведено по слову владельца 21.12. Ключей и секретов здесь нет.

## Доступ и лимиты

| Поле | Значение |
|---|---|
| кабинет | `https://a6api.cc/#/console/dashboard` (вход через Google/GitHub, карта не нужна) |
| `endpoint` | `https://a6api666.top/v1` (OpenAI-совместимый) |
| транспорт | `openai`; ключ — на странице **Free Tokens** |
| модель | `gpt-6.2-sol` |
| лимит | **100 запросов в день**, акция до весны (слово владельца 21.12) |
| статус | временный, по слову владельца |

## Ежедневная отметка (обязательна — иначе 403)

1. Открой страницу **Free Tokens** в кабинете.
2. Нажми **Check in**, затем ещё раз **Check in**.
3. Потяни слайдер, пока деталь не сядет в вырез.
4. Появится «Today's free models are unlocked» — ключ берётся там же, на Free Tokens.

**Отметка слетает в 19:00 МСК (полночь по Пекину).** После этого ключ отвечает
`403 free_token_checkin_required` — отметиться снова; ключ тот же.

## Где заведено

- `opencode-global/.config/opencode/opencode.jsonc` — блок провайдера `a6api` (baseURL, модель `gpt-6.2-sol`);
- `opencode-global/.config/opencode/providers.json` — профиль `a6` (`a6api/gpt-6.2-sol`);
- `tools/key-rotator/providers.json` — запись `a6api` (endpoint, env `A6API_API_KEY`, notes про check-in).
