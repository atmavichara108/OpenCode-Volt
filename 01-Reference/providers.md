---
type: Reference
title: OpenCode Providers — Провайдеры и бесплатные лимиты
description: "Полный обзор провайдеров OpenCode с бесплатными лимитами. Проверено: 2026-10-07 (+LinaliAPI, AnyModel, JustDoWork updates)"
tags: [opencode, providers, free-tier, models]
timestamp: 2026-12-09
---

# OpenCode Providers — Исследование бесплатных лимитов

> **Источник:** `opencode models` (465 моделей), официальная документация https://opencode.ai/docs/providers, https://opencode.ai/docs/models
> **Дата проверки:** 2026-09-01

## Обзор доступных провайдеров

| Провайдер | ID | Тип | Описание |
|-----------|-----|-----|----------|
| **OpenCode Zen** | `opencode` | Pay-as-you-go | Curated список моделей, протестированных OpenCode. Рекомендуется для новичков. |
| **OpenCode Go** | `opencode-go` | Subscription | Низкозатратная подписка на популярные open coding модели. |
| **OpenRouter** | `openrouter` | Gateway | Доступ к 100+ провайдерам через единый API. Много бесплатных моделей. |
| **Mistral AI** | `mistral` | Direct | Прямой доступ к моделям Mistral (Codestral, Magistral, Ministral). |
| **LinaliAPI** | `linaliapi` | Gateway (custom) | OpenAI/Anthropic-совместимый шлюз (linaliapi.com). Кастомный провайдер: config-блок + ключ в auth.json. Подключён 2026-09-06. |
| **JustDoWork** | `justwoker` | Gateway (custom) | Реферальный провайдер с Claude Opus 4.8. Anthropic-style /messages с x-api-key работает. Баланс $300+ (referral/promotional). |
| **AnyModel** | `anymodel` | Gateway (custom) | OpenAI-compatible шлюз с реферальным оффером 5M токенов за привязку Telegram. Баланс скрыт (estimated). |
| **Apinex** | `apinex` | Gateway (custom) | Free Claude Opus 4.6. Статус: EMPTY — баланс неизвестен. |

---

## Provider cards (канонические операционные записи)

> Provider cards — **источник правды** по текущему состоянию каждого
> провайдера (баланс, статус, модели, probe-свидетельства). Этот раздел даёт
> только ссылки и статус; полные данные не дублируются — смотри карточки.

| Provider ID | Карточка | Статус | Endpoint |
|-------------|----------|--------|----------|
| `linaliapi` | [[01-Reference/provider-cards/linaliapi]] | ⚪ EMPTY | `https://api.linaliapi.com/v1` |
| `justwoker` | [[01-Reference/provider-cards/justwoker]] | 🟡 DEGRADED (non-stream-only) | `https://api.justwoker.icu/v1` |
| `anymodel` | [[01-Reference/provider-cards/anymodel]] | ⚪ EMPTY | `https://anymodel.org/v1` |

Метод приёмки промо/реферальных провайдеров и контракт balance hook:
[[02-Methods/promo-provider-protocol]].

---

## Карточки

> Индекс карточек: провайдеры и модели. Карточка — единственное место, где живут
> операционные данные (статус, лимиты, бенчи, faithfulness, роль). Здесь — только ссылки,
> без дублирования значений.

### Карточки провайдеров (14)

`01-Reference/provider-cards/`

- [ai-furry-vg](provider-cards/ai-furry-vg.md)
- [ai-hdd-sb](provider-cards/ai-hdd-sb.md)
- [amd-radeon](provider-cards/amd-radeon.md)
- [anymodel](provider-cards/anymodel.md)
- [htai91](provider-cards/htai91.md)
- [justwoker](provider-cards/justwoker.md)
- [linaliapi](provider-cards/linaliapi.md)
- [modelhub](provider-cards/modelhub.md)
- [nvidia](provider-cards/nvidia.md)
- [opencode](provider-cards/opencode.md)
- [opencode-go](provider-cards/opencode-go.md)
- [tokenin-my-id](provider-cards/tokenin-my-id.md)
- [vercel](provider-cards/vercel.md)
- [zai](provider-cards/zai.md)

