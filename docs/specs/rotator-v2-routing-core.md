---
type: Execution Spec
kind: task
title: Ротатор моделей v2 — подстановка моделей по задачам внутри OpenCode (вариант A)
status: draft (на слово владельца от 03.12.2026)
project: uas-special-rotator
spec-home: /home/rudra/Projects/OpenCode-Vault/docs/specs/
scope: vault (таблица маршрутизации, допуск, телеметрия, probe/watch) + dotfiles (плагин OpenCode, пины 36 агентов)
date: 2026-12-03
owner: keymaster (Ротация моделей, ses_e5455a2f2ffe6b9EqBT1aziN2A)
related: Р-Д-047, Р-Д-048, Р-Д-052, Р-Д-067, docs/specs/newapi-gateway-layer.md, docs/specs/newapi-rototar-rollout.md, docs/org/chain-admission.md
---

# Ротатор моделей v2 — ротатор сам подставляет модели по задачам

## 0. Слово владельца (basis: quoted)

> «ньюапи шлюз оказался котом в мешке, при чём паршивым - агенты постоянно глючат и тупят на нём, так что я переключил тебя с ньюапи на нвидиа. жду от тебя пересмотр концепции нашего шлюза-ротатора - посмотри опять как он работает и составь чёткий план что исправить чтобы работало как следует. как следует значит ротатор сам подставляет нужные модели по задачи полностью избавляя меня от ручного переключения - а это множественная работа с инструкциями, контекстом, памятью, возможно при участии модели классификатора. мы больше месяца работали над ньюапи ротатором и в итоге получем множественные глюки от него. нужно пересмотреть весь концепт и реализацию и исправить или вовсе отказаться от него и рассмотреть другие инструменты автоматизации работы с подстановкой моделей для агентов. работай через скилл goal что бы ни где не запутаться и не забыть что ты делаешь и не упустить важных деталей. если нужно подключай подходящие ведомства. подтверди как понял»

Выбор варианта (03.12.2026, ответ владельца): **A — ротатор живёт внутри OpenCode**, шлюз newapi выводится из роли рабочего транспорта.

## 1. Диагноз (факты на диске, 02–03.12.2026)

| Факт | Источник |
|---|---|
| 36 агентов: 25 на `newapi/free-general`, 10 на `newapi/free-code`, 1 (verifier) на `nvidia/poolside/laguna-xs-2.1` | `~/.config/opencode/agent/*.md` (frontmatter `model:`) |
| Алиас шлюза — не модель, а набор каналов: `free-general` отдаёт `super-vl` (приоритет 90), `free-code` — `vercel qwen3-coder` (62) | `~/.local/share/newapi/one-api.db`, таблица `channels`/`abilities` |
| Реальная модель за алиасом меняется от запроса к запросу; апстрим отдаёт собственное имя (`private/nvidia/nemotron-3.5-super-120b-a12b` вместо запрошенного `nvidia/nemotron-3.5-super-vl-120b-a12b`) | `~/.local/share/newapi/logs/oneapi-*.log`, поля `upstream_model_name`/`returned_model` |
| Живой детект правдоподобного вывода ловит фабрикацию на обоих алиасах; шлюз помечен DEGRADED | `control-plane/telemetry/provider-health.jsonl`, запись 2026-12-02T18:35:36Z: `plausible_path_fabrication:free-code:...`, `plausible_content_mismatch:free-general:...` |
| Шлюз — закрытая программа: админ-API не работает (307 + потеря body), каналы правятся только прямой записью в SQLite | `tools/key-rotator/README.md`, `tools/key-rotator/newapi_sync.py` |
| Прямые провайдеры живы и богаты: openrouter 433 модели, vercel 526, modelhub 159, opencode-go 79, nvidia 30, zai 13, amd-radeon 15, mistral 51, tokenin-my-id 86 | `control-plane/telemetry/provider-health.jsonl`, срез 2026-12-02T18:34Z |
| Бенч-база на диске: 43 отчёта, гейты tools/build/reasoning/fast | `01-Reference/model-benchmarks/*.json` |
| OpenCode v2.4.3 умеет менять модель на каждый запрос в пределах провайдера, переключать провайдера сессии и вызывать модель без сессии | официальные V2-доки (раздел «Model resolve») + строки `experimental.model.resolve` в бинарнике `~/.opencode/bin/opencode` |

