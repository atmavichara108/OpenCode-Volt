---
type: Reference
title: Проба пула 10.12.2026 — 40 включённых строк, вердикт по каждой
description: Прямая проба каждой включённой строки пула владельца с обходом ротатора. Основание — слово владельца «убирай галочку, чтобы я руками не пекал».
timestamp: 2026-12-10
---
# Проба пула 10.12.2026

## Зачем

Слово владельца (basis: quoted): «Пока никого не заменяем, оставляем рабочие из
тех, которых я выбрал… **Убирай галочку, чтобы я руками не пекал**».

Пул врал: часть включённых строк не отвечает никогда. Проверка снятия через
`pool-UI` требует клика владельца — но у `pool-UI` есть автоматический путь:
он сам снимает галочку для строк, у которых в `admission.json` стоит
`status: absent` или `blocked` (функция `model_auto_off()`, строки 177–235
`tools/key-rotator/pool-ui.py`), а также для предупреждений
`model_absent:` / `model_blocked:` в `control-plane/telemetry/provider-health.jsonl`.
Значит владельцу кликать не нужно: нужны вердикты с evidence, а галочка снимется
сама при следующем открытии пула.

## Как мерили

Команда на каждую строку (обход ротатора обязателен, иначе измеряем не ту модель):

```text
ROTATOR_DISABLED=1 opencode run --standalone -m <provider>/<model> --format json "reply exactly: OK"
```

Классификация:

- `NO-ROUTE` — `Model unavailable` / `provider.no-route`: строки нет в живом каталоге провайдера;
- `ALIVE` — модель ответила `OK`;
- `TIMEOUT` — 60 с без ответа: **не вердикт**, требуется повтор (правило «таймаут ≠ способность»);
- `ERROR` — грубая эвристика по тексту вывода: **не вердикт**, требуется повтор с полным текстом ошибки.

## Итог первого прохода (40 строк)

```text
NO-ROUTE  22
ALIVE      8
TIMEOUT    6
ERROR      4
```

### NO-ROUTE — 22 строки, вердикт `absent`

Вердикт обоснован для этого класса провайдеров: у `opencode` и `opencode-go`
живой каталог (`opencode --standalone models`) **и есть таблица маршрутов** —
отдельного `/models` у шлюза нет, поэтому отсутствие в каталоге плюс
`Model unavailable` на прямой пробе и есть доказательство «строки нет».
У `nvidia` доказательство сильнее: прямой `/models` даёт 33 модели, этих id в нём нет.

`opencode` (19):

```text
deepseek-v4-flash-free        fledge-alpha-free             flint-40b-free
glm-5-free                    glm-5.3-flash-free            hy3-preview-free
laguna-s-2.1-free             ling-3.0-flash-free           ling-3.1-flash-free
ll-alpha-free                 longcat-2.5-preview-free      mimo-v2-flash-free
mimo-v2-pro-free              minimax-m3-free               minimax-m3.1-flash-free
muse-spark-1.3-contributor-free   pulse-alpha-free          qwen4-max-free
step-5-preview-free
```

`opencode-go` (1): `deepseek-v4.1-flash-free`

`nvidia` (2): `moonshotai/kimi-k3`, `z-ai/glm-5.3`

### ALIVE — 9 строк, работают (8 в первом проходе + 1 после повтора)

```text
opencode/deepseek-v4.1-flash-free        ← самая ценная: бесплатная, priority 85
opencode/hy4-flash-free
opencode/mimo-v2.6-flash-free
opencode/seaglass-alpha-free
opencode-go/deepseek-v4.1-flash          ← платная подписка владельца
opencode-go/gpt-6-luna                   ← нужна для решения по пину tree-cop/librarian
nvidia/poolside/laguna-xs-2.1
nvidia/stepfun-ai/step-5-preview
nvidia/minimaxai/minimax-m3.1-flash   ← после повтора: первый таймаут был конкуренцией
```

Живой каталог `opencode` — 13 моделей, из них 4 в пуле; остальные 9 вне выбора
владельца (добавление — отдельное слово, «пока никого не заменяем»).

### Повтор 10 строк — вердикты получены (17:20–17:45)

```text
ALIVE     nvidia/minimaxai/minimax-m3.1-flash   ← таймаут был конкуренцией за канал
QUOTA     amd-radeon/DeepSeek-V4.1-Flash        ┐
QUOTA     amd-radeon/DeepSeek-V4-Flash          │ суточный лимит 1 pt исчерпан,
QUOTA     amd-radeon/GLM-5.3-Flash              │ сброс 2026-12-10 16:00 UTC (19:00 МСК)
QUOTA     amd-radeon/Hy4-flash                  │
QUOTA     amd-radeon/MiMo-V2.6-Flash            │
QUOTA     amd-radeon/Qwen4-35B-A3B              ┘
OVERLOAD  nvidia/moonshotai/kimi-k3.1-pro       ← HTTP 429 «Service temporarily overloaded»
TIMEOUT   nvidia/z-ai/glm-5.3-flash             ← два таймаута подряд = transport_partial
BLOCKED   zai/glm-5.3-flash                     ← «Insufficient balance or no resource package»
```

Точные тексты провайдеров (не пересказ):

```text
amd-radeon  → {"type":"provider.quota","message":"Daily usage limit exceeded: at most 1 pt per day
              (Beijing time) for this key. It resets at 2026-12-10 16:00 UTC (2026-12-11 00:00 UTC+8).",
              "status":429,"retryAfterMs":5469000}
nvidia      → Provider request failed with HTTP 429: Service temporarily overloaded
zai         → Insufficient balance or no resource package. Please recharge.
```

**Ни одна из этих десяти строк не снимается.** Причины у них внешние (квота
канала, перегрузка, отсутствие баланса), а не «модели нет».

### ОТДЕЛЬНО: zai — не резерв. Мой прошлый вывод снят

`zai/glm-5.3-flash` даёт **список моделей** по `/models` (HTTP 200, 13 моделей)
и одновременно **отказывает в выводе**: `Insufficient balance or no resource package`.
Список моделей у z.ai отдаётся бесплатно и без расхода баланса — значит `/models`
у этого провайдера **не доказывает работоспособность**.

Моё утверждение «zai — готовый резерв с 18 моделями и живым ключом», сказанное
ИЦ и Ротатору дважды, **снимаю**: ключ живой, баланса нет, моделей для работы нет.
Вердикт по `zai/glm-5.3-flash` в пуле — `blocked` (причина: нет баланса), а не
`absent` и не «резерв».

Правило, которое из этого следует: **проба «модель работает» — это успешный
вывод, а не список моделей.** `/models` отвечает и без прав на вывод.

## Что это меняет

1. Пул 40 включённых строк: **22 давно мёртвые** (55%). Это не «дрейф линейки
   за ночь», а накопленный мусор с прошлых недель.
2. Ни одна из мёртвых не была помечена в пуле — владелец видел их как рабочие.
3. Снятие — через `admission` (`absent` + причина + evidence), не кликом.
4. Живых бесплатных линий четыре, лучшая — `opencode/deepseek-v4.1-flash-free`.
   Это меняет завтрашний порядок бенча: сильная бесплатная идёт раньше платной.

## Следующее

1. Отдать Ротатору 22 записи `absent` и 1 `blocked` (zai) — галочки снимутся сами.
2. Шесть amd-строк — повтор пробы после 19:00 МСК (сброс суточной квоты).
3. `nvidia/z-ai/glm-5.3-flash` — третий прогон завтра; два таймаута уже есть,
   вердикт `transport_partial`, снятию не подлежит.
