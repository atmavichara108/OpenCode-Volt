---
type: research
id: RES-001
layer: work
ssot: false
status: draft
owner: "ru"
title: "Плагины Obsidian — отбор и стандарт"
timestamp: 2026-11-12
version: "0.2"
related:
  - "[[Архитектура экосистемы корабля]]"
  - "[[Анатомия корабля]]"
source: "obsidian-plugin-dev, сессии ses_e33cb6404ffeiwAP67WayV1jfs и ses_e2ef451c8ffebzNx7fiQmCAXR5; локальная проверка .obsidian/dv-project/dv-hub (read-only); changelog Obsidian 1.15.1"
tags: [obsidian, plugins, dataview, kanban, zettelkasten, hybrid-memory]
---

# Плагины Obsidian — отбор и стандарт

> **Версия 0.2.** Рабочий документ, не канон. Учитывает масштаб волта,
> волт-хаб с проектами и dotfiles, гибридную память, Zettelkasten, границу
> «Корабль ↔ Движок» и Kanban-паттерн из `dv-project`.
>
> **Срез:** 2026-11-12. Локальные факты — read-only; версии плагинов — по
> локальным manifest и каталогу/репозиториям, где указано `[проверить]`.

## 1. Короткий вывод

1. **Obsidian 1.15.1** установлен (AppImage скачан 12.11). Это не «скачок
   через полгода»: 1.15.0 — 22.10.2026, 1.15.1 — 12.11.2026.
2. **Dataview 0.5.68** стоит; в апстриме 0.5.70 (07.04.2025). Релизов
   давно нет — это риск, но текущая версия работает. Обновление — через
   Community plugins, не из архива.
3. **Главный волт — хаб, не копия всех проектов.** 22 карточки проектов в
   `03-Projects` уже есть; проектные волты (`dv-project`, `dv-hub/context`,
   `ChaT`, `TradingMind`, `Ekstasis`) не сливать.
4. **Kanban-паттерн `dv-project` — эталон.** Источник правды — `status` в
   карточке; `.base` — представление; сгенерированная доска — производная.
   В главный волт — сначала **нативный Bases-kanban**, плагин
   `kanban-bases-view` — только если нативный не даёт drag-and-drop.
5. **Zettelkasten** встраивается как отдельный слой: `zettel` (атомарная
   идея) + `literature` (конспект источника) + MOC; реестры не дублируются.
6. **Гибридная память:** Git/JSONL/реестры — источник; Obsidian — окно;
   Dataview — представление; JSONL читается только через markdown-зеркала.
7. **Граница:** Obsidian, Dataview, Kanban, Zettelkasten — сторона Корабля;
   Движок (OpenCode SDK) не патчим.
8. **Минимальный набор:** Dataview + Templater + Homepage + Meta Bind
   (по задаче) + встроенные Properties/Bases/Bookmarks/Workspaces.
   DataviewJS — включён, но только в производных видах после ревью.

**Принцип пересборки:** не удалять ценное. 90% наработок — полезные
реализации идей, просто криво или не на своём месте. Пересборка —
классификация и расстановка, а не мусор. Точки 8.4/8.5/8.8 из v0.1
сохранены как 10.4/10.5/10.7.

## 2. Что изменилось против v0.1

| Пункт | v0.1 | v0.2 |
|---|---|---|
| Масштаб | «12k файлов» без разбора | 12 522 файла вне `.git`, ~484 MB; человеческий контент ~859/591 md; Obsidian видит всё, если не исключить |
| Волт | изолированное хранилище | хаб: карточки проектов + ссылки на проектные волты + dotfiles |
| Память | Obsidian как один слой | гибрид: Git/JSONL/реестры/persist/idea-graph + Obsidian-виды + Zettelkasten |
| Zettelkasten | не учтён | `zettel`/`literature`, ID, источник, MOC, Dataview-сироты |
| Kanban | «отклонить» | нативный Bases-kanban first; `kanban-bases-view` — fallback/pilot; `dv-hub` не трогать |
| Граница | не описана | Корабль ≠ Движок; Obsidian — сторона Корабля |
| Obsidian в проектах | не учтено | главный хаб + проектные волты там, где есть; без клонирования |
| DataviewJS | «выключить» | включён по слову владельца, но только в Производных после ревью |