**Вывод:** «глюки и тупость» — не баг шлюза, а следствие того, что алиас скрывает модель. Пул из 12–14 разнородных free-каналов отдаёт разное качество от запроса к запросу, и в цепочке есть канал с доказанной фабрикацией. Починить это перестановкой приоритетов нельзя: причина — отсутствие идентичности модели.

## 2. Целевая архитектура

```
запрос владельца / субагента
        │
        ├─ prompt-hook (плагин, admission)      ← здесь решается провайдер
        │    роль агента → базовый класс задачи
        │    (уточнение классификатором — только для неоднозначных ролей)
        │    → switchModel(provider, model)     ← провайдер выбран один раз
        │
        ├─ experimental.model.resolve (плагин)  ← каждый запрос
        │    sticky на сессию; kind=compaction/title → дешёвая модель
        │    (в том же провайдере — иначе хук не сможет сменить провайдер)
        │
        ├─ retry-hook (плагин)                  ← failover
        │    ошибка провайдера → switchModel на резерв → retry
        │
        └─ switch-journal.jsonl (плагин, единственный писатель) ← кто, куда, почему
```

Источники правды (все в волте, machine-readable):

| Источник | Что даёт | Писатель |
|---|---|---|
| `control-plane/routing/routing.yaml` | роли агентов, классы задач, кандидаты, приоритеты, пороги | humans (ротатор) |
| `control-plane/routing/admission.json` | допуск конкретной пары провайдер+модель: admitted / probation / blocked + причина | `tools/key-rotator/watch.py` |
| `control-plane/telemetry/provider-health.jsonl` | живость провайдера (ACTIVE/DEGRADED/BLOCKED/ERROR), латентность | `tools/key-rotator/probe.py` |
| `01-Reference/model-benchmarks/*.json` | качество (гейты tools/build/reasoning/fast) | бенч-раны |
| `control-plane/telemetry/switch-journal.jsonl` | каждое переключение: кто, с какой модели на какую, почему | плагин (единственный писатель) |

NewAPI после внедрения: **песочница** (эксперименты с каналами, бенч через шлюз). Агенты через него не ходят.

## 3. Артефакты и где живут

### Часть A — волт (`/home/rudra/Projects/OpenCode-Vault`), зона ротатора

| Файл | Действие | Назначение |
|---|---|---|
| `control-plane/routing/routing.yaml` | новый | SSOT маршрутизации: роли → классы → кандидаты |
| `control-plane/routing/admission.json` | новый | допуск/отзыв конкретных моделей (по детектору фабрикаций) |
| `tools/key-rotator/probe.py` | правка | модельные пробы (пара провайдера + модель), а не только провайдерные |
| `tools/key-rotator/watch.py` | правка | проба правдоподобия по конкретным моделям; вердикт допуска |
| `tools/key-rotator/rotate.py` | вывод из работы | старый failover-слой, конфликтующий с newapi и плагином; writer switch-journal освобождается плагину |
| `tools/key-rotator/rotation.json` | заморозка | старый формат ролей (Iter-1), заменяется `routing.yaml` |
| `control-plane/telemetry/switch-journal.jsonl` | формат | поля расширяются: `class`, `role`, `reason`, `source` |
| `docs/org/chain-admission.md` | правка | строки допуска теперь по парам провайдер+модель, а не по алиасам |
| `docs/specs/rotator-v2-routing-core.md` | этот файл | спека части A |

### Часть B — dotfiles (`/home/rudra/dotfiles`), зона dotfiles-линии

