---
type: Agents Snapshot
checked: 2026-12-09
count: 49
sources: [~/.config/opencode/agent/*.md, .opencode/agent/*.md, control-plane/routing/routing.yaml]
agents:
  - agent: allismaya
    layer: global
    model: newapi/free-general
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
    model: newapi/free-code
    role: code
    class: code
    mode: primary
  - agent: apps-dev
    layer: project
    model: nvidia/stepfun-ai/step-5-preview
    role: code
    class: code
    mode: primary
  - agent: bizmaster
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: primary
  - agent: build
    layer: global
    model: null
    role: general
    class: general
    mode: null
  - agent: dv-custodian
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: primary
  - agent: emergency
    layer: global
    model: newapi/free-code
    role: code
    class: code
    mode: primary
  - agent: engine-keeper
    layer: global
    model: newapi/free-code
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
    model: newapi/free-code
    role: code
    class: code
    mode: primary
  - agent: hubmaster
    layer: global
    model: newapi/free-general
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
    model: newapi/free-general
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
    model: newapi/free-general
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
    model: opencode-go/gpt-5.6-luna
    role: general
    class: general
    mode: primary
  - agent: master-enginer
    layer: global
    model: newapi/free-code
    role: code
    class: code
    mode: primary
  - agent: master-freela
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: primary
  - agent: mechanic
    layer: global
    model: newapi/free-code
    role: code
    class: code
    mode: primary
  - agent: meta
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: subagent
  - agent: most-master
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: primary
  - agent: obsidian-servant
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: primary
  - agent: obsidian-servant
    layer: project
    model: null
    role: general
    class: general
    mode: primary
  - agent: philosopher
    layer: global
    model: newapi/free-general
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
    model: null
    role: general
    class: general
    mode: null
  - agent: professor
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: primary
  - agent: rector
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: primary
  - agent: researcher
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: subagent
  - agent: reverse-craft
    layer: global
    model: newapi/free-code
    role: code
    class: code
    mode: primary
  - agent: reviewer
    layer: global
    model: newapi/free-general
    role: review
    class: review
    mode: subagent
  - agent: sb
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: primary
  - agent: scrum-master
    layer: global
    model: newapi/free-general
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
    model: newapi/free-code
    role: code
    class: code
    mode: subagent
  - agent: serp-office
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: primary
  - agent: shtab
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: primary
  - agent: skolar
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: primary
  - agent: spellmaster
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: primary
  - agent: sysop
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: primary
  - agent: system-audit
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: subagent
  - agent: system-ops
    layer: global
    model: newapi/free-code
    role: code
    class: code
    mode: subagent
  - agent: top-manager
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: primary
  - agent: tree-cop
    layer: global
    model: newapi/free-code
    role: code
    class: code
    mode: subagent
  - agent: tree-cop
    layer: project
    model: anymodel/cx/gpt-5.6-sol
    role: code
    class: code
    mode: subagent
  - agent: ui-ux-dev
    layer: global
    model: newapi/free-general
    role: general
    class: general
    mode: subagent
  - agent: verifier
    layer: global
    model: nvidia/poolside/laguna-xs-2.1
    role: verify
    class: verify
    mode: subagent
---

# Снимок агентов OpenCode — 2026-12-09

Всего записей: **49** (global: 38, project: 11).

Источники: `~/.config/opencode/agent/*.md` (глобальный слой), `.opencode/agent/*.md` (проектный слой волта), `control-plane/routing/routing.yaml` (`agent_roles`, `classes`, `default`).
Модели указаны как в файле (`model:`), без нормализации. Роль: из `routing.yaml: agent_roles`, иначе `default.role = general`. Класс задач: роль, если она есть в `routing.yaml: classes`, иначе `default.class = general`.

| агент | слой | модель | роль | класс задач | статус |
|---|---|---|---|---|---|
| allismaya | global | newapi/free-general | general | general | primary |
| allismaya | project | nvidia/stepfun-ai/step-5-preview | general | general | primary |
| apps-dev | global | newapi/free-code | code | code | primary |
| apps-dev | project | nvidia/stepfun-ai/step-5-preview | code | code | primary |
| bizmaster | global | newapi/free-general | general | general | primary |
| build | global | — | general | general | disabled |
| dv-custodian | global | newapi/free-general | general | general | primary |
| emergency | global | newapi/free-code | code | code | primary |
| engine-keeper | global | newapi/free-code | code | code | primary |
| engine-keeper | project | nvidia/meta/muse-glimmer-30b | code | code | primary |
| foreman | global | newapi/free-code | code | code | primary |
| hubmaster | global | newapi/free-general | general | general | primary |
| hubmaster | project | nvidia/stepfun-ai/step-5-preview | general | general | primary |
| institute | global | newapi/free-general | general | general | primary |
| institute | project | nvidia/stepfun-ai/step-5-preview | general | general | primary |
| keymaster | global | newapi/free-general | general | general | primary |
| keymaster | project | amd-radeon/GLM-5.3-Flash | general | general | primary |
| librarian | project | opencode-go/gpt-5.6-luna | general | general | primary |
| master-enginer | global | newapi/free-code | code | code | primary |
| master-freela | global | newapi/free-general | general | general | primary |
| mechanic | global | newapi/free-code | code | code | primary |
| meta | global | newapi/free-general | general | general | subagent |
| most-master | global | newapi/free-general | general | general | primary |
| obsidian-servant | global | newapi/free-general | general | general | primary |
| obsidian-servant | project | — | general | general | primary |
| philosopher | global | newapi/free-general | general | general | primary |
| philosopher | project | nvidia/stepfun-ai/step-5-preview | general | general | primary |
| plan | global | — | general | general | disabled |
| professor | global | newapi/free-general | general | general | primary |
| rector | global | newapi/free-general | general | general | primary |
| researcher | global | newapi/free-general | general | general | subagent |
| reverse-craft | global | newapi/free-code | code | code | primary |
| reviewer | global | newapi/free-general | review | review | subagent |
| sb | global | newapi/free-general | general | general | primary |
| scrum-master | global | newapi/free-general | general | general | primary |
| scrum-master | project | nvidia/meta/muse-glimmer-30b | general | general | primary |
| senior-dev | global | newapi/free-code | code | code | subagent |
| serp-office | global | newapi/free-general | general | general | primary |
| shtab | global | newapi/free-general | general | general | primary |
| skolar | global | newapi/free-general | general | general | primary |
| spellmaster | global | newapi/free-general | general | general | primary |
| sysop | global | newapi/free-general | general | general | primary |
| system-audit | global | newapi/free-general | general | general | subagent |
| system-ops | global | newapi/free-code | code | code | subagent |
| top-manager | global | newapi/free-general | general | general | primary |
| tree-cop | global | newapi/free-code | code | code | subagent |
| tree-cop | project | anymodel/cx/gpt-5.6-sol | code | code | subagent |
| ui-ux-dev | global | newapi/free-general | general | general | subagent |
| verifier | global | nvidia/poolside/laguna-xs-2.1 | verify | verify | subagent |

Примечание: `build`, `plan` — `disabled: true` (отключены решением владельца 2026-10-19), `mode:` не задан.

Одноимённые агенты (`allismaya`, `apps-dev`, `engine-keeper`, `hubmaster`, `institute`, `keymaster`, `obsidian-servant`, `philosopher`, `scrum-master`, `tree-cop`) присутствуют в двух слоях: проектный слой перекрывает глобальный по имени. Разные `model:` в слоях — фактическое состояние файлов, не ошибка снимка.

`agents:` (список объектов по этой же таблице) лежит в frontmatter — для `dataviewjs` доступно как `dv.current().agents`.

Шаблон `~/.config/opencode/agent/template/subagent-archetype.md` в снимок не включён: агентского frontmatter нет (скелет, не агент).
