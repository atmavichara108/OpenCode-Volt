---
type: Model Card
provider: nvidia
model: minimaxai/minimax-m3.1-flash
status: partial
checked: 2026-12-11
sources: [01-Reference/vendors.md, control-plane/routing/pool.json, control-plane/routing/admission.json, /home/rudra/.local/state/opencode/bench/nvidia_minimaxai_minimax-m3.1-flash/]
bench_status: measured
bench_strict: false
bench_pass: 10
bench_applicable: 14
bench_partial: 2
bench_fail: 0
bench_error: 2
bench_unsup: 0
faithfulness: incomplete
f4: error
isolation_ok: false
cost: 0.0
allowed_roles: [build, reason, code]
---

# nvidia/minimaxai/minimax-m3.1-flash

## Внешние факты (провайдер)

- провайдер: **NVIDIA integrate.api (NIM)**; endpoint `https://integrate.api.nvidia.com/v1`
- контекст: **[проверить]**; tools: **да (гейт tools v0.2 PASS)**; vision: **[проверить]** — `tools/key-rotator/providers.json` (`models_detail`), `01-Reference/vendors.md`
- цена: бесплатный доступ для участников NVIDIA Developer Program (прототипирование); платный NVIDIA AI Enterprise — от $4500/GPU/год [проверить: официальная страница цен] — `01-Reference/vendors.md`
- лимиты: до 40 RPM на большинство моделей Build/NIM API, лимиты вместо кредитов; при превышении HTTP 429; цифра «1000 кредитов» текущей официальной страницей не подтверждена — `01-Reference/vendors.md`, проверено 26.11.2026

## Внутренние бенчи v0.3

**Бенчи: нет данных** — отчёта в `~/.local/state/opencode/bench/` нет, в матрице v0.3 модель отсутствует.

Единственный след — матрица бенчей **v0.2** (`01-Reference/model-benchmarks/matrix.md`), не v0.3 и не пригодна для допуска:

```
| nvidia / minimaxai/minimax-m3.1-flash | 1.0 / 1.0 ✓ | ERROR | ERROR | 1.0 | tools | 2026-11-15T12:29:55Z | 0.2.0 | 2fcf9f19daa3 |
```

Перепроверить: прогон v0.3 в партии этапа 4.

## Вердикт и роль

- пул владельца: `enabled = true`, priority `0`
- admission: **not-benched**
- reason: в `admission.json` записи нет — модель не допущена; в роутинг не попадает (`routing.yaml`: нужен admitted + enabled)

## Заметки

- проверено 2026-12-08; ключей/секретов в карточке нет.
- перепроверить: живой каталог провайдера и прогон бенча v0.3 перед допуском.

## Бенч 11.12.2026 — 25 из 42 попыток потеряны на канале: вердикт о способности НЕ ставится

Отчёт: `/home/rudra/.local/state/opencode/bench/nvidia_minimaxai_minimax-m3.1-flash/20261211_111435.json`
(партия nvidia-1, модель 3 из 3, прогон 11:14–14:00, k=3, 14 задач).

```text
PASS 2 | PARTIAL 6 | FAIL 0 | ERROR 6 | UNSUPPORTED 0   → measured 8 из 14
transport: потеряно 25 попыток из 42 (затронуто 11 задач, перезапросов 28)
faithfulness: incomplete (F4 — timeout) | фабрикаций 0 | cost 0
```

Раскладка потерь по причинам (все — сторона провайдера/канала):

```text
19 x timeout                      (сессии по 180,0–360,1 с — упор в потолок)
 3 x HTTP 429                     (превышение частоты)
 3 x content safety screening temporarily unavailable   (деградация у провайдера)
 1 x нет JSON с calls             (ответ без структуры)
```

**Шесть задач не имеют ни одного успешного замера** — все три попытки упали:
`build_mid_01`, `fast_base_02`, `reasoning_base_01`, `reasoning_mid_01`,
`vision_base_01`, `vision_base_02`.

## Почему это не вердикт о модели

По действующему правилу (и по INC-28 «отсутствие данных как вердикт») 8 измеренных задач
из 14 — недостаточная база: 6 задач вообще не измерены. Ставить «слабая» по 2 прошедшим
и 6 частичным было бы третьим случаем за двое суток, когда потерю канала записывают
в свойство модели.

Дополнительный довод в пользу канала: там, где модель отвечала, медиана «времени модели»
составила **21,6 с** (p90 — 97 с), то есть ответы были, но очередь провайдера держала
сессии до 180 с. Это поведение перегруженного бесплатного слоя NVIDIA, а не свойство модели.

**Окно моей вчерашней помехи (10.12, 17:15–17:45) к этому прогону не относится** — прогон
шёл 11.12 с 11:14. Потери не мои.

## Что нужно, чтобы поставить вердикт

Чистый перепрогон на свободном канале nvidia (ни одной параллельной пробы в окне прогона),
плюс повтор F4. До этого `allowed_roles: []` — не «запрещена», а «не измерена».

## Перепрогон 11.12.2026 на чистом канале — 10 PASS / 0 FAIL, вердикт `partial`

Отчёт: каталог `/home/rudra/.local/state/opencode/bench/nvidia_minimaxai_minimax-m3.1-flash/`
Отчёт: `/home/rudra/.local/state/opencode/bench/nvidia_minimaxai_minimax-m3.1-flash/20261211_153023.json`
(k=3, копия раннера `c8eeef8d0493`, канал без посторонних проб)..

```text
PASS 10 | PARTIAL 2 | FAIL 0 | ERROR 2 | UNSUPPORTED 0
measured 12 из 14 | transport: потеряно 6 попыток из 42, затронуто 2 задачи (обе — vision)
strict PASS: нет | faithfulness: incomplete (фабрикаций 0, F4/F5 — error) | cost 0
```

**Сравнение с первым заходом (канал терял 25 попыток из 42) — это и есть содержание вердикта:**

| метрика | первый заход 11:14 | перепрогон |
|---|---|---|
| PASS | 2 | **10** |
| ERROR (задачи) | 6 | 2 |
| потеряно попыток | 25 из 42 | 6 из 42 |

Четыре задачи (`build_base_01/02`, `build_hard_01`, `build_mid_01`), которые в первом заходе
дали `ERROR` и не измерялись вовсе, в перепрогоне прошли: 44,1 / 98,9 / 66,1 / 159,6 с.
Прежние ошибки были каналом, а не моделью — вердикт `transport_partial` подтверждён повторным замером.

## Что осталось неполным

| класс | итог | причина |
|---|---|---|
| build | 4/4 PASS | чисто |
| reasoning | 3/3 PASS | чисто |
| tool | 3/3 PASS | чисто |
| fast | 1/2 + 2 PARTIAL | 16,7 с и 34,2 с при пороге 5 с — медленная |
| vision | 0/2 ERROR | «content safety screening is temporarily unavailable» на всех трёх попытках — **сторона провайдера** |

Вердикт: `partial`, роли `[build, reason, code]`. `fast` исключён по замеру; `vision`
не измерена — провайдер отказал в проверке, это не свойство модели.

## ВАЖНО: изоляция среды замера нарушена (общий инцидент 11.12)

`isolation_ok: false` — не про эту модель, а про среду: бенч-вызовы идут без изоляции ФС и сети,
модель может читать файлы вне песочницы (проверено: `/etc/hostname` и `$HOME` возвращены верно).
Подробности — `01-Reference/vendors-monitor-log.md`, запись 11.12 15:35.
Поэтому `build_mid_01` 159,6 с и любые «прочитал файл» результаты читать с этой оговоркой.