| Файл | Действие | Назначение |
|---|---|---|
| `~/.config/opencode/plugins/rotator-router.ts` | новый | плагин роутера (хуки ниже) |
| `~/.config/opencode/agent/*.md` — **35 файлов на алиасах** (проверено на диске 03.12: в слое 38 файлов, 35 с `model: newapi/*`; каталог `~/.config/opencode/agent` — симлинк на `~/dotfiles/opencode-global/.config/opencode/agent/`, то есть это **один физический слой**, 72 отдельных файлов нет) | правка `model:` | пин агента = **конкретная** бенч-PASS модель его роли (никаких алиасов) |
| `~/.config/opencode/opencode.jsonc` | правка | регистрация плагина; ключи провайдеров — как есть, наружу не уходят |
| `~/dotfiles/docs/specs/rotator-v2-plugin-and-pins.md` | новый | спека части B (пишет dotfiles-линия; контракт — §6–7 настоящей спеки) |

## 4. Таблица маршрутизации (`routing.yaml`)

Формат (YAML; секретов нет — только идентификаторы моделей):

```yaml
version: 2
default:
  role: general
  class: general
classes:
  code:     { bench_gates: [tools, build],          timeout_ms: 60000 }
  build:    { bench_gates: [tools, build],          timeout_ms: 60000 }
  reason:   { bench_gates: [tools, reasoning],      timeout_ms: 90000 }
  fast:     { bench_gates: [tools, fast],           timeout_ms: 20000 }
  vision:   { bench_gates: [tools, build, reasoning], attachment: true }
  verify:   { bench_gates: [tools, build, reasoning], strict_disk_check: true }
agent_roles:
  keymaster: general
  foreman: code
  verifier: verify
  reviewer: review
  ...
candidates:
  general:
    - { provider: nvidia,      model: nvidia/nemotron-3.5-super-vl-120b-a12b, priority: 10 }
    - { provider: openrouter,  model: nvidia/nemotron-3-ultra-550b-a55b:free,  priority: 20 }
  code:
    - { provider: openrouter,  model: cohere/north-mini-code:free,              priority: 10 }
    - { provider: nvidia,      model: nvidia/nemotron-3-ultra-550b-a55b,         priority: 20 }
  fast:
    - { provider: openrouter,  model: baidu/ernie-5.5-flash-preview:free,        priority: 10 }
classifier:
  enabled: true
  model: { provider: openrouter, model: baidu/ernie-5.5-flash-preview:free }
  roles_requiring_classifier: [general]
```

### Кандидаты: только модели с бенч-PASS (факт из `01-Reference/model-benchmarks/`)

| Провайдер | Модель | tools | build | reasoning | fast | Роль |
|---|---|---|---|---|---|---|
| nvidia | `nvidia/nemotron-3.5-super-vl-120b-a12b` | 1.0 | 1.0 | 1.0 | 1.0 | general, vision |
| nvidia | `poolside/laguna-xs-2.1` | 1.0 | 1.0 | 0.75 | 1.0 | verify (допущена по Р-Д-048) |
| nvidia | `nvidia/nemotron-3-ultra-550b-a55b` | 1.0 | 1.0 | 0.75 | 1.0 | general, code |
| openrouter | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1.0 | 1.0 | 1.0 | 1.0 | general, code (резерв, другой провайдер) |
| openrouter | `cohere/north-mini-code:free` | 1.0 | 1.0 | 1.0 | 1.0 | code |
| openrouter | `baidu/ernie-5.5-flash-preview:free` | 1.0 | 0.8 | 1.0 | 1.0 | fast, classify |
| openrouter | `dots-studio/dots-3-note-preview:free` | 1.0 | 1.0 | 0.75 | 1.0 | fast |
| amd-radeon | `DeepSeek-V4-Flash` | 1.0 | 1.0 | 0.75 | 1.0 | code (резерв) |
| vercel | `recursive/flint-v1.0` | 1.0 | 1.0 | ERROR | 1.0 | build |
| vercel | `alibaba/qwen3-coder-30b-a3b` | 1.0 | 1.0 | — | — | code |
| nvidia | `meta/muse-glimmer-30b` | 1.0 | 0.8 | TRUNCATED | 1.0 | fast (дешёвые/рутинные) |
| nvidia | `stepfun-ai/step-5-preview` | 1.0 | — | — | — | fallback |