### Карточки моделей (44)

Путь: `01-Reference/model-cards/<провайдер>/<модель>.md`. Количество по провайдерам:

| Провайдер | Моделей | Каталог |
|---|---|---|
| `amd-radeon` — AMD Radeon Cloud Token Factory | 8 | [model-cards/amd-radeon/](model-cards/amd-radeon/) |
| `nvidia` — NVIDIA NIM | 9 | [model-cards/nvidia/](model-cards/nvidia/) |
| `opencode` — OpenCode Zen | 23 | [model-cards/opencode/](model-cards/opencode/) |
| `opencode-go` — OpenCode Go | 3 | [model-cards/opencode-go/](model-cards/opencode-go/) |
| `zai` — Z.AI | 1 | [model-cards/zai/](model-cards/zai/) |

**amd-radeon** (8) — AMD Radeon Cloud Token Factory

- [DeepSeek-V4-Flash](model-cards/amd-radeon/DeepSeek-V4-Flash.md)
- [DeepSeek-V4-Flash-Vision-Exp](model-cards/amd-radeon/DeepSeek-V4-Flash-Vision-Exp.md)
- [DeepSeek-V4.1-Flash](model-cards/amd-radeon/DeepSeek-V4.1-Flash.md)
- [GLM-5.3-Flash](model-cards/amd-radeon/GLM-5.3-Flash.md)
- [Hy4-flash](model-cards/amd-radeon/Hy4-flash.md)
- [MiMo-V2.6-Flash](model-cards/amd-radeon/MiMo-V2.6-Flash.md)
- [Qwen4-35B-A3B](model-cards/amd-radeon/Qwen4-35B-A3B.md)
- [d3](model-cards/amd-radeon/d3.md)

**nvidia** (9) — NVIDIA NIM

- [deepseek-ai/deepseek-v4.1-flash](model-cards/nvidia/deepseek-ai__deepseek-v4.1-flash.md)
- [meta/muse-glimmer-30b](model-cards/nvidia/meta__muse-glimmer-30b.md)
- [minimaxai/minimax-m3.1-flash](model-cards/nvidia/minimaxai__minimax-m3.1-flash.md)
- [moonshotai/kimi-k3](model-cards/nvidia/moonshotai__kimi-k3.md)
- [moonshotai/kimi-k3.1-pro](model-cards/nvidia/moonshotai__kimi-k3.1-pro.md)
- [poolside/laguna-xs-2.1](model-cards/nvidia/poolside__laguna-xs-2.1.md)
- [stepfun-ai/step-5-preview](model-cards/nvidia/stepfun-ai__step-5-preview.md)
- [z-ai/glm-5.3](model-cards/nvidia/z-ai__glm-5.3.md)
- [z-ai/glm-5.3-flash](model-cards/nvidia/z-ai__glm-5.3-flash.md)

**opencode** (23) — OpenCode Zen

- [deepseek-v4-flash-free](model-cards/opencode/deepseek-v4-flash-free.md)
- [deepseek-v4.1-flash-free](model-cards/opencode/deepseek-v4.1-flash-free.md)
- [fledge-alpha-free](model-cards/opencode/fledge-alpha-free.md)
- [flint-40b-free](model-cards/opencode/flint-40b-free.md)
- [glm-5-free](model-cards/opencode/glm-5-free.md)
- [glm-5.3-flash-free](model-cards/opencode/glm-5.3-flash-free.md)
- [hy3-preview-free](model-cards/opencode/hy3-preview-free.md)
- [hy4-flash-free](model-cards/opencode/hy4-flash-free.md)
- [laguna-s-2.1-free](model-cards/opencode/laguna-s-2.1-free.md)
- [ling-3.0-flash-free](model-cards/opencode/ling-3.0-flash-free.md)
- [ling-3.1-flash-free](model-cards/opencode/ling-3.1-flash-free.md)
- [ll-alpha-free](model-cards/opencode/ll-alpha-free.md)
- [longcat-2.5-preview-free](model-cards/opencode/longcat-2.5-preview-free.md)
- [mimo-v2-flash-free](model-cards/opencode/mimo-v2-flash-free.md)
- [mimo-v2-pro-free](model-cards/opencode/mimo-v2-pro-free.md)
- [mimo-v2.6-flash-free](model-cards/opencode/mimo-v2.6-flash-free.md)
- [minimax-m3-free](model-cards/opencode/minimax-m3-free.md)
- [minimax-m3.1-flash-free](model-cards/opencode/minimax-m3.1-flash-free.md)
- [muse-spark-1.3-contributor-free](model-cards/opencode/muse-spark-1.3-contributor-free.md)
- [pulse-alpha-free](model-cards/opencode/pulse-alpha-free.md)
- [qwen4-max-free](model-cards/opencode/qwen4-max-free.md)
- [seaglass-alpha-free](model-cards/opencode/seaglass-alpha-free.md)
- [step-5-preview-free](model-cards/opencode/step-5-preview-free.md)

