# Handoff — 2026-06-21

## Current state

The `lab` CLI has been significantly expanded with clock, executor, budget, and MCP server capabilities. The Devin Web integration documentation and Lab Clock design are complete.

## What was implemented today

### 1. Lab Clock (cli/src/main.rs)
- `clock` module: zero-dependency UTC time (`UtcInstant`, RFC3339), ported from ActGraph.
- `lab clock now` — print UTC time.
- `lab clock tick` — one-shot: reads `logline_acts` for scheduled acts whose `when <= now`, writes `queued` records to ledger, populates `~/.lab/queue/`.
- `lab clock daemon [seconds]` — background loop (default 60s).
- `lab clock backfill --from <t> --to <t>` — recover missed beats.
- `lab queue [n]` — list local queue files.

### 2. Lab Executor (cli/src/main.rs)
- `lab executor run` — pops one queue item, checks ACU budget, runs `devin -p <prompt>`.
- `lab executor daemon [seconds]` — background loop consuming queue.
- **Budget check**: reads `~/.lab/budget.json`, refuses if `remaining < needed_acu`, writes `budget_exhausted` Ghost.
- **Pause switch**: `~/.lab/PAUSE` stops new executions.
- **ACU tracking**: `record_acu_spent()` updates budget after each run.

### 3. ACU Budget (cli/src/main.rs)
- `lab budget` — shows `daily_acu_max` (default 20), `spent_today`, `remaining`, `last_reset`.
- Auto-resets at `reset_hour_utc` (default 0 UTC).
- Budget file: `~/.lab/budget.json`.

### 4. MCP Server (cli/src/main.rs)
- `lab mcp --read-only` — runs MCP server over stdio (JSON-RPC 2.0).
- Tools exposed:
  - `lab.read` — query `logline_acts` via PostgREST.
  - `lab.tail` — last n acts.
  - `lab.clock_now` — current UTC time.
  - `lab.budget` — ACU budget state.
  - `lab.queue` — local execution queue.
- Tested: `initialize`, `tools/list`, `lab.clock_now` all respond correctly.

### 5. Documentation
- `14_LAB_ACP_AGENT_PLAN.md` — ACP agent plan referencing the clock.
- `15_LAB_CLOCK.md` — full clock design + implementation status.
- `16_LAB_PRODUCTION_RUNBOOK.md` — from first week to 24/7 operation.

## Files touched
- `cli/src/main.rs` — all new code (clock module, budget, executor, MCP server).
- `00_STRUCTURE.md` — updated file counts and new docs.

## Known limitations
- `lab executor` passes playbook macros literally to `devin -p`; macros like `!lab_read_first` only expand in Devin Web, not CLI headless.
- The MCP server is read-only; no write tools yet.
- The executor does not yet write a `done` act itself; relies on Devin session output.

## Next steps suggested by user
1. Implement `lab schedule --at <time> ...` helper for creating scheduled acts.
2. Create `launchd` LaunchAgents for `lab-clock` and `lab-executor`.
3. Build local GitHub/Linear/Slack bridges (write-only to ledger).
4. Eventually build `lab-acp` ACP agent for richer Devin Desktop integration.
5. Keep Devin Web UI for visibility/playbooks, but avoid expensive automations/schedules.

## What the user wants
- A Lab that runs 24/7 with calendar prepared one week in advance.
- Use Devin Web UI (free visibility) + local clock/executor (cheap execution).
- MCP server gives Devin Web read access to the Lab ledger at no ACU cost.
- ACU budget guards against runaway costs.