Не берутся: весь free-пул `opencode-go` (бенч ERROR, квота исчерпана по Р-Д-050), `vercel/deepseek-v4-flash`, `nvidia/google/gemma-3-4b-it`, `amd-radeon/Qwen3.8-Flash-Next` (ERROR во всех гейтах), любые модели без бенч-отчёта.

## 5. Алгоритм выбора (детерминированный)

1. **Роль** — из `agent_roles` (таблица), иначе `default.role`.
2. **Класс задачи** — базовый класс роли; уточняется классификатором **только** для ролей из `roles_requiring_classifier` и только когда эвристика неоднозначна. Ответ классификатора — короткий JSON; не разобрался → берётся базовый класс (деградация без сбоя).
3. **Фильтр допуска** — из кандидатов класса выпадают: `admission: blocked` (доказанная фабрикация), провайдер не `ACTIVE` (порог: `DEGRADED` — только если нет `ACTIVE` кандидата), бенч-гейт класса не `OK`.
4. **Sticky** — выбранная пара «провайдер+модель» закрепляется за сессией (кэш плагина). Смена — только при: отзыве допуска, ошибке провайдера, изменении класса задачи, ручной команде владельца.
5. **Выбор** — первый кандидат по `priority` после фильтра.
6. **Журнал** — строка в `switch-journal.jsonl`: `ts`, `session_id`, `agent`, `class`, `role`, `from_provider`, `from_model`, `to_provider`, `to_model`, `reason` (`role` / `classifier` / `failover` / `admission_revoked` / `manual`), `source: "rotator-plugin"`, `redacted: true`.

## 6. Контракт плагина (часть B)

Файл: `~/.config/opencode/plugins/rotator-router.ts`. API — официальный OpenCode V2 (`@opencode/plugin`; установленный локально `@opencode-ai/plugin@1.18.5` — v1-типы, для v2-хуков не применимы).

| Хук | Что делает | Ограничение API |
|---|---|---|
| `ctx.session.hook("prompt")` | определить класс → `ctx.session.switchModel({sessionID, model:{providerID,id}})` | хук срабатывает при допуске промпта; резолв модели — после admission, поэтому переключение провайдера здесь допустимо |
| `ctx.session.hook("experimental.model.resolve")` | для `kind=primary` — закрепить sticky-выбор; для `kind=compaction`/`title` — дешёвая модель **того же провайдера** | смена модели только внутри провайдера; модель другого провайдера → unavailable |
| `ctx.session.hook("retry")` | при ошибке провайдера: `switchModel` на резерв + `decision = {retry:true, delay:0}` | решение о ретрае меняется до планирования |
| `ctx.session.hook("http.response")` | наблюдение: 429/5xx → пометить провайдера деградировавшимся в кэше (быстрый следующий выбор) | тело ответа — one-shot поток, читать осторожно |
| `ctx.experimental.generate.text({model, prompt})` | классификатор: короткий JSON «класс» | вызов без сессии и без инструментов |

Правила безопасности и деградации:

- Ключи провайдеров плагин не читает и наружу не пишет; в журнал идут только мета (`provider`, `model`, `ids`, `статусы`).
- Таблица недоступна/бита → **агент остаётся на своём пине** (пин = конкретная бенч-PASS модель), ошибок пользователю не показываем.
- Классификатор не ответил/не разобрался → базовый класс роли.
- Все решения детерминированы и воспроизводимы по таблице (одна строка журнала = одно решение).

## 7. Перепины агентов (35 файлов на алиасах)

Правило: **пин агента = конкретная модель его роли** (никогда алиас). Объём на диске (проверено 03.12.2026):

- глобальный слой `~/.config/opencode/agent/` — 38 файлов, из них **35 на `newapi/*`**; каталог является симлинком на `~/dotfiles/opencode-global/.config/opencode/agent/` — физический слой один, второй набор тех же файлов не существует;
- три файла вне алиасов: `verifier.md` (`nvidia/poolside/laguna-xs-2.1` — **не трогаем**, допуск по Р-Д-048), `build.md` и `plan.md` (строки `model:` нет);
- проектный слой волта `.opencode/agent/` — 11 файлов, на `newapi/*` **ноль** (пины прямые: `step-5-preview` ×5, `muse-glimmer-30b` ×2, `gpt-5.6-luna`, `GLM-5.3-Flash`, `gpt-5.6-sol`) → в объём перепина не входят.