**opencode-go** (3) — OpenCode Go

- [deepseek-v4.1-flash](model-cards/opencode-go/deepseek-v4.1-flash.md)
- [deepseek-v4.1-flash-free](model-cards/opencode-go/deepseek-v4.1-flash-free.md)
- [gpt-6-luna](model-cards/opencode-go/gpt-6-luna.md)

**zai** (1) — Z.AI

- [glm-5.3-flash](model-cards/zai/glm-5.3-flash.md)

Метод бенча и матрица вердиктов: [model-benchmarks/matrix.md](model-benchmarks/matrix.md);
допуск к роутингу: `control-plane/routing/admission.json`.

## Бесплатные модели по провайдерам

### 1. OpenCode Zen (`opencode/`) — Бесплатные модели

| Модель | Категория | Примечание |
|--------|-----------|------------|
| `opencode/deepseek-v4-flash-free` | Fast/Research | Быстрая, дешёвая — идеальна для research, reviewer, verifier |
| `opencode/ling-3.0-flash-free` | Medium | Сбалансированная бесплатная модель |
| `opencode/nemotron-3-ultra-free` | Strong | Самая сильная из бесплатных Zen — для сложных задач |
| `opencode/nemotron-3.5-lightning-free` | Fast | Молниеносная бесплатная |
| `opencode/mimo-v2.5-free` | Medium | Xiaomi MIMO — неплохая бесплатная |
| `opencode/ling-3.0-flash-fin-free` | Specialized | Финансовая специализация |
| `opencode/muse-spark-1.2-contributor-free` | Medium | Meta Muse Spark contributor edition |

**Доступ:** `/connect` → OpenCode Zen → opencode.ai/auth → API key

---

### 2. OpenCode Go (`opencode-go/`) — Subscription

> **Важно:** OpenCode Go — это **платная подписка**. Бесплатные модели здесь НЕТ. Все модели требуют активной подписки.
> Модели: `gpt-5.6-luna`, `glm-5.2`, `glm-5.3`, `qwen3.7-plus`, `qwen3.8-max`, `kimi-k2.7-code`, `mimo-v2.5-pro`, `deepseek-v4-pro` и др.

**Доступ:** `/connect` → OpenCode Go → opencode.ai/auth → подписка

---

### 3. OpenRouter (`openrouter/`) — Огромный каталог с бесплатными

#### Бесплатные модели (47+ штук с пометкой `:free`):

