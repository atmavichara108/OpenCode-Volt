---
type: Registry
title: Реестр сторонних приложений Корабля
description: "Единая точка учёта сторонних/desktop-приложений на машинах Корабля: что делает, как установлено и модифицировано, версия, источник, статус, подтверждение на диске. Ведёт Отдел «Приложений»."
owner: Отдел «Приложений» (Apps-dev, ses_eKDfprGN0tGPmzJnQChkmOT)
timestamp: 2026-12-20
updated: 2026-12-20
status: active
machine: Ecommunity108 (Arch/Manjaro, x86_64)
schema: apps-registry/1.0
tooling: tools/apps-registry/apps-registry.py
---

# Реестр сторонних приложений

Слово владельца 20.12 (basis: quoted): «завести реестр сторонних приложений чтобы все видно было, какие что делают, как модифицированы и так далее»; «если реестр уже существует — не заводи новый, просто модернизируй имеющийся и поставь службу, которая следила бы за этим реестром и с ним можно было взаимодействовать». Слово владельца 20.12: «не делай ничего тихо, всё документируй и докладывай ИЦ и ЦУ».

**Проверка дубликата (a1):** `tools/ecosystem-map/registry.json` — canonical registry экосистемы (35 карточек ECO-NNN про агентов/подсистемы, schema ecosystem-registry/1.1); `01-Reference/resource-registry-0.md` — ресурсы/подписки Бизнес-школы; `01-Reference/vendors.md` — вендоры; `04-Memory/external-points-registry.md` — внешние точки. Ни один не учитывает установленные сторонние приложения и их модификации → новый реестр APP-NNN оправдан, дубликата нет.

## Что сюда входит
- Сторонние desktop-приложения (AppImage, deb/rpm/pacman, бинарники), используемые в работе Корабля.
- Локальные модификации: лаунчеры-обёртки, LD_PRELOAD, desktop-файлы, systemd-юниты, патчи, форки.
- Не входят: агенты/ведомства (`04-Memory/peer-registry.md`), подсистемы экосистемы (`tools/ecosystem-map/registry.json`), вендоры (`01-Reference/vendors.md`), подписки (`resource-registry-0.md`).

## Схема строки
`id | приложение (версия) | что делает | установка/путь | модификация | источник | статус | evidence`

Статусы: `active` (works, проверено)، `installed` (есть, проверок мало), `retired` (не используется), `stale` (признаков жизни нет), `fork` (собственный форк с отличиями). Каждая строка — либо проверенный факт с командой проверки, либо `[проверить: ...]`, без додумывания. evidence = команда/файл-источник; path — только локальный, без секретов.

## Реестр