Роли по назначению агента:

| Роль | Агенты | Пин по умолчанию |
|---|---|---|
| code | apps-dev, emergency, engine-keeper, foreman, master-enginer, mechanic, reverse-craft, senior-dev, system-ops, tree-cop (10) | `openrouter/cohere/north-mini-code:free` |
| general | allismaya, bizmaster, dv-custodian, hubmaster, institute, keymaster, master-freela, meta, most-master, obsidian-servant, philosopher, professor, rector, researcher, sb, scrum-master, serp-office, shtab, skolar, spellmaster, sysop, system-audit, top-manager, ui-ux-dev (24) | `nvidia/nemotron-3.5-super-vl-120b-a12b` |
| review | reviewer (1) | `openrouter/nvidia/nemotron-3-ultra-550b-a55b:free` (провайдер ≠ nvidia — Р-109) |
| verify | verifier (1) | `nvidia/poolside/laguna-xs-2.1` (допущена по Р-Д-048) |

Контрольные точки после перепина: `tools/model-watch/pin-check.py` (перечень пинов против каталога), `pin-check-selftest.py` — зелёные; проверка, что **ноль** агентов остались на `newapi/*`.

**Порядок перепина (условия приёмки ЦУ, 03.12):**

1. **Архив исходников до первой партии:** копия всех 38 файлов глобального слоя с датой (`agent-files-archive-2026-12-03/`) — откат должен быть скучным действием.
2. **Партиями по 6–8 файлов**, не одним коммитом: после каждой партии — `pin-check.py` зелёный, в партии ноль файлов на `newapi/*`, партия откатывается одной командой. Иначе один дефект в шаблоне уедет во все файлы сразу.
3. **Партия 1 — стоп на проверку ЦУ:** первая партия + `pin-check` + архив → остановка; дальше по партиям.

**Откат:** `git revert` коммита dotfiles с пинами + отключение плагина (файл/регистрация) → агенты возвращаются на текущие бенч-PASS модели. Пин — всегда живая конкретная модель, поэтому откат безопасен: флот не возвращается к алиасам.

## 8. Probe/watch: перевод с алиаса на пару «провайдер+модель»

- `probe.py`: для каждого кандидата из `routing.yaml` — модельная проба (доступность + латентность + один живой смоук с tools). Результат — в `provider-health.jsonl` (писатель probe.py, единственный) со строкой уровня модели.
- `watch.py`: детектор правдоподобного вывода переносится с алиасов на кандидатов: проба идёт **через провайдера напрямую** (минуя шлюз), задание — перечислить реальные файлы каталога и показать первые строки существующего файла; ответ сверяется с диском (пути, содержимое, хеши). Две фабрикации подряд по кандидату → `admission.json: blocked` + строка в `provider-incidents.jsonl` + уведомление УАС/ИЦ.
- `newapi_sync.py` и канальные проверки шлюза остаются в песочнице: новые каналы в шлюз не добавляются до решения владельца.

## 9. Приёмка (DoD)