## 3. Проверенные факты (12.11.2026)

| Факт | Значение | Источник |
|---|---|---|
| Obsidian | **1.15.1**; AppImage `~/Applications/Obsidian-1.15.1.AppImage` | changelog, локальный файл |
| Community-плагины главного волта | только **Dataview 0.5.68** | `.obsidian/community-plugins.json` |
| Dataview | 0.5.68, minApp 0.13.11; апстрим 0.5.70 (07.04.2025) `[проверить]` | manifest, GitHub |
| Тема | Wasp; акцент `#43d0c7` | `.obsidian/appearance.json` |
| `.obsidian` | игнорируется Git | `.gitignore` |
| Масштаб главного волта | 12 522 файла вне `.git`, ~484 MB; ~859 файлов / 591 md человеческого контента | `find`, отчёт субагента |
| Крупные зоны | `.opencode` 4 735, `.venv` 2 912, `tools` 2 133, `.meta-worktrees` 1 569, `.mcode` 443 | `find` |
| `dv-project` | Dataview, Templater 2.20.4, `kanban-bases-view` 0.8.3, Obsidian Git, Meld Encrypt | `.obsidian` |
| `dv-hub/context` | та же пятёрка плагинов, `.base`-файлы | `.obsidian` |
| `kanban-bases-view` | локально 0.8.3; апстрим 0.10.6 (min 1.10.2) `[проверить]` | manifest, каталог |
| `kanban-bases-view` тип | плагинный `type: kanban-view`; нативный `type: kanban` — `[проверить]` на 1.15.1 | `.base`, разбор бандла |
| Zettelkasten | `zk-prefixer` выключен; ZK-плагинов нет | `core-plugins.json` |
| Карточки проектов | 22 файла в `03-Projects`; `05-Templates/project-card.md` | локально |

**Важно про «12k»:** это не «12 тысяч заметок». Это всё содержимое
каталога: агентский слой, зависимости, worktrees, кэши. Obsidian всё равно
индексирует всё, что не исключено, поэтому масштаб — реальный. Человеческий
контент — около 859 файлов / 591 md; именно его надо держать чистым.

## 4. Волт как хаб: проекты, dotfiles, Obsidian

### 4.1. Модель

- **Главный волт** — хаб: карточки проектов, кросс-проектные виды,
  Kanban-агрегатор, ссылки на проектные волты и dotfiles.
- **Проектный волт** — там, где уже есть: `dv-project`, `dv-hub/context`,
  `ChaT`, `TradingMind`, `Ekstasis`. Не сливать, не переписывать.
- **Проект без Obsidian** (`serp`, `recruiting-hr`, `SSA`, `AndroidOS`,
  `ability-lab`, `freelance-line`, `mail-hub`, `seo-outreach`): карточка в
  хабе; локальный волт — только по реальной нужде.
- **Dotfiles** — источник агентских файлов; в хабе — карточки/ссылки, не
  копии.

### 4.2. Почему не «Obsidian в каждом проекте»

Полноценный волт в каждом репозитории = десять `.obsidian`, десять
расходящихся баз знаний, десять источников правды. Это противоречит
принципу «один источник — много проекций». Единый интерфейс — да; копия
волта — нет.

### 4.3. Связь с внешними проектами

Obsidian индексирует только свой vault. Внешние проекты и dotfiles
связываются:
- карточкой проекта (`type: project`, `repo`, `vault`, `status`);
- ссылкой `obsidian://` или обычным путём;
- markdown-зеркалом, если нужен Dataview-вид.

Symlink-папки на внешние проекты не считать рабочим решением: Obsidian
может не следить за ними, а Git — путаться. Проверять на копии, не в
главном волте.

## 5. Масштаб и производительность

### 5.1. Что известно