| id | Приложение | Что делает | Установка / путь | Модификация | Источник | Статус | Evidence (20.12) |
|---|---|---|---|---|---|---|---|
| APP-001 | **Aquilum 0.4.5** | Локальный Markdown-заметочник на Rust (без WebView): live preview, поиск, граф, Dataview-запросы, читалка, встроенный MCP, локальная транскрибация | AppImage `~/Applications/Aquilum_0.4.5_amd64_5eed98f85caa41e3252f233af88af7f5.AppImage`, sha256 `c554ead8990330e11c4cb…` | **INC-36:** лаунчер `~/.local/bin/aquilum` с `LD_PRELOAD=/usr/lib/libxkbcommon.so.0` (обход несовместимой пары xkbcommon в бандле); самолечение ярлыка через `aquilum-desktop-sync.{path,service}` (enabled/active). Desktop-файл `appimagekit_88c114cb19f15ec872292c40054f6c68-Aquilum.desktop`, бэкап `.bak-20261220` | [GitHub Freaction/Aquilum](https://github.com/Freaction/Aquilum), AGPL-3.0; статья разработчика dsgners.ru/dmitriy_yiu/452543 | `active` | `sha256sum` AppImage → `c554ead8…`; `systemctl --user is-enabled/is-active aquilum-desktop-sync.path` → enabled/active; `INC-36-aquilum-appimage-libxkbcommon.md`; письмо Механика `cc72e7aef293` |
| APP-002 | **OpenScreen (форк) 2.4.3→2.4.4** | Запись экрана 4K@60 + субтитры (Whisper GGML small/medium, `--language ru`), HUD | `pacman -Q openscreen` → 2.4.2-1; `/opt/Openscreen/`; репо `~/Projects/openscreen`, main `2e4fc0b74` | **Собственный форк:** read thread/buffer без memset/zero-copy NV12; icon/tray mask Корабля; `--model small\|medium` + warning medium; 4K fixes. 2.4.4 принят Лабой по маркерам, ждёт слова владельца на установку. | `~/Projects/openscreen` (fork); 2.4.4 `release/2.4.4/` | `fork` (2.4.2 установлен, 2.4.4 готов) | `pacman -Q openscreen`; `git log`; письма Лабы `1e9e2fb3a8b9`/`645fc281fef9` (приёмка 2.4.4) |
| APP-003 | **Obsidian 1.15.1** | Markdown-редактор волта, плагин Dataview; база для сравнения с Aquilum | AppImage `~/Applications/Obsidian-1.15.1_813b9fc2c7572e746ab48626e09b5119.AppImage`; вторая версия 1.12.4 в ~/Applications | desktop `appimagekit_9419de81…-Obsidian.desktop` (Exec с `--no-sandbox`) без локальных патчей | [obsidian.md](https://obsidian.md) (проприетарный) | `active` | `ls -la ~/Applications/`; desktop-файл `Exec=` |
| APP-004 | **Buzz 0.4.26** | Локальная транскрибация аудио (десктоп) | AppImage `~/Applications/Buzz_0.4.26_amd64_a24f126573ee71601b41c7f2fd3a3849.AppImage` | desktop `appimagekit_562294a0…-Buzz.desktop`, без локальных патчей | [github.com/chidiwilliams/buzz](https://github.com/chidiwilliams/buzz) | `installed` | `ls` + desktop-файл |
| APP-005 | **LM Studio 0.4.0** | Локальные LLM, чат + local server | AppImage `~/Applications/LM-Studio-0.4.0-18-x64.AppImage` | desktop `appimagekit_f6e575d2…-LM_Studio.desktop` (`--no-sandbox`) | [lmstudio.ai](https://lmstudio.ai) | `installed` | `ls` + desktop-файл |
| APP-006 | **MarkFlowy** | Markdown-редактор, AI | каталог `~/Applications/MarkFlowy` + AppImage по ссылке из `markflowy.desktop` | два desktop-файла: `appimagekit_8b08057e…-MarkFlowy.desktop` (Exec→каталог, битый путь) и `markflowy.desktop` (Exec→AppImage v0.50.2 — проверить наличие) | opensource | `stale` [проверить: реальный путь запуска и версию] | desktop-файлы `Exec=`; файл AppImage из `markflowy.desktop` не найден при сверке 20.12 |
| APP-007 | **M Code Desktop** | Десктоп-форк OpenCode, майнинг-станция фич | `~/Applications/mcode/mcode-desktop-1.7.26-prod-linux-x86_64.AppImage` (+ 1.5.49), `~/.local/bin/mcode-open`, `mcode.desktop` | локальные конфиги `~/.config/mcode/`, скрипты; подробности — `01-Reference/mcode-desktop.md` | [github.com/anomalyco/opencode](https://github.com/anomalyco/opencode) fork | `active` | `ls`; `01-Reference/mcode-desktop.md` |
| APP-008 | **FreeTube / Upscayl / Ventoy / Word-System PDF Editor** | Медиа/утилиты (просмотр YouTube, upscale PNG, загрузочные флешки, PDF-редактор) | `/opt/{FreeTube,upscayl,ventoy,word-sys-pdf-editor}` | без локальных патчей, по факту установки |соответствующие дистрибутивы | `installed` | `ls /opt/`; детали [проверить] по каждой строке |
| APP-009 | **TUIOS 0.13.3** | Терминальный мультиплексор (альтернатива tmux) с агентным слоем: Inbox (approvals/вопросы/ошибки), agent state в панелях, 19 интеграций (вкл. opencode), tmux-shim, kitty-графика, session-демон, BSP-тилинг, 9 workspace | Готовый бинарник `~/.local/bin/tuios` (49 692 832 Б), userspace без sudo | Без локальных патчей; **интеграция opencode НЕ установлена** (`tuios integration install opencode` — зона УАС/ИЦ, ждёт слова владельца); TUI-прогон — за владельцем | [github.com/Gaurav-Gosain/tuios](https://github.com/Gaurav-Gosain/tuios), MIT, v0.13.3 (2026-11-16) | `installed` (TUI-прогон ожидается) | `~/.local/bin/tuios --version` → 0.13.3; sha256 архива `7bf679bf…` сверен; досье ИПТ `06-Audits/2026-12-21-institute-tuios-evaluation.md`, письмо `56e2af0bdc6a` |

## Открытие волта Obsidian в Aquilum (проверено по исходникам и файлам волта 20.12)

Владелец спросил: «не будет ошибок если я открою им волт обсидиана и буду с ним взаимодействовать из этой программы?» Отвечаю честно: **данные NOT пострадают, но сюрпризы будут**. Aquilum работает напрямую с `.md`-файлами папки; `.obsidian/` не трогает и не индексирует (`core/src/search/paths.rs`: HIDDEN_NAMES = `.aquilum`, `.trash`, `.git`, `.obsidian`, `.DS_Store`).

| # | Что будет | Почему / доказательство | Мера |
|---|---|---|---|
| 1 | В корне волта появятся скрытые `.aquilum/` (история/версии) и `.trash/` (корзина). Их нет в `.gitignore` волта → `git status` замусорится, чужие сессии увидят untracked | `core/src/history/store/mod.rs`: `AQUILUM_FOLDER = ".aquilum"`; `core/src/files/trash.rs`: `TRASH_FOLDER = ".trash"`; `01-Reference/apps-registry.md` | Дописать `.aquilum/` и `.trash/` в `.gitignore` волта **до** первого открытия (отдельной правкой, файл уже грязный) |
| 2 | Поиск/граф/запросы засорятся: Aquilum индексирует **1731 .md** из `.meta-worktrees/` (копии того же волта), 33 .md из `.opencode/`, 22 из `.venv/` | HIDDEN_NAMES не включает эти каталоги; `find .meta-worktrees -name "*.md" | wc -l` → 1731 | Открывать **чистую копию/отсек** без `.meta-worktrees`, либо не пользоваться глобальным поиском/графом по этому волту |
| 3 | Блок `dataviewjs` в `10-Deck/model-bench-dashboard.md` не исполнится; `file.inlinks` в «Плагины Obsidian — отбор и стандарт.md» тоже не поддерживается | Aquilum реализует TABLE/LIST/TASK, но `dataviewjs` явно «такой функции нет» (`core/src/search/dataview/functions/mod.rs:222`); синтаксис помогает `core/src/search/dataview/syntax.rs`; `grep file.inlinks` по репо — только в волте | Смотреть этидва блока в Obsidian; в Aquilum — как обычный код-блок/ошибку запроса, не как поломку |
| 4 | Если править **одну и ту же заметку одновременно** в Obsidian и Aquilum (или агентом с диска), появится файл «Название (конфликт ДАТА ВРЕМЯ device)», а не тихий merge | `core/src/documents/conflict.rs:80 copy_stem`; external changes merge при возможности (sync/conflict.rs), иначе conflict copy | Не держать одну заметку открытой для правки в двух программах; агентские правки дожидаться закрытия файла |
| 5 | Настройки Aquilum (`settings.json`, индекс, state) хранятся **вне волта** — `~/.local/share/com.dmitriy.aquilum-app/`; MCP по умолчанию выключен (`enabled:false`) | `core/src/paths.rs` (XDG_DATA_HOME), `settings.json` | Конфликта с Obsidian-конфигом нет; включать MCP только осознанно (локальный порт 8787 + токен) |

Итог: для чтения и точечных правок **ошибки не будет**, если принять меры 1–2; для круглосуточной агентской работы волт лучше оставить в Obsidian/git, а Aquilum использовать как второй просмотрщик на чистой копии.

## Порядок ведения
1. Новое приложение или модификация — одна строка выше с источником и evidence; версию/хеш перепроверять перед изменением статуса.
2. Служба `apps-registry.service` + `apps-registry.timer` (установлены в `~/.config/systemd/user/`) раз в сутки сверяет **mechanically-checkable** поля (наличие файла/юнита, `pacman -Q`, is-enabled/is-active desktop-юнита), пишет `~/.local/state/apps-registry/last-check.json` и печатает дельту; не трогает реестр, не отправляет письма и не меняет статусы без человека (A4 — контур, не текст).
3. Интерактив: `python3 ~/Projects/OpenCode-Vault/tools/apps-registry/apps-registry.py list|show APP-001|check`. `check` — read-only, exit 0 при совпадении проверяемых полей, 2 при расхождении (для гейта/таймера).
4. Смена владельца линии обёрток/автообновлений: по слову владельца. Передача от Механика (письмо `cc72e7aef293`) — три файла: `~/.local/bin/aquilum`, `aquilum-desktop-sync.path`, `aquilum-desktop-sync.service` (принято в APP-001).
5. Секретов и model output в реестре нет; токен MCP Aquilum хранится в настройках приложения, не здесь.
