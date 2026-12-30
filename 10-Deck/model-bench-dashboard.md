---
type: Dashboard
title: Дашборд моделей и агентов
description: Одна большая таблица — агенты × задачи × модели × бенчи × выводы. Источник — карточки моделей, снимок агентов, допуск и маршрутизация.
timestamp: 2026-12-09
ssot: false
sources:
  - 01-Reference/model-cards/
  - 01-Reference/agents-snapshot.md
  - control-plane/routing/admission.json
  - control-plane/routing/routing.yaml
---
	
# Дашборд: агенты × задачи × модели × бенчи × выводы

> **Что это.** Один экран: кто из агентов на какой модели, что модель показала на бенчах и к чему допущена.
> **Откуда числа.** Только из карточек моделей (`frontmatter: bench_*`, `faithfulness`, `f4`, `isolation_ok`, `cost`), снимка агентов и реестра допуска. Никаких вычисленных «на глаз» чисел: где данных нет — `—`.
> **Обновление.** Автоматически при открытии: таблица читает файлы волта заново. Чтобы обновить снимок агентов и допуск — их пишут кафедра вендоров и Ротатор.

## Легенда

| Бейдж | Значение |
|---|---|
| 🟢 PASS | strict PASS — все применимые задачи пройдены начисто |
| 🟡 PARTIAL | часть задач пройдена, допуск ограничен ролью |
| 🔴 FAIL / ERROR | провал или ошибка прогона |
| ⚪ not-benched | бенча не было — модель не проверена |
| ⛔ absent | карточки/модели нет в доступе |
| ⏳ pending | в пуле владельца, но без допуска |

Колонка **Вывод** — сводка по правилам допуска: `admitted` (пропущена), `partial` (частично, только указанные роли), `pending` (ждёт), `absent` (нет), `not-benched` (не проверялась).

Колонка **Роли**: пустой список `allowed_roles` в карточке значит «явного ограничения нет», а не «роль запрещена» — так и показано: `без ограничения`.

**Два случая, где серый цвет — не дефект таблицы (подтверждено кафедрой вендоров 09.12):**
- `newapi/free-general` и `newapi/free-code` — **алиасы шлюза**, а не модели: карточки на них не создаются, потому что алиас скрывает модель. Перепин агентов на реальные модели — зона Ротатора. На снимке от 09.12 агентов на алиасах **0** — перепин выполнен.
- `anymodel/cx/gpt-5.6-sol` — **мёртвый пин**: провайдер выпилен, агент ещё не перепинен.

---

