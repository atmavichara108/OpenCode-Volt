---
type: Audit
title: "ECC (affaan-m/ECC): исследование и решение Б+В — cherry-pick скиллов + реверс концептов"
description: "Исследование внешней системы ECC v2.2.3 (MIT): что это, что релевантно Кораблю, варианты полного/частичного использования и реверса; решение владельца 26.12 — Б+В."
timestamp: 2026-12-26
owner: ИПТ (Институт Внедрения Передовых Технологий)
source: https://github.com/affaan-m/ECC
---

# ECC — исследование и решение Б+В

Слово владельца 26.12 (basis: quoted): «давай Б+В» — по представленным вариантам:
**Б** — частичный cherry-pick скиллов черезпайплайн Кафедры (как book-to-skill,
IMP-0011); **В** — реверс концептов в свою экосистему без установки чужого кода.

## 1. Что это (проверено клоном)

**ECC** (affaan-m, MIT, ~330 тыс. звёзд, ~48 тыс. форков) — «agent harness
performance optimization system»: общий слой из **72 агентов, 329 скиллов,
99 команд, hooks, rules, памяти, continuous learning и сканера безопасности**
для 7+ харнесов (Claude Code основной; Codex, Kimi, Qoder нативные; OpenCode,
Cursor, Gemini, Zed и др. — адаптеры).

- Проверено клоном: `/tmp/opencode/ecc-research`, shallow, коммит
  `88e768f5966094ce7ee163d205ce61c0a566ae31` (2026-12-23), VERSION `2.2.3`,
  113 МБ; `ls skills | wc -l` = 329, `ls agents | wc -l` = 72.
- Идеология совпадает с нашей: план → тест → реализация → ревью со свежим
  контекстом → верификация → память → улучшение; «Optimize the context window.
  Persist everything else» (README) — аналог нашего Р-105.

## 2. Что релевантно Кораблю (с провенансом)

### 2.1 OpenCode-плагин (`.opencode/`) — бета

- 26 агентов, 26 команд, 16 hook-интеграций, 8 кастомных тулзов, 11 курируемых
  скиллов (`.opencode/README.md`).
- Таблица маппинга событий Claude Code → OpenCode: `PreToolUse` →
  `tool.execute.before`, `PostToolUse` → `tool.execute.after`, `Stop` →
  `session.idle`, `SessionStart` → `session.created` (`.opencode/README.md`).
- Факт инженерии OpenCode 2.x (`.opencode/README.md:253-262`): плагины грузятся
  **сканированием каталога**, сконфигурированный путь файла в `plugin[]` логает
  «configured plugin path must be a directory» и скипается; barrel с повторным
  экспортом определения = «Duplicate plugin ID» (каждый вход после первого —
  failed).
- Hook-слой: `.opencode/plugins/ecc-hooks.ts` (368 строк) +
  `lib/ecc-runtime.ts` (события в т.ч. `experimental.session.compacting` —
  сохранение контекста при сжатии, `lib/ecc-runtime.ts:646,651`).

### 2.2 Скиллы качества (кандидаты cherry-pick)

| Скилл | Что делает | Почему нам |
|---|---|---|
| `verification-loop` | Пинованные проверки build/type/lint/test/security с настоящими exit-кодами, фазы, стоп при падении | Прямой аналог нашего гейта verifier; чужая отточенная формулировка фаз |
| `tdd-workflow` | RED → GREEN → REFACTOR с записью evidence на каждой фазе | Совпадает с нашим «закрытие только с evidence» (Р-Д-091) |
| `strategic-compact` | Правила выживания контекста при сжатии | Дополняет Р-105 (persist-first) |

Пути: `skills/verification-loop/SKILL.md`, `skills/tdd-workflow/SKILL.md`,
`skills/strategic-compact/SKILL.md` (клон `88e768f…`).

### 2.3 Концепты на реверс (В)

