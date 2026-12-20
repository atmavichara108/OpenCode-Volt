# apps-registry — реестр сторонних приложений Отдела «Приложений»

Канон (человек и машина): `01-Reference/apps-registry.md` — человекочитаемый реестр (schema `apps-registry/1.0`, строки APP-NNN); этот каталог — interactable слой.

## Доступ

```bash
python3 ~/Projects/OpenCode-Vault/tools/apps-registry/apps-registry.py list
python3 ~/Projects/OpenCode-Vault/tools/apps-registry/apps-registry.py show APP-001
python3 ~/Projects/OpenCode-Vault/tools/apps-registry/apps-registry.py check
```

`check` — только чтение входов; пишет `~/.local/state/apps-registry/last-check.json` (своё состояние), не меняет реестр, не шлёт писем. Коды: 0 — все machine-checkable поля совпали; 2 — есть расхождение; 1 — ошибка чтения входа.

## Служба

`apps-registry.service` / `.timer` — копия в `~/.config/systemd/user/`, раз в сутки (Persistent). Сторожит только проверяемые факты: наличие файлов, `pacman -Q`, `systemctl --user is-enabled/is-active`. Не имеет прав и не делает выводов за человека: статус/модификации в реестре правятся только с evidence и отчётом.