```dataviewjs
// ── Источники ────────────────────────────────────────────────────────────
const VAULT = app.vault;
const mc = app.metadataCache;

// 1. Карточки моделей: provider + model → метрики
const cards = {};
for (const path of mc.getCachedFiles()) {
  if (!path.startsWith("01-Reference/model-cards/") || !path.endsWith(".md")) continue;
  const fm = (mc.getCache(path) || {}).frontmatter;
  if (!fm || !fm.provider || !fm.model) continue;
  cards[`${fm.provider}/${fm.model}`] = { ...fm, path };
}
const cardList = Object.values(cards);

// 2. Снимок агентов
const snapPath = "01-Reference/agents-snapshot.md";
const snapFm = (mc.getCache(snapPath) || {}).frontmatter || {};
const agentsRaw = Array.isArray(snapFm.agents) ? snapFm.agents : [];
const snapChecked = snapFm.checked ? String(snapFm.checked) : "—";

// 3. Допуск (admission.json) — читаем как текст и разбираем
let admission = {};
try {
  const admTxt = await VAULT.adapter.read("control-plane/routing/admission.json");
  const adm = JSON.parse(admTxt);
  for (const m of (adm.models || [])) {
    admission[`${m.provider}/${m.model}`] = m;
  }
} catch (e) { /* реестра нет — колонка просто пустая */ }

// ── Известные особые случаи (подтверждено кафедрой вендоров 09.12) ───────
// Алиасы шлюза — не модели: карточка про модель, алиас скрывает модель.
const GATEWAY_ALIASES = new Set(["newapi/free-general", "newapi/free-code"]);
// Мёртвые пины: провайдер выпилен (skip: true), агент ещё не перепинен.
const DEAD_PINS = new Set(["anymodel/cx/gpt-5.6-sol"]);

// ── Утилиты ──────────────────────────────────────────────────────────────
const BADGE = {
  admitted:     { t: "🟢 admitted",  c: "#1f7a3f" },
  partial:      { t: "🟡 partial",   c: "#8a6d00" },
  "not-benched":{ t: "⚪ not-benched", c: "#6b6b6b" },
  absent:       { t: "⛔ absent",    c: "#8a1c1c" },
  pending:      { t: "⏳ pending",   c: "#7a4b00" },
};
const badge = s => {
  const b = BADGE[s] || { t: "—", c: "#6b6b6b" };
  return `<span style="color:${b.c};font-weight:600;white-space:nowrap">${b.t}</span>`;
};
const num = v => (v === null || v === undefined || v === "" || Number.isNaN(v)) ? "—" : v;
const yes = v => v === true ? "да" : (v === false ? "нет" : "—");

// Строка метрик модели по ключу provider/model.
// resolved: "card" | "admission-only" | "none"
function metrics(key) {
  const card = cards[key];
  const adm = admission[key];
  if (card) {
    return {
      resolved: "card",
      status: card.status,
      strict: card.bench_strict === true ? "🟢 да" : (card.bench_strict === false ? "нет" : "—"),
      strictSort: card.bench_strict === true ? 1 : 0,
      pass: num(card.bench_pass),
      applicable: num(card.bench_applicable),
      pfae: [num(card.bench_partial), num(card.bench_fail), num(card.bench_error), num(card.bench_unsup)].join(" / "),
      faith: card.faithfulness ? String(card.faithfulness) : "—",
      f4: card.f4 ? String(card.f4) : "—",
      iso: card.isolation_ok === true ? "ок" : (card.isolation_ok === false ? "грязно" : "—"),
      cost: card.cost === null || card.cost === undefined ? "—" : "$" + Number(card.cost).toFixed(6),
      roles: Array.isArray(card.allowed_roles) && card.allowed_roles.length ? card.allowed_roles.join(", ") : "без ограничения",
      checked: card.checked ? String(card.checked) : "—",
      path: card.path,
    };
  }
  if (adm) {
    return {
      resolved: "admission-only",
      status: adm.status,
      strict: "—", strictSort: 0,
      pass: "—", applicable: "—", pfae: "— / — / — / —",
      faith: "—", f4: "—", iso: "—", cost: "—",
      roles: "—",
      checked: adm.checked ? String(adm.checked) : "—",
      path: null,
    };
  }
  return {
    resolved: "none",
    status: "absent",
    strict: "—", strictSort: 0,
    pass: "—", applicable: "—", pfae: "— / — / — / —",
    faith: "—", f4: "—", iso: "—", cost: "—", roles: "—",
    checked: "—", path: null,
  };
}

// ── 1. Сводка сверху ────────────────────────────────────────────────────
const st = {};
for (const c of cardList) st[c.status] = (st[c.status] || 0) + 1;
dv.paragraph(
  `**Карточек моделей:** ${cardList.length} · ` +
  Object.entries(st).map(([k, v]) => `${k} ${v}`).join(" · ") +
  `  \n**Агентов в снимке:** ${agentsRaw.length} (снимок от ${snapChecked}) · ` +
  `**строк в реестре допуска:** ${Object.keys(admission).length}`
);

// ── 2. Большая таблица: агенты ──────────────────────────────────────────
const rows = agentsRaw.map(a => {
  const rawModel = a.model ? String(a.model).trim() : "";
  const key = (rawModel && rawModel !== "—" && rawModel !== "-") ? rawModel : null;
  const m = key ? metrics(key) : metrics("");
  return {
    agent: a.agent || "—",
    layer: a.layer || "—",
    mode: a.mode || "—",
    role: a.role || "—",
    cls: a.class || "—",
    model: key || "— (не задана)",
    ...m,
  };
});

// сортировка: сначала admitted/partial, потом not-benched/absent; внутри — strict PASS
const RANK = { admitted: 0, partial: 1, pending: 2, "not-benched": 3, absent: 4 };
rows.sort((x, y) =>
  (RANK[x.status] ?? 9) - (RANK[y.status] ?? 9) ||
  y.strictSort - x.strictSort ||
  x.agent.localeCompare(y.agent) ||
  x.layer.localeCompare(y.layer)
);

function table(rows, withAgent) {
  const note = r => {
    if (r.resolved === "card") return "";
    if (GATEWAY_ALIASES.has(r.model)) return ' <span style="opacity:.7;font-size:.85em">(алиас шлюза, не модель)</span>';
    if (DEAD_PINS.has(r.model)) return ' <span style="opacity:.7;font-size:.85em">(мёртвый пин: провайдер выпилен)</span>';
    if (r.resolved === "admission-only") return ' <span style="opacity:.6;font-size:.85em">(только допуск)</span>';
    if (r.model && r.model !== "— (не задана)") return ' <span style="opacity:.6;font-size:.85em">(нет карточки)</span>';
    return "";
  };
  const head = [
    ...(withAgent ? ["Агент", "Слой", "Режим", "Роль", "Класс"] : []),
    "Модель", "Допуск", "strict PASS", "PASS / применимых",
    "PARTIAL / FAIL / ERROR / UNSUP", "faithfulness", "F4", "isolation",
    "cost", "Роли", "Дата",
  ];
  const body = rows.map(r => `<tr>
    ${withAgent ? `<td style="white-space:nowrap"><b>${r.agent}</b></td><td>${r.layer}</td><td>${r.mode}</td><td><b>${r.role}</b></td><td>${r.cls}</td>` : ""}
    <td style="white-space:nowrap">${r.path ? `<a class="internal-link" data-href="${r.path}" href="${r.path}">${r.model}</a>` : r.model}</td>
    <td>${badge(r.status)}${note(r)}</td>
    <td style="text-align:center">${r.strict}</td>
    <td style="text-align:center">${r.pass} / ${r.applicable}</td>
    <td style="text-align:center">${r.pfae}</td>
    <td style="text-align:center">${r.faith}</td>
    <td style="text-align:center">${r.f4}</td>
    <td style="text-align:center">${r.iso}</td>
    <td style="text-align:right;white-space:nowrap">${r.cost}</td>
    <td>${r.roles}</td>
    <td style="white-space:nowrap">${r.checked}</td>
  </tr>`).join("");

  return `<div style="overflow-x:auto"><table class="dataview table-view-table" style="font-size:.86em;width:100%">
    <thead><tr>${head.map(h => `<th>${h}</th>`).join("")}</tr></thead>
    <tbody>${body}</tbody>
  </table></div>`;
}

dv.header(2, "Агенты и их модели");
dv.paragraph(`Строк: ${rows.length}. Сортировка: по вердикту допуска, затем по strict PASS.`);

// группировка по роли (как в снимке: role = класс задачи)
const byRole = {};
for (const r of rows) (byRole[r.role] ||= []).push(r);
for (const role of Object.keys(byRole).sort()) {
  dv.header(3, `${role} · ${byRole[role].length}`);
  dv.raw(table(byRole[role], true));
}

// ── 3. Модели без агентов (резерв) ──────────────────────────────────────
const used = new Set(agentsRaw
  .map(a => (a.model ? String(a.model).trim() : ""))
  .filter(m => m && m !== "—" && m !== "-"));
const reserve = cardList
  .filter(c => !used.has(`${c.provider}/${c.model}`))
  .map(c => {
    const m = metrics(`${c.provider}/${c.model}`);
    return {
      agent: null, layer: null, mode: null, role: null, cls: null,
      model: `${c.provider}/${c.model}`,
      ...m,
    };
  })
  .sort((x, y) => (RANK[x.status] ?? 9) - (RANK[y.status] ?? 9) || y.strictSort - x.strictSort);

dv.header(2, `Модели без агентов (резерв) · ${reserve.length}`);
dv.paragraph("Те же метрики, но на этих моделях сейчас никто не сидит. Кандидаты в пул.");
if (reserve.length) dv.raw(table(reserve, false));

// ── 4. Выводы ───────────────────────────────────────────────────────────
dv.header(2, "Краткие выводы");

const strictOk = cardList.filter(c => c.bench_strict === true);
const admitted = cardList.filter(c => c.status === "admitted");
const partial = cardList.filter(c => c.status === "partial");
const notBenched = cardList.filter(c => c.status === "not-benched");
const faithPass = cardList.filter(c => String(c.faithfulness) === "pass");
const faithPending = cardList.filter(c => c.faithfulness === null || c.faithfulness === undefined);

dv.list([
  `**strict PASS есть у:** ${strictOk.length ? strictOk.map(c => `${c.provider}/${c.model}`).join(", ") : "ни у одной модели"}.`,
  `**Допущено полностью:** ${admitted.length ? admitted.map(c => `${c.provider}/${c.model}`).join(", ") : "нет"}.`,
  `**Допущено частично (только по ролям):** ${partial.length ? partial.map(c => `${c.provider}/${c.model} → ${(c.allowed_roles || []).join("/") || "без ограничения"}`).join("; ") : "нет"}.`,
  `**Faithfulness pass:** ${faithPass.length} из ${cardList.length}.`,
  `**Faithfulness без проверки:** ${faithPending.length} (у них — не «провал», а «не проверяли»).`,
  `**Не бенчены:** ${notBenched.length} — в работе они показываются как «нет факта», а не как плохие.`,
  `**Агентов на алиасах шлюза (newapi):** ${rows.filter(r => GATEWAY_ALIASES.has(r.model)).length} — ждут перепина на реальные модели (зона Ротатора).`,
  `**Агентов на мёртвых пинах:** ${rows.filter(r => DEAD_PINS.has(r.model)).length}.`,
]);

dv.paragraph("_Серые строки на алиасах и мёртвых пинах — честное состояние, не дефект дашборда: они погаснут сами, когда Ротатор перепинит агентов, а кафедра обновит снимок._");

// строка в резерв по классам
const byClass = {};
for (const r of rows) (byClass[r.cls] ||= []).push(r);
dv.header(3, "Кто в каком классе задач");
for (const cls of Object.keys(byClass).sort()) {
  const adm = byClass[cls].filter(r => r.status === "admitted" || r.status === "partial");
  dv.paragraph(
    `**${cls}:** всего ${byClass[cls].length}, с допуском ${adm.length}` +
    (adm.length ? ` — ${adm.map(r => `${r.agent} (${r.model})`).join(", ")}` : " — допущенных нет")
  );
}
```