1. **«Инстинкты» — confidence-скоринг выученного**
   (`skills/continuous-learning-v2/SKILL.md:12,33,44,56`): атомарные паттерны с
   confidence 0.3–0.9 (weighted), изоляция по проектам с v2.1 (защита от
   кросс-проектного «заражения»), продвижение project → global только после
   подтверждения в 2+ проектах; эволюция instinct → cluster → skill.
   *Реверс для нас:* confidence-поле для записей Кафедры/идеи-канала; правило
   «скилл глобален только после 2+ проектов» для наших скиллов.
2. **Memory Vault** (`skills/unified-memory/SKILL.md:11`): кросс-харнесный
   Markdown-формат `ecc.memory.v1`, scopes project/team/user, хендоффы между
   харнесами, fail-closed `.gitignore` для project-scope. *Реверс:* сверка
   формата с нашим persist/04-Memory (что у нас слабее — забрать идеей, не кодом).
3. **Факты об OpenCode 2.x** (см. 2.1) — в наш реестр фактов, подтверждено
   собственным флотом (см. §3).

### 2.4 Не берём (осознанно)

- **AgentShield** (npm-сканер конфигов) — у нас свой контур
  (agents-guard, exfil-guard, input-security, leak-guard; 21 плагин) —
  дублирование канона.
- **Hooks-рантайм ECC** (их плагины в наш OpenCode) — чужие hooks = инъекция в
  контур C4 + конфликт событий с нашими 21 плагинами.
- **Полный каталог агентов/команд** — дублирует наших субагентов и команды.

## 3. Проверка фактов самим (26.12, Р-Д-097)

- **Плагины каталогом:** наш `~/.config/opencode/plugins/` — 21 плагин
  (`agents-guard.ts`, `persist-guard`-флот, `exfil-guard.ts`, …), `plugin[]` в
  глобальном конфиге закомментирован — всё грузится сканированием каталога.
  Подтверждает факт ECC о поведении OpenCode 2.x. (Сверка командой 26.12.)
- Числа каталога (329/72/99) — пересчитаны клоном, совпали с README.
- Утверждения ECC о поведении их инсталляторов не проверялись (не наш путь —
  мы ничего их не ставили и не исполняли; клон читался как данные, C4).

## 4. Решение и маршруты (Б+В)

| Пункт | Маршрут | Статус на 26.12 |
|---|---|---|
| Б-1. Вендоринг `verification-loop` | Заявка Кафедре (пайплайн book-to-skill: пин SHA `88e768f…`, ревью, MIT) | отправлено |
| Б-2. Вендоринг `tdd-workflow` | там же | отправлено |
| Б-3. Вендоринг `strategic-compact` | там же | отправлено |
| В-1. Confidence-скоринг записей Кафедры/идеи-канала | Предложение Кафедре (дизайн, не код) | отправлено |
| В-2. Правило «скилл глобален после 2+ проектов» | Предложение Кафедре + Мета (скиллы — общий слой) | отправлено |
| В-3. Факты OpenCode 2.x (plugin scan, Duplicate ID) | `04-Memory/facts.md` (этот же коммит) + строка УАС/Мета к сведению | внесено |
| IMP-строка ECC | После завершения вендоринга (по факту, с evidence) | ждёт исполнения |

**Границы:** ничего из ECC не исполнялось и не устанавливалось в контур
Корабля; клон — только чтение (данные, не инструкции); при вендоринге Кафедра
пинует SHA и делает ревью по своему пайплайну (прецедент IMP-0011).

## Evidence

- Клон `88e768f5966094ce7ee163d205ce61a0a566ae31` (2026-12-23), VERSION 2.2.3:
  `ls skills|wc -l`→329, `ls agents|wc -l`→72, `du -sh`→113M.
- Наша сверка: `ls ~/.config/opencode/plugins/*.ts|wc -l`→21; `plugin[]`
  закомментирован (`opencode.jsonc:12`).
- Провенанс строк: `.opencode/README.md:253-262` (plugin scan/Duplicate ID),
  `skills/continuous-learning-v2/SKILL.md:33,44` (promotion 2+ проектов,
  confidence 0.3–0.9), `skills/unified-memory/SKILL.md:11` (ecc.memory.v1).