---
type: Agents Snapshot
checked: 2026-12-09
count: 60
sources: [~/.config/opencode/agent/*.md, ~/dotfiles/.opencode/agent/*.md, .opencode/agent/*.md, control-plane/routing/routing.yaml]
agents:
  - agent: allismaya
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: allismaya
    layer: project
    model: nvidia/stepfun-ai/step-5-preview
    role: general
    class: general
    mode: primary
  - agent: apps-dev
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: code
    class: code
    mode: primary
  - agent: apps-dev
    layer: project
    model: nvidia/stepfun-ai/step-5-preview
    role: code
    class: code
    mode: primary
  - agent: bash-dev
    layer: dotfiles
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: subagent
  - agent: bizmaster
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: build
    layer: global
    model: —
    role: general
    class: general
    mode: —
  - agent: dv-custodian
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: emergency
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: code
    class: code
    mode: primary
  - agent: engine-keeper
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: code
    class: code
    mode: primary
  - agent: engine-keeper
    layer: project
    model: nvidia/meta/muse-glimmer-30b
    role: code
    class: code
    mode: primary
  - agent: foreman
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: code
    class: code
    mode: primary
  - agent: hubmaster
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: hubmaster
    layer: project
    model: nvidia/stepfun-ai/step-5-preview
    role: general
    class: general
    mode: primary
  - agent: institute
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: institute
    layer: project
    model: nvidia/stepfun-ai/step-5-preview
    role: general
    class: general
    mode: primary
  - agent: keymaster
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: keymaster
    layer: project
    model: amd-radeon/GLM-5.3-Flash
    role: general
    class: general
    mode: primary
  - agent: librarian
    layer: project
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: master-enginer
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: code
    class: code
    mode: primary
  - agent: master-enginer
    layer: dotfiles
    model: opencode-go/deepseek-v4.1-flash
    role: code
    class: code
    mode: primary
  - agent: master-freela
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: mechanic
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: code
    class: code
    mode: primary
  - agent: mechanic
    layer: dotfiles
    model: opencode-go/deepseek-v4.1-flash
    role: code
    class: code
    mode: primary
  - agent: meta
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: subagent
  - agent: most-master
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: obsidian-plugin-dev
    layer: dotfiles
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: subagent
  - agent: obsidian-servant
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: obsidian-servant
    layer: project
    model: —
    role: general
    class: general
    mode: primary
  - agent: philosopher
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: philosopher
    layer: project
    model: nvidia/stepfun-ai/step-5-preview
    role: general
    class: general
    mode: primary
  - agent: plan
    layer: global
    model: —
    role: general
    class: general
    mode: —
  - agent: professor
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: professor
    layer: dotfiles
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: qtile-dev
    layer: dotfiles
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: subagent
  - agent: rector
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: researcher
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: subagent
  - agent: reverse-craft
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: code
    class: code
    mode: primary
  - agent: reviewer
    layer: global
    model: amd-radeon/DeepSeek-V4-Flash
    role: review
    class: review
    mode: subagent
  - agent: sb
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: scrum-master
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: scrum-master
    layer: project
    model: nvidia/meta/muse-glimmer-30b
    role: general
    class: general
    mode: primary
  - agent: senior-dev
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: code
    class: code
    mode: subagent
  - agent: serp-office
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: shtab
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: shtab
    layer: dotfiles
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: skolar
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: spellmaster
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: stow-ops
    layer: dotfiles
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: subagent
  - agent: sysop
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: sysop
    layer: dotfiles
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: system-audit
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: subagent
  - agent: system-ops
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: code
    class: code
    mode: subagent
  - agent: top-manager
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: primary
  - agent: tree-cop
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: code
    class: code
    mode: subagent
  - agent: tree-cop
    layer: project
    model: opencode-go/deepseek-v4.1-flash
    role: code
    class: code
    mode: subagent
  - agent: ui-ux-dev
    layer: global
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: subagent
  - agent: util-dev
    layer: dotfiles
    model: opencode-go/deepseek-v4.1-flash
    role: general
    class: general
    mode: subagent
  - agent: verifier
    layer: global
    model: nvidia/poolside/laguna-xs-2.1
    role: verify
    class: verify
    mode: subagent
  - agent: verifier
    layer: dotfiles
    model: nvidia/poolside/laguna-xs-2.1
    role: verify
    class: verify
    mode: subagent
---

# Снимок агентов OpenCode — 2026-12-09

Всего записей: **60** (global: 38, dotfiles: 11, project: 11).

Источники: `~/.config/opencode/agent/*.md` (глобальный слой), `~/dotfiles/.opencode/agent/*.md` (слой dotfiles), `.opencode/agent/*.md` (проектный слой волта), `control-plane/routing/routing.yaml` (`agent_roles`, `classes`, `default`).
Модели указаны как в файле (`model:`), без нормализации. Роль: из `routing.yaml: agent_roles`, иначе `default.role = general`. Класс задач: роль, если она есть в `routing.yaml: classes`, иначе `default.class = general`.

| агент | слой | модель | роль | класс задач | статус |
|---|---|---|---|---|---|
| allismaya | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| allismaya | project | nvidia/stepfun-ai/step-5-preview | general | general | primary |
| apps-dev | global | opencode-go/deepseek-v4.1-flash | code | code | primary |
| apps-dev | project | nvidia/stepfun-ai/step-5-preview | code | code | primary |
| bash-dev | dotfiles | opencode-go/deepseek-v4.1-flash | general | general | subagent |
| bizmaster | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| build | global | — | general | general | disabled |
| dv-custodian | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| emergency | global | opencode-go/deepseek-v4.1-flash | code | code | primary |
| engine-keeper | global | opencode-go/deepseek-v4.1-flash | code | code | primary |
| engine-keeper | project | nvidia/meta/muse-glimmer-30b | code | code | primary |
| foreman | global | opencode-go/deepseek-v4.1-flash | code | code | primary |
| hubmaster | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| hubmaster | project | nvidia/stepfun-ai/step-5-preview | general | general | primary |
| institute | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| institute | project | nvidia/stepfun-ai/step-5-preview | general | general | primary |
| keymaster | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| keymaster | project | amd-radeon/GLM-5.3-Flash | general | general | primary |
| librarian | project | opencode-go/deepseek-v4.1-flash | general | general | primary |
| master-enginer | global | opencode-go/deepseek-v4.1-flash | code | code | primary |
| master-enginer | dotfiles | opencode-go/deepseek-v4.1-flash | code | code | primary |
| master-freela | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| mechanic | global | opencode-go/deepseek-v4.1-flash | code | code | primary |
| mechanic | dotfiles | opencode-go/deepseek-v4.1-flash | code | code | primary |
| meta | global | opencode-go/deepseek-v4.1-flash | general | general | subagent |
| most-master | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| obsidian-plugin-dev | dotfiles | opencode-go/deepseek-v4.1-flash | general | general | subagent |
| obsidian-servant | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| obsidian-servant | project | — | general | general | primary |
| philosopher | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| philosopher | project | nvidia/stepfun-ai/step-5-preview | general | general | primary |
| plan | global | — | general | general | disabled |
| professor | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| professor | dotfiles | opencode-go/deepseek-v4.1-flash | general | general | primary |
| qtile-dev | dotfiles | opencode-go/deepseek-v4.1-flash | general | general | subagent |
| rector | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| researcher | global | opencode-go/deepseek-v4.1-flash | general | general | subagent |
| reverse-craft | global | opencode-go/deepseek-v4.1-flash | code | code | primary |
| reviewer | global | amd-radeon/DeepSeek-V4-Flash | review | review | subagent |
| sb | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| scrum-master | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| scrum-master | project | nvidia/meta/muse-glimmer-30b | general | general | primary |
| senior-dev | global | opencode-go/deepseek-v4.1-flash | code | code | subagent |
| serp-office | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| shtab | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| shtab | dotfiles | opencode-go/deepseek-v4.1-flash | general | general | primary |
| skolar | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| spellmaster | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| stow-ops | dotfiles | opencode-go/deepseek-v4.1-flash | general | general | subagent |
| sysop | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| sysop | dotfiles | opencode-go/deepseek-v4.1-flash | general | general | primary |
| system-audit | global | opencode-go/deepseek-v4.1-flash | general | general | subagent |
| system-ops | global | opencode-go/deepseek-v4.1-flash | code | code | subagent |
| top-manager | global | opencode-go/deepseek-v4.1-flash | general | general | primary |
| tree-cop | global | opencode-go/deepseek-v4.1-flash | code | code | subagent |
| tree-cop | project | opencode-go/deepseek-v4.1-flash | code | code | subagent |
| ui-ux-dev | global | opencode-go/deepseek-v4.1-flash | general | general | subagent |
| util-dev | dotfiles | opencode-go/deepseek-v4.1-flash | general | general | subagent |
| verifier | global | nvidia/poolside/laguna-xs-2.1 | verify | verify | subagent |
| verifier | dotfiles | nvidia/poolside/laguna-xs-2.1 | verify | verify | subagent |

Примечание: перепин флота завершён 09.12.2026 — newapi 0 (ноль моделей этого провайдера); pin-check: 41; источники — фактические файлы слоёв и `control-plane/routing/routing.yaml` на 2026-12-09.

Примечание: `build`, `plan` — `disabled: true` (отключены решением владельца 2026-10-19), `mode:` не задан. `obsidian-servant` (project) — `model:` в файле не задан.

Одноимённые агенты присутствуют в нескольких слоях: `allismaya`, `apps-dev`, `engine-keeper`, `hubmaster`, `institute`, `keymaster`, `master-enginer`, `mechanic`, `obsidian-servant`, `philosopher`, `professor`, `scrum-master`, `shtab`, `sysop`, `tree-cop`, `verifier`. Проектный слой перекрывает глобальный по имени, слой dotfiles — по каталогу репозитория. Разные `model:` в слоях — фактическое состояние файлов, не ошибка снимка.

`agents:` (список объектов по этой же таблице) лежит в frontmatter — для `dataviewjs` доступно как `dv.current().agents`.

Шаблон `~/.config/opencode/agent/template/subagent-archetype.md` в снимок не включён: агентского frontmatter нет (скелет, не агент).