- 12 522 файла, ~484 MB; 591 markdown; 26 JSONL; 38 изображений; 5 `.base`.
- 17 файлов > 200 KB; крупные изображения 0,7–4,2 MB; `tools` и
  `.meta-worktrees` — тяжёлые зоны.
- `.meta-worktrees` — два полных дерева; `.s8-fork` — форк idea-graph;
  `.venv`, `.mcode`, `.opencode` — служебные.
- В корне — `Pasted image*` (20+ MB); их место в `assets/`.

### 5.2. Настройки

1. `Settings → Files and links → Excluded files`: добавить
   `.meta-worktrees`, `.s8-fork`, `.venv`, `.mcode`, `.opencode`, `.cache`,
   `__pycache__`, `.pytest_cache`, `.mw-tmp`, `.git`,
   `Каюта капитана/Проектировочная`.
   Точное имя ключа `app.json` (`userIgnoreFilters`?) — `[проверить]` на
   1.15.1.
2. `Settings → Files and links → Attachments`: `Subfolder` = `assets`;
   позже перенести корневые `Pasted image*` (это правка волта, не делать
   без слова владельца).
3. `Graph view`: скрыть attachments и unresolved; `showOrphans` можно
   оставить, но не на большом графе.
4. `Search`: 1.15.1 ускорил поиск и добавил `Relevance`; тяжёлые запросы
   всё равно ограничивать Ядром/Рабочими.
5. **Разделение:** главный хаб — небольшой; проектные волты — рабочие;
   не складывать все проекты в один индекс.
6. **Проверка:** время старта, размер индекса, число файлов, отсутствие
   `Pasted image*` в поиске.

### 5.3. Что не делать

- Не индексировать `.meta-worktrees`/`.s8-fork`: дубли графа и ложные
  «сироты».
- Не держать 38 картинок в корне: они грузят кэш, граф, Sync.
- Не строить Dataview-запросы по всем 12k: только по Ядру/Рабочим.
- Не ставить Smart Connections/Omnisearch в главный волт: индексация
  потенциальных секретов и RAM.

## 6. Kanban: паттерн `dv-project` → главный волт

### 6.1. Эталон (не менять)

В `dv-project`:
- карточки `DV-0NN <Title>.md` с frontmatter `type: task`, `id`, `title`,
  `status`, `priority`, `effort`, `epic`, `sprint`, `assignee`, `created`,
  `due`, `tags`;
- `.base`-файлы `Backlog.base`, `Current.base`, `Roadmap.base` с
  `type: kanban-view` (плагин `kanban-bases-view` 0.8.3);
- сгенерированная `Kanban Board.md` (`generated-by: scripts/rebuild-kanban.sh`);
- правило: стартовала — `in_progress`; закрыта — `done`;
- неизвестный статус — ошибка генератора, а не новая колонка.

### 6.2. Что переносить

- схему карточки (`id`, `title`, `status`, `priority`, `effort`, `epic`,
  `tags`);
- правило «источник правды — `status` в карточке, доска — производная»;
- три представления: Backlog / Current / Roadmap;
- генерируемую markdown-доску как fallback.

### 6.3. Что не переносить

- **`kanban-bases-view` 0.8.3** — старая локальная копия; в главный волт не
  ставить. Апстрим 0.10.6 (`[проверить]`) — только если нативный
  Bases-kanban не даёт нужного drag-and-drop.
- Плагинные ключи `columnOrders`, `columnColors`, `cardOrders`,
  `groupByProperty` — не тащить в нативный `.base`.
- `dv-hub` и `dv-project` не трогать: это рабочие эталоны.

### 6.4. Главный волт

- **Kanban-агрегатор проектов:** колонки по стадии проекта; карточки —
  проектные карточки (`type: project`); поля `status`, `owner`, `next_step`,
  `blocker`.
- **Задачный Kanban** — в проектных волтах или на отдельной доске.
- Сначала проверить нативный `type: kanban` + `groupBy`/`groupOrder` на
  копии `.base` в 1.15.1: drag-and-drop и quick-add — `[проверить]`.
