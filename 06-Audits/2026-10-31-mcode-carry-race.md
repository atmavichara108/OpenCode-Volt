---
type: Incident
title: Инцидент 2026-10-31 — ConfigInvalidError при старте M Code (гонка переноса .opencode → .mcode)
project: OpenCode-Vault
owner: Отдел «Движков» (engine-keeper), куратор — ЦУ
mandate: ЦУ letter ref mcode-config-incident (2026-10-31T00:36:07)
timestamp: 2026-10-31
---

# Инцидент: sessions.load-failed reason=ConfigInvalidError (старт M Code)

## Symptom
Владелец в приложении M Code: «Agent not found: hubmaster». Агенты на диске целы.
Поток `sessions.load-failed` в трёх стримах (`OpenCode-Vault`, `dotfiles`, `ChaT`),
всего 226 событий за один прогон.

## Repro
Старт M Code одновременно со стартовой миграцией конфигов проекта.
Лог стрима: `~/Projects/OpenCode-Vault/.mcode/logs/20261030T210858.log`
(создан 2026-10-30T21:08:58Z = 2026-10-31T00:08:58+03).
Гипотезы ЦУ перепроверены (не приняты как факт): валидность 8 JSON-конфигов,
целостность 34 агентских `.md`, чистота git обоих репо — не являются причиной.

## Root cause (подтверждено логом движка)
`~/.local/share/m-code-data/mcode/log/mcode.log` строка 8126:

```
2026-10-30T21:08:58.711Z INFO "upstream project dir carried"
from=/home/rudra/Projects/OpenCode-Vault/.opencode
to=/home/rudra/Projects/OpenCode-Vault/.mcode
carried=["agent/hubmaster.md","agent/institute.md","agent/keymaster.md",
"agent/obsidian-servant.md","agent/philosopher.md","command/accept.md",
"command/calibrate.md","command/canonize.md","command/dispatch.md","command/report.md"]
```

M Code при старте **сам физически переносит** часть `.opencode/{agent,command}` →
`.mcode/{agent,command}` (встроенная legacy-миграция). Загрузка сессий начинается
через ~0.7 с после старта переноса: сессии, привязанные к переносимым агентам
(`hubmaster` и др.), в этот миг не находят агента ни в старом, ни в новом каталоге
→ `ConfigInvalidError` → `sessions.load-failed`.

Хронология (лог стрима):
- `21:08:58.711Z` — начало переноса 10 файлов;
- `21:09:00.448Z` — первая ошибка (Δ ≈ 1.7 с);
- `21:09:16.606Z` — последняя ошибка (Δ ≈ 18 с, перенос завершён);
- далее в прогоне ошибок нет — гонка одноразовая, привязана к окну миграции.

Почему «все проекты»: миграция конфигов идёт глобально при старте приложения,
ошибки возникли в стримах OpenCode-Vault, dotfiles и ChaT одновременно.

## Fix
1. **Немедленный**: после стартового окна миграции (≈20 с) перезапустить M Code —
   агенты уже в `.mcode/agent/` (`hubmaster.md` присутствует, проверено).
   Откат удалений из `.opencode/` НЕ требуется и НЕ производился: удаления —
   часть штатной миграции (см. именованный stash `mcode/shiny-wolf`):
   «НЕ коммитить удаления».
2. **ОТОЗВАНО (слово владельца 2026-10-31, Р-049):** framing «дефект движка /
   баг M Code» снят — гонка есть следствие сосуществования двух движков (OpenCode
   и M Code — разные SDK; M Code — форк OpenCode Desktop, отсюда перенос из
   `.opencode`). Наружу через beta-канал идёт обмен артефактами и фидбек по
   поведению переноса, НЕ заявленный дефект.
3. Правок в `.mcode/` не потребовалось (Т-159 honored: зона не менялась).

## Evidence
- `~/.local/share/m-code-data/mcode/log/mcode.log:8126` — «upstream project dir carried».
- `~/Projects/OpenCode-Vault/.mcode/logs/20261030T210858.log` — 226× load-failed,
  первая `21:09:00.448Z`, последняя `21:09:16.606Z`.
- `.mcode/agent/hubmaster.md` присутствует; `.opencode/agent/` усечён
  (остались `librarian.md`, `tree-cop.md`) — соответствует carried-списку.
- `/tmp/opencode/opencode.jsonc.broken-backup` и `~/.config/mcode/opencode.jsonc`
  идентичны (diff пуст) — конфиг не является причиной.
- Наблюдение для ЦУ: `.mcode/agent/hubmaster.md` перезаписан `2026-10-31T00:41`
  (после переноса) — источник правки не установлен, требует проверки ЦУ/УАС.

## Статус
root cause установлен, fix-рекомендация выдана. Framing «дефект движка» ОТОЗВАН
(слово владельца 2026-10-31, Р-049): гонка — следствие сосуществования двух
движков (разные SDK; M Code — форк OpenCode Desktop), не заявленный баг.
Объявления канонического пути (Р-047) также отозваны; разделение слоёв —
за владельцем/УАС. Ошибка в прогоне одноразовая; новых логов после `00:09`
не обнаружено.
