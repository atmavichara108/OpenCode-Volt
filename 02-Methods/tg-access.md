---
type: Method
title: "Доступ к Telegram: один вход, ключ у брокера"
description: "Единственный разрешённый способ читать и отправлять в каналы Telegram; чем заменить «свой клиент» и как опознать сбой по строке ошибки."
timestamp: 2026-12-02
---
# Доступ к Telegram: один вход, ключ у брокера

Метод описывает **единственный** путь к каналам. Всё, что не описано здесь, —
самодеятельность, которая уже один раз убила все каналы (02.12.2026).

## Принцип (одна строка)

Один вход на аккаунт; файл авторизации открывает **только** служба `tg-broker`;
все потребители (отправка, чтение, сторожа) ходят к ней через локальный сокет и
ключ не трогают.

## Почему нельзя иначе

Telegram убивает ключ навсегда, если видит его с двух концов
(`AuthKeyDuplicatedError`). Копия файла сессии = второй конец. До 02.12.2026
ключ копировался в `*-guard.session` и профили; итог — мёртвыми были все четыре
профиля, сторож портала набрал 4319 перезапусков. Восстановлению ключ не
подлежит: нужен новый вход владельца.

## Каналы (единственный реестр)

| Профиль | Чат | Куда пишем | Кого будит сторож | Журнал |
|---|---|---|---|---|
| `ssa` | -1004481532605 | топик 33 | Control top | `~/.local/state/ssa-tg/guard-journal.jsonl` |
| `serp` | -1004481532605 | топик 186 | Control top | `~/.local/state/serp-tg/journal.jsonl` |
| `dv` | -1003818507530 | топик 1399 | «Пространство AllIs Maya» | `~/.local/state/dv-tg/journal.jsonl` |
| `portal` | -1003786610623 | весь чат | «Пространство AllIs Maya» (sid в юните) | `~/.local/state/portal-tg/guard-journal.jsonl` |
| `trademind` | -1003606744594 | весь чат | TradeMind (sid в юните) | `~/.local/state/trademind-tg/journal.jsonl` |

Чат **не выбирается вручную и не угадывается**: он берётся из профиля
(`TG_PROFILE`). Неизвестный профиль — отказ до сети.

## Отправка

```
TG_PROFILE=portal python3 ~/dotfiles/scripts/.local/bin/tg-send.py \
  --reply-to 458 --format plain "текст"
```

- текст — позиционный аргумент (не `--text`), либо `--file путь`;
- `--format md|plain` (умолчание `md`); при сбое разметки уходит `plain`, сообщение не теряется;
- `--reply-to ID` — ответ тегом; `--topic N` — обязателен для форум-профилей (`ssa`, `serp`, `dv`), для `portal`/`trademind` не нужен;
- `--dry-run` — показать исходный и «сетевой» текст плюс план разметки, ничего не отправляя. **Перед первой отправкой в новый канал — всегда dry-run.**

Проверено фактом 02.12: dry-run печатает `SOURCE TEXT` / `WIRE TEXT` /
`ENTITIES PLAN`; живая отправка пишет в журнал `action: sent, msg_id: N,
via: broker`.

## Чтение

```
TG_PROFILE=portal python3 ~/dotfiles/scripts/.local/bin/tg-read.py --limit 5 --no-save
TG_PROFILE=serp   python3 ~/dotfiles/scripts/.local/bin/tg-read.py --topic 186 --limit 10
```

- вывод — JSON-строки `{id, topic, date, from, text}`;
- `--since-id` перекрывает маркер разово, `--no-save` не двигает маркер;
- форум-профили требуют явный `--topic`; `portal`/`trademind` читают весь чат.

Проверено фактом 02.12: `tg-read` по каждому из пяти каналов вернул сообщения
через брокера (`через брокер` в stderr).

## Программно (внутри агентского кода)

```python
import sys; sys.path.insert(0, "/home/rudra/dotfiles/scripts/.local/bin")
import tg_broker_client as bc

bc.available()                       # True/False — есть ли живой брокер
bc.call("whoami")                    # {'ok': True, 'username': 'AllIsMaya', ...}
bc.call("read",  profile="serp", target=186, limit=20, min_id=0)
bc.call("send",  profile="portal", target="chat", text="...", reply_to=458)
bc.call("topics", profile="ssa")
bc.call("admins", profile="portal", chat=-1003786610623)
for ev in bc.watch(profile="ssa", target=33):   # поток событий
    ...
```