- Если нативный не умеет drag-and-drop — `kanban-bases-view` 0.10.6 как
  пилот, не 0.8.3.

## 7. Zettelkasten и гибридная память

### 7.1. Слои

| Слой | Источник правды | Что хранит | Что не хранит |
|---|---|---|---|
| Git / реестры | да | карточки, решения, спеки, агенты | секреты |
| JSONL | да | waits, ledger, telemetry, idea-graph | прозу и противоречия |
| `persist` | да | слова владельца, evidence | сгенерированные виды |
| `idea-graph` | да | узлы/рёбра идей | полные тексты заметок |
| Obsidian | нет | MOC, виды, чтение, ревью | правку машинных статусов |
| Zettelkasten | да для идей | атомарные заметки и связи | реестры и секреты |

### 7.2. Zettelkasten

- `zettel` — одна идея; ID `ZET-NNN`; `source`/`provenance`; связи; MOC.
- `literature` — конспект источника; ID `LIT-NNN`; ссылается на `zettel`.
- `zk-prefixer` не включать: он генерирует ID по имени файла и плодит шум.
  ID — в frontmatter, стабильный; Templater помогает заполнить.
- MOC — `index`/`map`-заметка на домен; ручная сортировка, не авто-индекс.
- Dataview: сироты, заметки без источника, MOC.
- Реестры не дублируются в zettel: zettel ссылается на карточку.

### 7.3. Что где живёт

| Объект | Куда |
|---|---|
| Решение владельца | `decision` в Ядре |
| Атомарная идея | `zettel` |
| Конспект книги/статьи | `literature` |
| Журнал дня | `journal` |
| Проект | `project` + проектный волт |
| Задача | `quest`/`task` в проектном волте |
| Сгенерированная доска | `derived` |
| Секрет | `~/.secrets`, не в волте |

## 8. Плагины: отбор

| Плагин/функция | Версия | Совместимость 1.15.1 | Зачем | Настройка | Риск | Вердикт |
|---|---|---|---|---|---|---|
| **Dataview** | 0.5.68; апстрим 0.5.70 `[проверить]` | да | таблицы, orphan, MOC | Community plugins → Update; Dataview → JS Queries | релизов давно нет; JS = код | **Обязательно**; JS только в Производных |
| **Templater** | апстрим 2.27.0; в dv-project 2.20.4 | да (min 1.13.0) | карточки, ID, шаблоны | Install → Enable; Template folder `05-Templates`; Trigger On; User system commands Off | shell-команды из шаблона | **Принять** |
| **Homepage** | 4.6.0 `[проверить]` | да (min 1.13.0) | вход в хаб | Install → Enable; File `00-INDEX.md` | не путать с Web viewer → Homepage | **Принять** |
| **Meta Bind** | 1.5.1 `[проверить]` | да (min 1.13.1) | поля/кнопки в карточках | Install → Enable; поля по задаче | пишет в frontmatter | **Принять по задаче** |
| **Bases native** | 1.15.1 | — | таблицы/канбан | `type: kanban`, `groupBy`, `groupOrder` | drag-and-drop `[проверить]` | **Базовая ставка** |
| **kanban-bases-view** | локально 0.8.3; апстрим 0.10.6 `[проверить]` | да, но 0.10.x | drag-and-drop Kanban | Install 0.10.6 только если native не умеет | внутренний Bases API | **Fallback/пилот**; 0.8.3 не ставить |
| **obsidian-kanban** | 2.0.51 (2024) | формально | старый Kanban | — | заброшен | **Отклонить** |
| **Obsidian Git** | в dv-project | `[проверить]` | авто-commit | — | конфликт с tree-hygiene | **Не ставить в главный** |
| **Meld Encrypt** | в dv-project | `[проверить]` | шифр заметок | — | противоречит «секреты вне волта» | **Не ставить** |
| **Smart Connections** | 4.7.2 | да | семантика | — | индексирует всё, RAM | **Не ставить в главный** |
| **Omnisearch** | 1.32.0 | да | поиск | — | индекс/кэш, OCR | **Пилот в проектных** |
| **Text Extractor** | 0.7.0 | да | OCR | — | индексация PDF/картинок | **Не ставить** |
| **Style Settings / Minimal** | — | — | тема | — | тема не версионируется | **Отклонить** |
| **Iconize** | — | — | иконки | — | заброшен | **Отклонить** |
| **Dataview to Properties** | — | — | автоправка | — | пишет в источник | **Отклонить** |

