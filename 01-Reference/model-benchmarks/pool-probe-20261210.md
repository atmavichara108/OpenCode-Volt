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

### ALIVE — 8 строк, работают

```text
opencode/deepseek-v4.1-flash-free        ← самая ценная: бесплатная, priority 85
opencode/hy4-flash-free
opencode/mimo-v2.6-flash-free
opencode/seaglass-alpha-free
opencode-go/deepseek-v4.1-flash          ← платная подписка владельца
opencode-go/gpt-6-luna                   ← нужна для решения по пину tree-cop/librarian
nvidia/poolside/laguna-xs-2.1
nvidia/stepfun-ai/step-5-preview
```

Живой каталог `opencode` — 13 моделей, из них 4 в пуле; остальные 9 вне выбора
владельца (добавление — отдельное слово, «пока никого не заменяем»).

### TIMEOUT (6) и ERROR (4) — повтор идёт, вердикта нет

```text
TIMEOUT  nvidia/minimaxai/minimax-m3.1-flash
TIMEOUT  nvidia/moonshotai/kimi-k3.1-pro
TIMEOUT  nvidia/z-ai/glm-5.3-flash
TIMEOUT  amd-radeon/DeepSeek-V4.1-Flash
TIMEOUT  amd-radeon/DeepSeek-V4-Flash
TIMEOUT  amd-radeon/GLM-5.3-Flash
ERROR    amd-radeon/Hy4-flash
ERROR    amd-radeon/MiMo-V2.6-Flash
ERROR    amd-radeon/Qwen4-35B-A3B
ERROR    zai/glm-5.3-flash
```

Важно: эти 10 строк **не снимаются**. Три nvidia-строки совпадают с составом
идущей партии бенча — таймаут там ожидаем (конкуренция за канал), а `zai` минуту
назад показывал `RUNNABLE` по прямому `/models`, значит его `ERROR` — артефакт
параллельной пробы (4 потока), а не смерть модели. Повтор идёт последовательно,
по одной, с полным текстом ошибки.

## Что это меняет

1. Пул 40 включённых строк: **22 давно мёртвые** (55%). Это не «дрейф линейки
   за ночь», а накопленный мусор с прошлых недель.
2. Ни одна из мёртвых не была помечена в пуле — владелец видел их как рабочие.
3. Снятие — через `admission` (`absent` + причина + evidence), не кликом.
4. Живых бесплатных линий четыре, лучшая — `opencode/deepseek-v4.1-flash-free`.
   Это меняет завтрашний порядок бенча: сильная бесплатная идёт раньше платной.

## Следующее

1. Дождаться повтора 10 строк → дописать вердикты.
2. Отдать Ротатору 22 записи `absent` с этой ссылкой как evidence.
3. После обновления `admission` — открыть `pool-UI`: 22 галочки снимаются сами.