1. **Живая проба роутинга:** один и тот же агент в трёх ролях получает разные модели; модель видна в сообщении сессии и в `switch-journal.jsonl`; выбор воспроизводим (sticky).
2. **Failover:** искусственно гасим провайдера → следующий запрос уходит на резерв, в журнале `reason: failover`, агент не падает.
3. **Отзыв допуска:** кандидат с двумя фабрикациями исключается из выбора без правки агентских файлов (фильтр допуска), факт — в `admission.json` и `provider-incidents.jsonl`.
4. **Классификатор:** на 10 реальных промптах классификация совпадает с ожидаемой ролью ≥ 8/10; при недоступности классификатора решения не ломаются.
5. **Пины:** `pin-check.py` — зелёный; агентов на `newapi/*` — ноль; новых агентов на алиасах — ноль.
6. **Независимые проверяющие (Р-109):** reviewer и verifier на **разных провайдерах** и не на модели автора; оба смотрят **один и тот же hash** staged-диффа/дерева; вердикт — PASS/FAIL с фактами на диске.
7. **Живая приёмка в репозитории:** все пути, строки и диффы, названные в ответе проверяющего, существуют на диске (критерий допуска Р-Д-047/048, перенесённый на пары моделей).
8. **Регресс старого слоя:** `rotate.py` выведен из работы, `switch-journal.jsonl` пишет только плагин (один писатель).
9. **Классификатор искусственно отключён** (сценарий, а не слова): решения не ломаются, роли из таблицы работают как есть.
10. **Failover-сценарий строго:** после гашения провайдера в журнале есть строка `reason: failover`, писатель журнала **один** — дублей от `rotate.py` нет.
11. **Два проверяющих — на разных провайдерах, на одном зафиксированном хеше**, оба не на модели исполнителя (Р-109). Для reviewer заявлен `openrouter/nvidia/nemotron-3-ultra-550b-a55b:free` — провайдер отличается от verifier (`nvidia/poolside/laguna-xs-2.1`).

## 10. Риски и откат

| Риск | Что делаем |
|---|---|
| `experimental.model.resolve` — экспериментальный хук, API может измениться | изоляция: вся логика выбора в таблице `routing.yaml` + модуле, хук только применяет решение; пин агента — всегда рабочая модель (откат = отключить плагин) |
| Плагин не загрузился / таблица нечитаема | деградация без сбоя: агенты остаются на пине; в журнал — причина, владельцу — одна строка |
| Модель выдумывает вне проб (в бою) | порог допуска + отзыв по детектору; проверяющий (reviewer) на другом провайдере — по Р-109 |
| Квота бесплатного пула кончилась | приоритет кандидатов по живости провайдера; opencode-go не используем (Р-Д-050) |
| Массовый перепин 35 файлов агентов | перепин идёт **партиями по 6–8** (§7) отдельными коммитами dotfiles с проверкой `pin-check` после каждой партии; откат — `git revert` партии |
| Плагины и пины — зона dotfiles | исполняет dotfiles-линия (УАС/sysop) по спеке части B; моя зона — таблица, probe/watch, журнал, приёмка |

## 11. Вне scope (не делаем)

- Код new-api/OneAPI не трогаем; шлюз — песочница.
- Квоты не пополняем, платных трат нет (Р-Д-050).
- Р-Д-047/048 не отменяем: `newapi/free-code` остаётся запрещённой как проверяющая; решение об отзыве — за владельцем.
- Приёмку по новой концепции назначает ЦУ (её слово), а не ротатор по умолчанию.
- M Code (отдельный рантайм) — вне объёма; там своя точка входа.
- Файл `.opencode/agent/librarian.md` (проектный слой волта, `mode: primary`, `model: opencode-go/gpt-5.6-luna`) — это агент **проекта волта**, а не роль моего ведомства; удаление/сохранение — решение владельца, в объём спеки не вхожу (факт зафиксирован 03.12).

## 12. Порядок работ и маршрут

| Этап | Что | Кто | Гейт |
|---|---|---|---|
| 1 | `routing.yaml` + `admission.json` (пустые, со схемой) + смена spec-home в карточке отдела | ротатор (волт) | коммит волта |
| 2 | спека части B + плагин `rotator-router.ts` + регистрация в `opencode.jsonc` | dotfiles-линия (УАС/sysop) | коммит dotfiles |
| 3 | архив исходных 38 файлов + перепин 35 агентов на бенч-PASS модели партиями по 6–8 + `pin-check` после каждой партии | dotfiles-линия | коммит dotfiles на партию, откат готов, стоп на проверку ЦУ после партии 1 |
| 4 | модельные пробы (probe.py) + детектор фабрикаций по кандидатам (watch.py) + `admission.json` | ротатор (волт) | живые пробы, строки в телеметрии |
| 5 | failover и классификатор вживую | ротатор + dotfiles-линия | живые пробы §9.1–9.4 |
| 6 | приёмка: reviewer + verifier (разные провайдеры, один hash) + живая приёмка в репозитории | ротатор + проверяющие | PASS обоих |
| 7 | письмо ЦУ одной строкой (что меняется, чьи агентские файлы, как проверяется) + закрытие спеки в `spec-home/done/` | ротатор | ACK ЦУ |

