---
name: decision-queue
description: Очередь решений — создать, показать, закрыть карточку дилеммы. Использовать, когда доступ заблокирован, маршрут не найден (UNROUTABLE), нужна приёмка или просят «/decisions».
---

# Decision Queue Skill

Manage persistent dilemma cards for permission conflicts, UNROUTABLE routes, acceptance gates, and high-risk decisions.

## When to use

- `permission.asked` event (tool blocked, needs approval)
- `UNROUTABLE` route conflict (no clear agent/capability)
- Acceptance gate issue (verifier/reviewer disagreement)
- High-risk decision (system-ops, force push, destructive git)
- User explicitly asks `/decisions`

## Storage

**Current (canonical):** `control-plane/decision-queue/` (JSON files, append-only).
Schema: `control-plane/decision-queue/SCHEMA.md`.

**Future (optional):** `~/.local/state/opencode/decision-queue/` — XDG-compliant user state path. Currently blocked by external_directory permissions. Requires explicit allow in global config. Not active.

## Workflow

### 1. Create decision card

Filename: `YYYY-MM-DD-<slug>.json` in `control-plane/decision-queue/`.

Use schema from `control-plane/decision-queue/SCHEMA.md`:
- `id`: unique identifier
- `status`: pending|approved|rejected|deferred|resolved
- `risk`: low|medium|high|critical
- `source.trigger`: permission.asked|tool.blocked|unroutable|acceptance.gate|manual
- `dilemma.title`: short human-readable title
- `dilemma.context`: one-line context (no secrets)
- `dilemma.options`: array of {id, label, pros, cons}
- `dilemma.recommendation`: option id
- `dilemma.reason`: brief rationale (no chain-of-thought)
- `stop_condition`: when to auto-close

### 2. List decisions

```bash
# List pending decisions (using python3 for JSON parsing)
for f in control-plane/decision-queue/*.json; do
  python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print(f\"{d['id']} [{d['status']}] [{d['risk']}] {d['dilemma']['title']}\")" "$f"
done

# Show full card
python3 -m json.tool control-plane/decision-queue/<id>.json
```

### 3. Resolve decision

Update card:
- Set `status`: approved|rejected|deferred|resolved
- Set `resolution.choice`: option id or "deferred"/"rejected"
- Set `resolution.approved_by`: "user" or "agent:<name>"
- Set `resolution.approved_at`: ISO timestamp
- Optionally add `resolution.evidence`: link to spec/route-log

### 4. Vault projection

Append summary to `control-plane/decision-queue-log.md`:
```markdown
## YYYY-MM-DD HH:MM — <title>
- **Status:** pending|approved|rejected
- **Risk:** low|medium|high|critical
- **Options:** A, B, C
- **Recommendation:** A
- **Resolution:** <choice> by <approved_by> at <approved_at>
```

## Constraints

- **No secrets, no full prompts** — metadata only
- **Append-only** — never delete, only update status
- **Short reason** — no chain-of-thought
- **Bounded** — archive resolved cards older than 30 days

## [проверить]

- Runtime hook integration (automatic card creation on permission.asked) not confirmed
- Fallback: manual creation via `/decisions new` or agent-initiated

## Runtime integration (T-132, 2026-09-05)

**Plugin:** `/home/rudra/dotfiles/opencode-global/.config/opencode/plugins/decision-queue-hook.ts`

**Hook:** `permission.ask` and event catch-all are implemented; live event fire remains `[проверить]`.

**Storage:** Append-only JSONL (`runtime-events.jsonl`) в:
- Canonical: `control-plane/decision-queue/runtime-events.jsonl` (если path существует)
- Fallback: structured application log only; no project-root file is created.

**Workflow:**
1. Plugin автоматически создаёт metadata-only card на permission events
2. Card сохраняется в JSONL (append-only)
3. User reviews manual JSON cards via `/decisions list`; runtime JSONL remains separate until projection is implemented.
4. User resolves via `/decisions resolve <id> <choice>` (требует explicit confirmation)

**Constraints:**
- Metadata-only: no prompt content, no tool output, no secrets
- Append-only: never delete, only append
- No shell/git/network/file edit actions
- No card resolution, no commit/push

**Smoke test:** `control-plane/decision-queue-smoke-test.mjs` (shared pure helpers, no live runtime required).

**Integration layer:** plugin JSONL and manual JSON cards remain separate; JSONL projection is future work and is not claimed.
