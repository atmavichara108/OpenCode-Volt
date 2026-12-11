---
type: Method
status: stable
tags: [method, git, concurrency, worktree, isolation]
---

# Git Worktree Isolation — многопоток без спутанных коммитов

## Применимость (критерии пригодности)

Перед применением метода прогони задачу через рубрику семи критериев
пригодности (см. [[fail-fast]]): эффективность, применимость, эволюция,
жизнестойкость, воспроизводимость, универсальность, антихрупкость.
Двустороннее правило владельца: метод, релевантный задаче, применяется
безусловно и безупречно — целиком, со всеми шагами и гейтами, без выборочных
пропусков и вольностей; метод, не релевантный задаче, не применяется вовсе.
Напоминание владельца не требуется.

## Проблема

Несколько сессий (M Code + OpenCode TUI + субагенты) пишут в **одно** рабочее
дерево `main` одновременно. Итог: грязное дерево, где работы несвязанных
сюжетов лежат кучей, один агент затирает другого, `main` расходится с origin
(в Vault был дубль коммита с разными хэшами — следствие работы в двух
инструментах). Конвенции это не лечат — лечат машины: каждый поток в своей
ветке/worktree, сборка происходит мержем, а не прямыми коммитами.

## Имя канонической ветки (факт vs код, Р-Д-096)

В тексте ниже и в канонах Корабля пишется `main`, но **источник правды — имя ветки
в самом репозитории** (в PermaPark, например, `master`; в волте — `main`). Перед
работой: `git branch --show-current` / `git symbolic-ref refs/remotes/origin/HEAD`.
Текст метода читается как «главная ветка репозитория», не как литерал `main`.

## Конвенция веток на несколько сессий (образец внедрения)

Проект с несколькими сессиями в одном каталоге: PermaPark —
`/home/rudra/Projects/permapark/docs/conventions/git-branches.md`
(ветка принадлежит сессии, замок, именованный stash `foreign:`) и инструмент
`/home/rudra/Projects/permapark/tools/branch-guard.py`. Прочие проекты с тем же
узором берут эту конвенцию как образец; плагин `tree-hygiene` должен уважать
замок проекта (мандат ИЦ 11.12).

## Правила (обязательные, держит pre-commit hook в Vault)

1. **Один поток = одна ветка `task/<slug>`** (или `feat/<slug>`). Коммит прямо
   в `main`/`master` запрещён хук-ом `05-Templates/pre-commit-check.sh` —
   только merge или явный `ALLOW_MAIN=1`.
2. **Стартуй от свежего `origin/main`**: сначала `git fetch origin main`, затем
   `git switch task/<slug>` только если ветка уже создана от актуального base;
   для новой ветки явно укажи источник: `git switch -c task/<slug> origin/main`.
   Не создавай task-ветку от случайного текущего `HEAD`.
3. **Горячие файлы** (`TASKS.md`, `04-Memory/active-context.md`,
   `tools/ecosystem-map/registry.json`, `00-INDEX.md`) — править только через
   жёсткий flock-lease: `python3 tools/peers/peer_lease.py run --file F --timeout 10 -- <cmd>`.
   Прямой `edit` на эти файлы гейтится в `ask` (см. [[#принуждение-edit-гейты]]).
   Не взял лок за таймаут → НЕ пишешь.
4. **Перед слиянием в main** — `tools/verify-cache/verify.py --git` (грязное
   дерево + защищённая ветка) и разрешённые конфликты.

## Признаки, что ты в грязном дереве (стоп-сигналы)

- `git status` на `main` показывает `M`-файлы, которых ты не делал → не
  коммить их вместе со своими, они принадлежат чужому потоку.
- Merge-конфликт-маркеры `<<<<<<<` в staged → разреши, не коммить как есть.
- `git branch -vv` видит `main` «впереди N, позади M» → divergence, не
  force-push, не rollback; сначала сверить с человеком.

## Worktree-per-session (сильнейшая форма)

### Обязательный permission preflight

До `git worktree add` вычисли абсолютный путь target и сверь его с эффективным
`external_directory` allowlist текущего проекта и агента, учитывая порядок
правил и все последующие deny (в том числе секретные паттерны). Если target не
разрешён или соответствие неоднозначно — остановись с `BLOCKED`; worktree не
создавай. Не обходи deny переносом/переименованием target.

Полная изоляция, когда у каждого первичного потока — свой checkout:

```bash
# создать изолированный worktree под новую ветку
git fetch origin main
git worktree add -b task/<slug> ../<project>-tasks/<slug> origin/main
# работать внутри него — сборка задач идёт в отдельной папке,
# чужие файлы физически недоступны и затирание невозможно
cd ../<project>-tasks/<slug>
# по завершении — закоммитить, вернуться, слить в main, убрать worktree
git switch main && git merge --no-ff task/<slug>
git worktree remove ../<project>-tasks/<slug>
```

M Code умеет это для субагентов нативно: `task { worktree: true }` запускает
каждого субагента в изолированном worktree. Для первичных сессий — запускать
их из отдельного worktree вручную (см. карту ниже).

## Карта текущих worktree-веток (создано 2026-09-18)

| Ветка | Сюжет |
|-------|-------|
| `review/pipboy-2026-09-18` | фикс 2 багов pip-boy (review) |
| `task/specs-migration-2026-09-18` | миграция 06-Specs/ → docs/specs/ + control-plane/ |
| `task/agent-infra` | git-гигиена: pre-commit gate, `peer_lease.py`, `verify.py --git` |
| `task/dotfiles-wip-2026-09-18` | dotfiles WIP (конфиги, плагины, агенты) |
| `task/serp-wip-2026-09-18` | serp WIP (агенты + opencode.json) |
| `task/androidos-wip-2026-09-18` | AndroidOS PA MVP skeleton (пуш — вручную изнутри) |
| `snapshot/2026-09-18-worktree` | полный слепок грязного Vault-дерева |

Все ветки выкачиваются на любом узле: `git fetch origin && git switch <ветка>`.

## Принуждение (edit-гейты)

Два активных слоя:

**1. edit-гейты в конфигах** — прямой `edit` на hot-files переведён в `ask`
(вносится вручную в глобальные конфиги):
```json
"edit": { "*": "allow", "**/TASKS.md": "ask", "**/00-INDEX.md": "ask",
          "**/active-context.md": "ask", "**/registry.json": "ask", "**/AGENTS.md": "ask" }
```

**2. Плагин `main-protector.ts`** (глобальный, `tool.execute.before`) —
неотвратимый runtime-гейт на уровне любого инструмента:
- блок `git commit` в защищённой ветке `main`/`master`, кроме merge;
- блок edit/write на hot-files находясь в `main`;
- fail-open на ошибках git-разведки (не ломает легитимную работу);
- аварийный обход `ALLOW_MAIN=1` для осознанных release.

Это закрывает «бегать за агентами»: правило живёт в рантайме, а не в памяти
модели. Расширение зоны защиты — список `HOT_FILES` в плагине.

## Восстановление / спасение

- Грязное дерево каждого проекта застраховано резервной копией rsync в
  `/tmp/mcode/<project>-backup-<stamp>/tree/` + `git bundle` всей истории.

## Связанные

- Механизмы: [[05-Templates/pre-commit-check]], `tools/peers/peer_lease.py`,
  `tools/verify-cache/verify.py`.
- Питает: [[multi-agent-pipeline]] (изоляция потока = изоляция агента).