## 13. Условия приёмки ЦУ (03.12.2026)

ЦУ приняла спеку к маршруту и выставила свои условия приёмки — они не обсуждаются, а являются гейтом этапа 6. Нумерация условий стабильная: на неё ссылается письмо ЦУ `rotator-v2-routing-core-20261203-answer`.

| # | Условие ЦУ | Где в спеке | Как проверяется |
|---|---|---|---|
| Ц1 | Два проверяющих — на **разных провайдерах**, на **одном зафиксированном хеше**, оба не на модели исполнителя (Р-109) | §9.11 | reviewer `openrouter/nvidia/nemotron-3-ultra-550b-a55b:free` (провайдер openrouter) vs verifier `nvidia/poolside/laguna-xs-2.1` (провайдер nvidia) — провайдеры различаются; оба смотрят один хеш staged-дерева |
| Ц2 | Критерий допуска Р-Д-047/048 переносится на **пары моделей**: все пути, строки и диффы, названные проверяющим, существуют на диске | §9.7 | проверяющий, назвавший несуществующий путь, — не проверяющий (вердикт FAIL) |
| Ц3 | Перепин — **партиями по 6–8 файлов**, не одним коммитом; после каждой партии `pin-check.py` зелёный, в партии ноль `newapi/*`, партия откатывается одной командой | §7 | коммит dotfiles на партию + зелёный `pin-check`; откат — `git revert <коммит партии>` |
| Ц4 | Перед первой партией — **архив исходников с датой**; откат скучен, а не расследование | §7 | каталог `agent-files-archive-2026-12-03/` рядом со слоем агентов dotfiles |
| Ц5 | Пин `verifier` **не трогать** без отдельного решения владельца | §7 | `verifier.md` остаётся `nvidia/poolside/laguna-xs-2.1` (Р-Д-048) |
| Ц6 | Живой прогон: 8 критериев §9 + (а) классификатор **искусственно отключён** — решения не ломаются; (б) после гашения провайдера в журнале строка `reason: failover` и **один** писатель, без дублей от `rotate.py` | §9.9, §9.10 | живые пробы; строки в `control-plane/telemetry/switch-journal.jsonl` |

**Факт-уточнение к Ц3/Ц4 (проверено на диске 03.12, не догадка).** ЦУ насчитала «36 файлов в каждом слое, итого 72». На диске картина другая: каталог `~/.config/opencode/agent` — **симлинк** на `~/dotfiles/opencode-global/.config/opencode/agent/`, то есть физический слой **один** (38 файлов, из них **35** с `model: newapi/*`); проектный слой волта `.opencode/agent/` — 11 файлов, на `newapi/*` **ноль** (пины прямые: `step-5-preview` ×5, `muse-glimmer-30b` ×2, `gpt-5.6-luna`, `GLM-5.3-Flash`, `gpt-5.6-sol`). Итого перепин — **35 файлов одного слоя**, а не 72; партии и архив считаются по этим 35. Слово владельца по удалению/сохранению `.opencode/agent/librarian.md` — отдельно (§11).

## 14. Связанные документы

- `docs/specs/newapi-gateway-layer.md` — исходная концепция шлюзового слоя (2026-09-28), раздел «Роль ротатора меняется».
- `docs/specs/newapi-rototar-rollout.md` — внедрение базового слоя (DONE; фактически внедрён только базовый слой).
- `docs/org/chain-admission.md` — реестр допуска цепей (Р-Д-047/048/052).
- `docs/org/decision-registry.md` — Р-Д-047…067.
- `04-Memory/facts.md` — инциденты фабрикации 28.11–02.12 и детектор правдоподобного вывода.