| Модель | Провайдер | Категория | Примечание |
|--------|-----------|-----------|------------|
| `openrouter/openrouter/free` | OpenRouter | Auto | Автовыбор лучшей бесплатной модели |
| `openrouter/z-ai/glm-5.2:free` | Z.AI | Strong | GLM-5.2 — очень сильная, бесплатная |
| `openrouter/minimax/minimax-m3:free` | MiniMax | Strong | M3 — топовая бесплатная |
| `openrouter/minimax/minimax-m2.7:free` | MiniMax | Strong | M2.7 — сильная бесплатная |
| `openrouter/nvidia/nemotron-3-ultra-550b-a55b:free` | NVIDIA | Strong | Nemotron 3 Ultra — 550B, бесплатная |
| `openrouter/nvidia/nemotron-3-super-120b-a12b:free` | NVIDIA | Strong | Nemotron 3 Super — 120B, бесплатная |
| `openrouter/nvidia/nemotron-3.5-lightning:free` | NVIDIA | Fast | Lightning — молниеносная |
| `openrouter/nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` | NVIDIA | Fast | Nano Omni — reasoning |
| `openrouter/thinkingmachines/inkling:free` | Thinking Machines | Medium | Inkling |
| `openrouter/thinkingmachines/inkling-small:free` | Thinking Machines | Fast | Inkling Small |
| ~~`openrouter/poolside/laguna-s-2.1:free`~~ | ~~Poolside~~ | ~~Strong~~ | ~~RETIRED 2026-09-05: зацикливания, удалена из активной экосистемы~~ |
| ~~`openrouter/poolside/laguna-xs-2.1:free`~~ | ~~Poolside~~ | ~~Medium~~ | ~~RETIRED 2026-09-05: вместе с Laguna S~~ |
| `openrouter/liquid/lfm-2.5-2.6b:free` | Liquid AI | Fast | LFM 2.6B |
| `openrouter/google/gemma-4-26b-a4b-it:free` | Google | Medium | Gemma 4 26B |
| `openrouter/google/gemma-4-31b-it:free` | Google | Medium | Gemma 4 31B |
| `openrouter/inclusionai/ling-3.0-flash-fin:free` | InclusionAI | Specialized | Ling Financial |
| `openrouter/cohere/north-mini-code:free` | Cohere | Fast | North Mini Code |
| `openrouter/dots-studio/dots-3-note-preview:free` | Dots Studio | Specialized | Dots 3 Note |

**Доступ:** `/connect` → OpenRouter → https://openrouter.ai/keys → API key
**Особенность:** Один API ключ даёт доступ ко ВСЕМ моделям OpenRouter (платным и бесплатным)

---

### 4. Mistral AI (`mistral/`) — Платные

Бесплатных моделей у Mistral в OpenCode **нет**. Все модели платные:
- `mistral/codestral-latest` — кодинг
- `mistral/magistral-medium/latest` — reasoning
- `mistral/ministral-3b/8b-latest` — small
- `mistral/mistral-medium/latest` — medium
- `mistral/mistral-large/latest` — large

---

### 5. LinaliAPI (`linaliapi/`) — кастомный шлюз (2026-09-06)

> Подключён вручную как custom provider (в каталоге models.dev отсутствует). Оплата: крипта/карта РФ, без подписки. Бесплатных моделей нет.

- **Endpoint:** `https://api.linaliapi.com/v1` (OpenAI-совместимый; есть и Anthropic-совместимый для Claude Code — без `/v1`)
- **Ключи:** вида `sk-ant-...`, хранятся в `~/.local/share/opencode/auth.json` (запись `linaliapi`)
- **Конфиг:** глобальный `~/.config/opencode/opencode.jsonc` → `provider.linaliapi` (`@ai-sdk/openai-compatible` + `baseURL` + `models`); `apiKey` не хардкодится — подтягивается из auth.json по совпадению ID
- **Важно:** `/connect` сохраняет только ключ в auth.json — без config-блока `provider` провайдер не появится в `/models`
- **Подключено 6 моделей:** `anthropic/claude-opus-5`, `openai/gpt-5.6-sol`, `openai/gpt-5.6-luna`, `google/gemini-3.8-flash`, `z-ai/glm-5.3`, `deepseek/deepseek-v4-pro`
- **Резерв моделей шлюза** (можно добавить в config): claude-sonnet-5/4.6, opus-4.6/4.7/4.8, gpt-5.6-terra/5.5/5.4/5.3-codex/5.1-codex-max, kimi-k3/k2.6, qwen3.8-max/qwen3.7-max/qwen3-coder, glm-5.2/5.1/5, gemini-3.1-pro-preview/3.5-flash/3.7-flash, deepseek-v4-flash

---

### 6. Дополнительные провайдеры с бесплатными лимитами (через OpenRouter)

Эти провайдеры доступны **только через OpenRouter** (не напрямую в OpenCode):