## 9. Точные шаги (1.15.1)

### 9.1. Dataview

1. `Settings` → `Community plugins` → `Check for updates`.
2. `Dataview` → `Update` (если доступно 0.5.70).
3. `Settings` → `Dataview` → `Enable JavaScript Queries` — включить
   (слово владельца), но JS-блоки разрешены только в `20-Производные`
   после ревью; из входящих писем/`/capture` — запрещены.
4. Перезапустить Obsidian после обновления/переиндексации.

### 9.2. Templater

1. `Settings` → `Community plugins` → `Browse` → `Templater` →
   `Install` → `Enable`.
2. `Settings` → `Templater`:
   - `Template folder location`: `05-Templates`;
   - `Trigger Templater on new file creation`: включить;
   - `User system commands`: **выключить**;
   - `Enable folder templates`: только после ревизии шаблонов.
3. Проверить на тестовой карточке; при перезаписи — выключить trigger.

### 9.3. Homepage

1. `Browse` → `Homepage` → `Install` → `Enable`.
2. `Settings` → `Homepage` → `File`: `Архитектура экосистемы корабля`
   (пока нет `00-INDEX.md`; после создания индекса — `00-INDEX.md`).
3. Не путать с `Settings → Web viewer → Homepage` — это отдельная
   настройка кор-плагина, на устройство.

### 9.4. Meta Bind

1. `Browse` → `Meta Bind` → `Install` → `Enable`.
2. Поля — только в карточках, где владельцу нужно редактировать свойства.
3. Не использовать для массовой правки frontmatter.

### 9.5. Kanban

1. Сделать копию `.base` в `20-Производные/Тесты/`.
2. Попробовать нативный `type: kanban` + `groupBy: note.status` +
   `groupOrder: [backlog, ready, in_progress, done]`.
3. Проверить drag-and-drop и quick-add. Если работает — плагин не нужен.
4. Если не работает — `kanban-bases-view` 0.10.6 как пилот; 0.8.3 не
   ставить. `dv-project`/`dv-hub` не трогать.

### 9.6. Гигиена

1. `Settings` → `Files and links` → `Excluded files`: `.meta-worktrees`,
   `.s8-fork`, `.venv`, `.mcode`, `.opencode`, `.cache`, `__pycache__`,
   `.pytest_cache`, `.mw-tmp`, `.git`, `Каюта капитана/Проектировочная`.
2. `Files and links` → `Attachments` → `Subfolder` = `assets`.
3. `Graph view` → скрыть attachments/unresolved.
4. Тяжёлые Dataview-запросы — только по `00-Ядро`/`10-Рабочие`.

## 10. Dataview-запросы (стартовый набор)

### 10.1. Ядро

```dataview
TABLE type, status, owner, timestamp
FROM "Каюта капитана/Проектировочная"
WHERE layer = "core"
SORT type ASC, timestamp DESC
```

### 10.2. Проекты

```dataview
TABLE status, owner, next_step, blocker
FROM "Каюта капитана/Проектировочная"
WHERE type = "project"
SORT status ASC, owner ASC
```

### 10.3. Решения, ждущие слова владельца

```dataview
TABLE title, owner, timestamp
FROM "Каюта капитана/Проектировочная"
WHERE type = "decision" AND owner = "ru" AND status = "proposed"
SORT timestamp DESC
```

### 10.4. Документы без владельца

```dataview
TABLE type, status, timestamp
FROM "Каюта капитана/Проектировочная"
WHERE !owner
SORT timestamp DESC
```

### 10.5. Недопустимый статус

