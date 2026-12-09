---
type: Reference
title: M Code — внешние агенты (ACP), центр уведомлений, управление откуда угодно
description: "Разбор трёх фич M Code 1.7.x по коду движка 1.7.26: bridge внешних агентов по ACP, журнал уведомлений, удалённый доступ. Ведение: Отдел «Движков»."
timestamp: 2026-12-09
tags: [mcode, acp, external-agents, remote-access, отдел-движков]
---

# M Code: ACP-мост, уведомления, удалённый доступ

Разбор по слову владельца 09.12.2026: M Code — **дополнительный движок Корабля**,
чтобы им можно было управлять откуда угодно, как OpenCode, и чтобы они не
конфликтовали (M Code — форк OpenCode). Ниже — что именно стоит за строками
changelog 1.7.23/1.7.25, проверено по коду сборки 1.7.26
(`resources/app.asar` → `out/main/chunks/node-C4oKFSpd.js`, класс `AcpClient`).

## 1. «Devin и внешние агенты получают инструменты M Code» — это ACP-мост

M Code умеет **быть клиентом другого агента** по протоколу ACP (Agent Client
Protocol). Не MCP, не HTTP-обёртка — ACP поверх stdio: M Code запускает бинарь
внешнего агента дочерним процессом и говорит с ним JSON-RPC.

Механика (по коду):

1. **Спавн:** `spawnChild({command: <binary>, args: await acpArgs(cfg.args), cwd, env: {...FORCE_COLOR:0, CI:"true"}})`.
   Для `opencode-cli` аргументы — `acp` (логин — `acp --login`); для `devin-cli` — `acp`
   (логин — `auth login`).
2. **Рукопожатие:** `initialize` с `clientCapabilities.session.compaction`, `info: {name:"mcode", title:"M Code"}`.
3. **Что M Code читает из ответа:** `agentCapabilities.loadSession`,
   `agentCapabilities.sessionCapabilities.resume`, **`agentCapabilities.mcpCapabilities.http`**.
4. **Раздача своих инструментов:** если агент объявил `mcpCapabilities.http === true`,
   M Code поднимает HTTP MCP-сервер со своими инструментами и передаёт его в
   `session/new` (и в `session/load|resume`) как:
   `mcpServers: [{ type: "http", name: <name>, url: <url>, headers: [...] }]`.
   Если агент **не** объявил http — движок пишет fault:
   «`<binary> acp does not declare MCP over HTTP; M Code tools are not offered to it`»,
   и агент работает без инструментов M Code.
5. **Именование инструментов зависит от адаптера:** `opencode-cli` → `{server}_{tool}`;
   `devin-cli` → вызов `mcp_call_tool` с `server_name`/`tool_name`;
   для CLI-класса Claude/Codex — `mcp__{server}__{tool}`.
6. **Восстановление хода:** если агент умеет `loadSession` — сессия поднимается через
   `session/load`, иначе `session/resume`. Не умеет ни того, ни другого — отказ
   с причиной «declares neither loadSession nor sessionCapabilities.resume».
7. **Прочее из кода:** idle-таймаут 15 минут (`AGENT_IDLE_MS`), режимы
   (`build`/`plan` для OpenCode, `accept-edits`/`plan` для Devin), повторы по
   маркерам stderr (`inference::retry`, `affogato::agent::control_loop` у Devin),
   «заброшенные» сессии (`forsaken`) после молчащего хода.

### Таблица провайдеров-адаптеров в 1.7.26
| Провайдер | Бинарь | Протокол | Режимы | Инструменты M Code |
|---|---|---|---|---|
| `opencode-cli` | `opencode` | ACP | build / plan | `{server}_{tool}` |
| `devin-cli` | `devin` | ACP | accept-edits / plan | `mcp_call_tool` |
| `codex-cli` | `codex` | **недоступен** («нет машинного интерфейса, подписка — провайдер `chatgpt`») | — | — |

Замечание к changelog: в 1.7.25 написано «встроенный провайдер OpenCode снят», но
в сборке 1.7.26 адаптер `opencode-cli` **присутствует** и стартует (наш лог
09.12: `opencode-cli.models.refresh_failed`). Расхождение changelog ↔ код —
фиксировать фактом, не строить на нём выводов.

### Живая проба нашего OpenCode (09.12.2026)
`opencode acp` (наш CLI v2.5.0) на `initialize` отвечает:

```
agentCapabilities:
  loadSession: true
  mcpCapabilities: { http: true, sse: false }
  promptCapabilities: { embeddedContext: true, image: true }
  sessionCapabilities: { additionalDirectories, close, delete, fork, list, resume }
authMethods: [{ id: "opencode-login" }]
agentInfo: { name: "OpenCode", version: "2.5.0" }
```