`target`: для форум-профиля — id топика (int), для `portal`/`trademind` —
строка `"chat"`. Ответ всегда `{"ok": bool, ...}`; при `ok=False` — поле
`error`.

## Сторожа (push-каналы)

- Ядро — `tg-watch.py`; форки (`portal/serp/dv/trademind-tg-guard.py`) — свои
  файлы, работают через шим `tg_broker_shim.py`, который подменяет
  `telethon.TelegramClient` на клиент брокера.
- Шим ставится при импорте ядра: если брокер не отвечает — сторож **честно
  останавливается**, копию сессии не делает.
- Адрес зова задаётся **только в юните** (`TG_WAKE_SESSION_ID` /
  `TG_WAKE_SESSION_TITLE` / `DV_WAKE_SESSION_TITLE` / `TRADEMIND_SESSION_ID`).
  В коде умолчаний нет: без адреса `wake_coord` возвращает `failed`
  («адрес зова не задан») и никого не будит.
- Свой сторож не писать заново: форк отличается только профилем и адресом зова.

## Запрещено (жёстко)

1. Открывать, копировать, «переобувать» `~/.local/state/tg-auth/account.session`.
2. Создавать `*.session` в профилях, `*-guard.session`, «второй вход» копией
   (`tg-reshoe.py` отказывает конструктивно).
3. Подключать `telethon.TelegramClient` напрямую к файлу сессии.
4. Запускать сторож вручную без окружения юнита (разбудит не того; адрес зова
   теперь обязателен, но привычку не заводить).
5. Гадать чат/профиль: профиль выбирается именем канала, чат — из профиля.

## Опознание сбоя по строке

| Строка | Что значит | Что делать |
|---|---|---|
| `{'ok': False, 'error': "OperationalError('database is locked')"}` | файл сессии открыт кем-то в обход брокера | найти держателя (`/proc/*/fd` → `account.session`), остановить, перезапустить брокера |
| `tg-watch: ключ у брокера — Telethon-клиент заменён на шим` | норма | ничего |
| `tg-watch: ключ не у брокера — стоп (копии сессии запрещены)` | брокер не поднят | `systemctl --user status tg-broker` |
| `('failed', 'адрес зова не задан…')` | у юнита нет адреса зова | задать `Environment=...` в юните, `daemon-reload` |
| `AuthKeyDuplicatedError` | ключ убит копиями, восстановлению не подлежит | вход владельца: `tg-login.py` (пишет в канонический файл) |
| `wake: catchup` в журнале | сообщение дошло периодической сверкой | норма; push-события теряются (INC-23), задержка до 20 с |

## Диагностика в пять шагов

1. `systemctl --user status tg-broker` — служба жива, перезапусков ноль.
2. `bc.call("whoami")` — отвечает `@AllIsMaya` и список каналов.
3. Кто держит файл сессии: перебор `/proc/*/fd` → `account.session`; должен быть ровно один PID — брокер.
4. `systemctl --user status` пяти сторожей — `active`, `NRestarts=0`.
5. `tail` журнала сторожа — последняя строка с `from`, `wake`.

## Где лежит код

- служба: `~/.config/systemd/user/tg-broker.service` → `~/dotfiles/systemd/.config/systemd/user/tg-broker.service`
- брокер: `~/dotfiles/scripts/.local/bin/tg-broker.py`
- клиент: `tg_broker_client.py`; шим: `tg_broker_shim.py`
- профили/пути: `tg_profile.py`
- вход владельца: `tg-login.py`
- ядро сторожей: `tg-watch.py`; форки: `{portal,serp,dv,trademind}-tg-guard.py`

## История изменения

- **02.12.2026** — ключ копировался в 6+ файлов, все каналы мертвы
  (`AuthKeyDuplicated`). Введены: брокер как единственный владелец ключа,
  шим для сторожей, запрет копий, явный адрес зова в юнитах (Р-Д-054).