```dataview
TABLE type, status, owner
FROM "Каюта капитана/Проектировочная"
WHERE !contains(list("draft","proposed","active","approved","canon","frozen","archived","done","deprecated"), status)
```

### 10.6. Производные без источника

```dataview
TABLE type, source, generated
FROM "Каюта капитана/Проектировочная"
WHERE layer = "derived" AND (!source OR ssot = true)
```

### 10.7. Zettel-сироты

```dataview
LIST
FROM "Каюта капитана/Проектировочная"
WHERE type = "zettel" AND length(file.inlinks) = 0
```

### 10.8. Zettel без источника

```dataview
TABLE title, source
FROM "Каюта капитана/Проектировочная"
WHERE type = "zettel" AND !source
```

### 10.9. Устаревшие

```dataview
TABLE type, owner, review_by
FROM "Каюта капитана/Проектировочная"
WHERE review_by AND date(review_by) < date(today)
SORT date(review_by) ASC
```

### 10.10. Дубли по `id` (DataviewJS, только Производные)

```dataviewjs
const byId = {};
for (const p of dv.pages('"Каюта капитана/Проектировочная"').where(p => p.id)) {
  (byId[p.id] ??= []).push(p.file.link);
}
for (const [id, links] of Object.entries(byId)) {
  if (links.length > 1) dv.paragraph(`${id}: ${links.join(", ")}`);
}
```

## 11. Ответы владельцу (12.11)

1. **Obsidian 1.15.1** — да; команда выдана, AppImage скачан. Не удалять
   1.12.4, пока не проверено.
2. **Templater и Homepage** — да, ставит владелец; шаги выше.
3. **Темы** — владелец меняет руками; не версионируем.
4. **DataviewJS** — да, но только в Производных после ревью; не из
   входящих писем/`/capture`.
5. **Meta Bind** — да, в первом этапе; по задаче, не массово.

## 12. Риски и открытые вопросы

| Риск/вопрос | Что делать |
|---|---|
| Dataview не обновлялся ~1,5 года | Держать DQL, минимум JS; обновление через Community plugins; следить за issues |
| `kanban-bases-view` 0.8.3 старая | Не ставить в главный; 0.10.6 — пилот; native first |
| Нативный `type: kanban` drag-and-drop `[проверить]` | Тест на копии `.base`; не ломать dv-project |
| `userIgnoreFilters` имя ключа `[проверить]` | Проверить в 1.15.1; Excluded files — не полное исключение из индекса |
| `Allow URI callbacks` теперь на устройство | После апгрейда включить заново, если нужны `obsidian://` |
| `.obsidian` не версионируется | Профиль — текстом в Ядре (`STD-026`) |
| Smart Connections/Omnisearch индексируют всё | Не ставить в главный; только проектные волты |
| Obsidian Git конфликтует с tree-hygiene | Не ставить в главный; git — снаружи |
| 38 картинок в корне | Перенести в `assets/` (правка волта — по слову владельца) |
| `9` и `Pasted image*` | Не трогать до решения владельца |

## 13. Источники и происхождение

- Отчёты `obsidian-plugin-dev`: `ses_e33cb6404ffeiwAP67WayV1jfs` (11.11)
  и `ses_e2ef451c8ffebzNx7fiQmCAXR5` (12.11).
- Локально: `.obsidian/*`, `dv-project/.obsidian/*`, `dv-hub/context/.obsidian/*`,
  `dv-project/DV/Operations/Kanban/*`, `scripts/rebuild-kanban.sh`.
- Changelog Obsidian 1.15.1 (12.11.2026) и 1.15.0 (22.10.2026).
- Где стоит `[проверить]` — нет подтверждения на 1.15.1; не выдавать за факт.

## 14. Журнал изменений

| Дата | Версия | Что | Автор |
|---|---|---|---|
| 2026-11-11 | 0.1 | Первый отбор плагинов | ОШ |
| 2026-11-12 | 0.2 | Масштаб, хаб, гибридная память, Zettelkasten, Kanban, Ship/Engine, ответы владельца | ОШ |