| Провайдер | Бесплатные модели | Примечание |
|-----------|-------------------|------------|
| **NVIDIA** | Nemotron 3 Ultra/Super/Lightning/Nano | Через `openrouter/nvidia/...:free` |
| **Google** | Gemma 4 26B/31B | Через `openrouter/google/...:free` |
| **Z.AI** | GLM-5.2 | Через `openrouter/z-ai/glm-5.2:free` |
| **MiniMax** | M2.7, M3 | Через `openrouter/minimax/...:free` |
| ~~**Poolside**~~ | ~~Laguna S/XS 2.1~~ | ~~RETIRED 2026-09-05: зацикливания, удалена из экосистемы~~ |
| **Liquid AI** | LFM 2.5-2.6B | Через `openrouter/liquid/...:free` |
| **Cohere** | North Mini Code | Через `openrouter/cohere/...:free` |
| **Thinking Machines** | Inkling, Inkling Small | Через `openrouter/thinkingmachines/...:free` |

---

## Резюме: Провайдеры с ИСТИННЫМИ бесплатными лимитами

| Провайдер | Доступ в OpenCode | Бесплатные модели | Качество топовых бесплатных |
|-----------|-------------------|-------------------|----------------------------|
| **OpenCode Zen** | Прямой (`opencode/`) | 7 моделей | `nemotron-3-ultra-free` — сильная |
| **OpenRouter** | Прямой (`openrouter/`) | 47+ моделей | `glm-5.2:free`, `minimax-m3:free`, `nemotron-3-ultra:free` — очень сильные |
| **OpenCode Go** | Прямой (`opencode-go/`) | **НЕТ** | — |
| **Mistral** | Прямой (`mistral/`) | **НЕТ** | — |
| **LinaliAPI** | Custom config (`linaliapi/`) | **НЕТ** | claude-opus-5, gpt-5.6-sol — топовые платные |
| **NVIDIA (build.nvidia.com)** | Через OpenRouter | 4 модели | Nemotron 3 Ultra — топ |
| **Google (Vertex AI)** | Через OpenRouter | 2 модели | Gemma 4 — хорошая |

**Вывод:** Для бесплатных режимов используем **OpenCode Zen** + **OpenRouter**. OpenCode Go и Mistral — только для платных режимов.

---

## Рекомендуемая стратегия 3-х режимов

### Режим 1: **FREE** — Полностью бесплатный
> Никаких денег, только бесплатные лимиты

| Роль | Модель | Провайдер | Обоснование |
|------|--------|-----------|-------------|
| **Primary / Координация** | `opencode/nemotron-3-ultra-free` | Zen | Сильнейшая бесплатная Zen |
| **Research / Навигация** | `opencode/deepseek-v4-flash-free` | Zen | Быстрая, дешёвая, отличная для поиска |
| **Build / Реализация** | `openrouter/minimax-m3:free` | OpenRouter | Топ бесплатная для кода |
| **Review / Verifier** | `opencode/ling-3.0-flash-free` | Zen | Дешёвая, детерминированная |
| **Fallback** | `openrouter/openrouter/free` | OpenRouter | Автовыбор лучшей доступной |

---

### Режим 2: **MEDIUM** — Сильные + Бесплатные (баланс цена/качество)
> Используем GPT-5.6 Luna (сильная и дешёвая) + бесплатные для рутины

| Роль | Модель | Провайдер | Обоснование |
|------|--------|-----------|-------------|
| **Primary / Координация** | `opencode-go/gpt-5.6-luna` | Go | **Сильная и дешёвая** — основная рабочая лошадка |
| **Complex Planning** | `opencode-go/gpt-5.6-luna` | Go | Для сложной декомпозиции |
| **Build / Реализация** | `opencode-go/gpt-5.6-luna` | Go | 79%+ SWE-bench, отличный tool-calling |
| **Research / Навигация** | `opencode/deepseek-v4-flash-free` | Zen | Бесплатная, быстрая |
| **Review** | `opencode/ling-3.0-flash-free` | Zen | Бесплатная, детерминированная |
| **Verifier** | `opencode/deepseek-v4-flash-free` | Zen | Дешёвая проверка |
| **Fallback (дорогой)** | `opencode/claude-sonnet-4-6` | Zen | Резерв на случай ошибок Luna |

---

### Режим 3: **PREMIUM** — Топовые модели (на будущее)
> Когда будет бюджет на лучшие модели