**Значит: OpenCode годится в внешние агенты M Code по ACP и получает инструменты
M Code** (поиск, правка, задачи) — механизм двусторонний, а не «M Code только
рядом». Ограничение сейчас одно: список моделей адаптер берёт командой
`opencode models --verbose`, которой в нашем CLI нет → провайдер показывает ноль
моделей и в UI сессию на нём не поднять. Сам ACP-путь при этом рабочий.

Варианты, если понадобится вести OpenCode из M Code (не применялись):
(а) дождаться, пока вызов списка станет терпимым к отсутствию флага;
(б) объявить модели `opencode-cli` в `mcode.jsonc` вручную (если схема позволит);
(в) поднять CLI, в котором есть `models --verbose`.

### Что это значит для Корабля
- Появляется **третий способ связи двух движков** (кроме общего глобального слоя
  и переноса `.opencode → .mcode`): M Code как клиент OpenCode по ACP.
- Инструменты, которые M Code отдаёт внешнему агенту, — **свои** (поиск, правка,
  задачи), то есть у внешнего агента права M Code, а не его собственные. При
  включении сверять с нашими гейтами (Р-106/Р-108: правами не разбрасываемся).
- Это ровно то, что нужно для «управлять откуда угодно»: одна точка входа
  (M Code, в том числе с телефона) может вести сессию другого движка.

**Решение ЦУ 09.12 (ref `mcode-acp-deepdive-answer`): ACP сейчас НЕ включаем.**
Причина — права, не техника: инструменты, отданные по ACP, это права M Code на
машине. Если появится нужда — включать узко: только чтение и поиск, без правки и
без запуска команд, с явным перечнем отданных инструментов; запрос идёт через ЦУ
к владельцу, не решается на уровне отдела.

## 2. Центр уведомлений (1.7.23)

Факты из строк интерфейса сборки:
- Заголовок «Notifications», счётчики «{{count}} в журнале» и «{{count}} непрочитанных».
- **Источники журнала:** `Diagnostics`, `Engine`, `Failure`, `Window` — то есть
  фоновая диагностика движка, ошибки движка, сбои и события окна попадают в один
  журнал вместо всплывающих поверх работы.
- Действия: копирование текста («Copied» / «Copy failed»), переход в сессию
  («Go to session»).
- Типы: «Permission required» (с контекстом «сессия · проект»), «Background task
  finished», «Background task failed».

Практическая ценность для отдела: журнал — готовая точка сбора сбоев движка
(вместо чтения `mcode.log`), плюс индикатор непрочитанного на колокольчике.

## 3. Управление откуда угодно (1.7.25 «Телефон» + Remote access)

По коду и строкам интерфейса:
- Раздел «Настройки → Remote access». Строки: «iPhone / LAN», «M Code serve»,
  «Worker URL»; карточки «Connected Devices» (устройства сейчас / история /
  сессии); кнопки «Reconnect» (relay), «Refresh», «Copied».
- **Сетевой bind:** движок слушает `127.0.0.1`, и только при `remoteAccess ≠ localOnly`
  переезжает на `0.0.0.0` (функции `bindsNetworkOn` / `bindHostname`; отказ при
  попытке сетевого bind в режиме localOnly — с текстом про
  «turn remote access on (Settings → M Code CLI, или `mcode sys access lan`)»).
- **Спаривание — только с той же машины:** маршруты `/pair/qr-payload` и
  `/engine/credential` помечены `SAME_MACHINE_ONLY_ROUTES` («на той же машине»),
  то есть QR и учётные данные не выдаются по сети.
- **Через реле** — работа вне дома («Телефон. Работает вне дома через реле»,
  1.7.25); живые события — только по локальной сети («live events are LAN-only»).
- Из лога нашего старта: `engine LAN edge advertised port=4096` — движок сам
  объявляет LAN-край на порту 4096.

Вывод: «откуда угодно» = два режима — LAN (iPhone в той же сети, живые события) и
реле (вне дома, без живого потока). Права на выполнение кода даёт учётка движка,
поэтому спаривание держится локальным, а сетевой bind — осознанное переключение.

## Риски и что проверять
1. **Права внешнего агента.** Инструменты, отданные по ACP, — права M Code.
   Включать только под задачу, с нашим гейтом (Р-106/Р-108).
2. **Расхождение changelog ↔ код** (`opencode-cli` «снят», но присутствует):
   проверять по логу и коду, не по посту.
3. **Сетевой bind**: включать remote access — значит слушать `0.0.0.0`;
   учитывать при разборе «кто стучится» и при конфликтах портов.
4. **Журнал уведомлений** как источник: при жалобе владельца сначала `Engine`/`Failure`,
   потом `mcode.log`.
