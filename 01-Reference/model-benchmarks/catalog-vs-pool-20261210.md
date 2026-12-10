---
type: Reference
title: Сверка пула владельца с живым каталогом (10.12.2026)
description: Какие id пула исчезли из каталога провайдеров, какие живые модели в пул не попали; метод и числа.
timestamp: 2026-12-10
ssot: false
sources:
  - control-plane/routing/pool.json
  - "opencode --standalone models (10.12.2026, 96 id по 5 провайдерам)"
  - ~/.local/state/opencode/bench/caps-cache.json
  - 01-Reference/vendors.md
---

# Пул владельца против живого каталога — 10.12.2026

## Метод

```
opencode --standalone models | sed 's/ .*//' | sort     # 96 id, 5 провайдеров
```

Сверка с `control-plane/routing/pool.json` (составлен владельцем 08.12.2026 из снимка каталога того дня). Пересечение — пострóчное, по полному `провайдер/модель`.

## Числа

| | значение |
|---|---|
| включено в пуле | 41 |
| из них есть в живом каталоге | 18 |
| мёртвых id (каталог не отдаёт) | **23** |
| живых id вне пула | **77** |
| живой каталог целиком | 96 (nvidia 17, opencode 13, opencode-go 33, zai 24, amd-radeon 9) |

Мёртвые по провайдерам: opencode 19, opencode-go 1, nvidia 3.
Живые вне пула: opencode-go 31, zai 23, nvidia 12, opencode 9, amd-radeon 2.

## Мёртвые id (включены в пуле, каталог их не знает)

- **opencode (19):** deepseek-v4-flash-free, fledge-alpha-free, flint-40b-free, glm-5-free, glm-5.3-flash-free, hy3-preview-free, laguna-s-2.1-free, ling-3.0-flash-free, ling-3.1-flash-free, ll-alpha-free, longcat-2.5-preview-free, mimo-v2-flash-free, mimo-v2-pro-free, minimax-m3-free, minimax-m3.1-flash-free, muse-spark-1.3-contributor-free, pulse-alpha-free, qwen4-max-free, step-5-preview-free.
- **opencode-go (1):** deepseek-v4.1-flash-free.
- **nvidia (3):** deepseek-v4.1-flash, kimi-k3, glm-5.3.

Живые id провайдера opencode сейчас другие: big-pickle, deepseek-v4.1-flash-free, flint-v1.1-free, hy4-flash-free, iceman-free, mimo-v2.6-flash-free, muse-ember-1.1-free, nemotron-3.5-lightning-free, nemotron-3.5-super-vl-free, seaglass-alpha-free, subq-savant-1.4-free, tidepool-alpha-free, tinsel-alpha-free. Похоже на ротацию линейки, а не на сбой: часть имён переехала в другие варианты.

## Что из этого следует для работы

1. **Партия бенча заказывается только по живому каталогу на текущий день.** Пул владельца — это выбор владельца, а не подтверждение существования модели. Цена ошибки: 10.12 заказал прогон по двум мёртвым id (nvidia deepseek-v4.1-flash и glm-5.3), ИЦ поймал до запуска.
2. **Из 32 «без бенча» реально измеримы 9:** hy4-flash-free, mimo-v2.6-flash-free, seaglass-alpha-free (opencode), gpt-6-luna (opencode-go), minimax-m3.1-flash, kimi-k3.1-pro, step-5-preview, glm-5.3-flash (nvidia), glm-5.3-flash (zai). Остальные 23 дали бы `ABSENT`.
3. **Мёртвые 23 — на снятие галочек** через pool-UI с причиной «нет в живом каталоге (10.12)»; решение владельца, исполнение — pool-UI.
4. **Живые 77 вне пула** — не добавляются самовольно; владельцу нужна сводка, если он захочет расширить выбор.
5. Сверку повторять раз в сутки: одна команда, ловит дрейф до того, как он станет провалившимся прогоном.