| Роль | Модель | Провайдер | Обоснование |
|------|--------|-----------|-------------|
| **Primary / Координация** | `opencode/claude-opus-4-6` или `opencode/claude-opus-5` | Zen | Лучшая координация/планирование |
| **Complex Planning** | `opencode/claude-opus-5` | Zen | Максимальное качество декомпозиции |
| **Build / Реализация** | `opencode/claude-sonnet-4-6` | Zen | 79.6% SWE-bench, стандарт исполнителя |
| **Code Review** | `opencode/gpt-5.3-codex` | Zen | Самый дотошный на баги/безопасность |
| **Research** | `opencode/gemini-3.7-flash` | Zen | Огромный контекст, быстрая |
| **Verifier** | `opencode/claude-sonnet-4-6` | Zen | Качественная верификация |
| **Fallback** | `opencode/claude-opus-4-6` | Zen | Максимальная надёжность |

---

## Конфигурация переключения режимов

### Вариант А: Через `opencode.json` с `provider` overrides

```json
{
  "$schema": "https://opencode.ai/config.json",
  "model": "opencode/nemotron-3-ultra-free",
  "provider": {
    "opencode": {
      "models": {
        "nemotron-3-ultra-free": {},
        "deepseek-v4-flash-free": {},
        "ling-3.0-flash-free": {}
      }
    },
    "openrouter": {
      "models": {
        "minimax-m3:free": {},
        "glm-5.2:free": {},
        "nemotron-3-ultra-550b-a55b:free": {}
      }
    }
  }
}
```

### Вариант Б: Переменные окружения + скрипт переключения

Создать скрипт `switch-mode.sh`:
```bash
#!/bin/bash
# Usage: ./switch-mode.sh free|medium|premium

MODE=$1
case $MODE in
  free)
    export OPENCODE_MODEL="opencode/nemotron-3-ultra-free"
    export OPENCODE_SMALL_MODEL="opencode/deepseek-v4-flash-free"
    ;;
  medium)
    export OPENCODE_MODEL="opencode-go/gpt-5.6-luna"
    export OPENCODE_SMALL_MODEL="opencode/deepseek-v4-flash-free"
    ;;
  premium)
    export OPENCODE_MODEL="opencode/claude-opus-5"
    export OPENCODE_SMALL_MODEL="opencode/gemini-3.7-flash"
    ;;
esac
opencode
```

### Вариант В: Конфиг с `model` variants (рекомендуемый)

```json
{
  "$schema": "https://opencode.ai/config.json",
  "model": "opencode/gpt-5.6-luna",
  "provider": {
    "opencode": {
      "models": {
        "gpt-5.6-luna": {
          "variants": {
            "free": { "model": "opencode/nemotron-3-ultra-free" },
            "medium": { "model": "opencode-go/gpt-5.6-luna" },
            "premium": { "model": "opencode/claude-opus-5" }
          }
        }
      }
    }
  }
}
```

> **Примечание:** OpenCode поддерживает `variant_cycle` keybind для быстрого переключения вариантов.

---

## Команды для настройки

```bash
# Подключить OpenCode Zen (pay-as-you-go)
/connect
# Выбрать OpenCode Zen → авторизация на opencode.ai/auth

# Подключить OpenRouter
/connect
# Выбрать OpenRouter → API key с openrouter.ai/keys

# Подключить OpenCode Go (subscription)
/connect
# Выбрать OpenCode Go → подписка на opencode.ai/auth

# Посмотреть все доступные модели
/models

# Переключить вариант модели (если настроены variants)
# Keybind: variant_cycle
```

---

## Связанные документы

- [[02-Methods/model-routing]] — Политика выбора модели под роль
- [[02-Methods/capability-routing]] — Capability-based routing (ортогонально model-routing)
- [[02-Methods/promo-provider-protocol]] — приёмка промо/реферальных провайдеров
- [[01-Reference/provider-cards/linaliapi]] · [[01-Reference/provider-cards/justwoker]] — provider cards
- [[04-Memory/facts.md]] — Реестр фактов (историческая запись о временном переводе на Zen)
- [[TASKS]] — T-048, T-049 (возврат Zen/Go, профили моделей под провайдера)