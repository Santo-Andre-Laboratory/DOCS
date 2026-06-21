# Lab ACP Agent Plan

## Goal

Replace expensive Devin Web Automations and Scheduled Sessions with a local, ledger-triggered execution layer. The trigger is the Lab's own memory: LogLine acts whose `when` field is scheduled. Execution happens via Devin Desktop/CLI only when the ledger says it is time, and only on the local machine that is running.

## Core idea

> The ledger is the scheduler. The clock is the UTC ruler. Devin is the engine. The agent is the bridge.

Instead of paying Devin Cloud to poll external services 24/7, we run a tiny local clock (`lab clock`) that advances a UTC-synchronized ruler over our own Supabase table (`logline_acts`). When the ruler touches an act whose scheduled `when` has arrived, the clock places it in a local execution queue. A separate executor (`lab executor` or `lab-acp`) consumes the queue and runs the act. Neither the clock nor the bridges run Devin; they only write to the ledger.

## Why this is cheaper

- No Devin Web Automation runs waiting for external events.
- No always-on Devin Web Scheduled Sessions.
- Only one Devin Desktop/CLI session per scheduled act, at the moment it is due.
- The local machine decides when to wake Devin, not a cloud scheduler.
- External events (GitHub, Linear, Slack) are first registered as cheap Lab memory by the local daemon or by the CLI; they do not start a Devin session unless the act is complete and ready to activate.

## Architecture

```text
┌─────────────────┐         ┌──────────────────┐
│ External event  │────────▶│ local ingress    │
│ (GitHub/Linear/ │         │ bridge (script,  │
│ Slack/webhook)  │         │ webhook, LaunchAgent)│
└─────────────────┘         └──────────────────┘
                                       │
                                       │ memory-register
                                       ▼
                              ┌──────────────────┐
                              │ public.logline_acts  │
                              │ (single ledger)  │
                              └──────────────────┘
                                       │
                                       │ poll every minute
                                       ▼
                              ┌──────────────────┐
                              │ lab-scheduler    │
                              │ (local daemon)   │
                              └──────────────────┘
                                       │
                                       │ when due + complete
                                       ▼
                              ┌──────────────────┐
                              │ devin -p "..."   │
                              │ (CLI headless)   │
                              └──────────────────┘
                                       │
                                       │ launches ACP session
                                       ▼
                              ┌──────────────────┐
                              │ lab-acp agent    │
                              │ (Devin Desktop)  │
                              └──────────────────┘
                                       │
                                       │ writes output
                                       ▼
                              ┌──────────────────┐
                              │ evidence-closure │
                              │ or memory-register│
                              │ in logline_acts  │
                              └──────────────────┘
```

## Components

> The clock is the metronome; the executor is the musician. See `15_LAB_CLOCK.md` for the full clock design.

### 1. `logline_acts` scheduled acts

A scheduled act is a LogLine receipt with:

- `did`: one of `schedule_target`, `route_to_devin`, `memory_register`, `github_event`, `linear_event`, `slack_event`, `webhook_event`.
- `when`: ISO 8601 timestamp in the future or a cron-style repeat marker in `aux`.
- `aux.target_process`: the process contract to activate when due.
- `aux.target_content_hash`: the content record to route/execute.
- `aux.playbook_id` or `aux.playbook_macro`: the playbook to run inside the session.
- `aux.idempotency_key`: prevents duplicate activation.
- `aux.status`: `scheduled`, `ready`, `activated`, `done`, `ghost`.

### 2. `lab-scheduler` (local daemon)

A small Rust or Python process that runs on each Lab box (lab-256, lab-512, lab-8gb) that should execute scheduled work.

Responsibilities:

- Poll `logline_acts` for `did=schedule_target` (or other scheduler-related `did`) where `when` is due and `aux.status` is `scheduled` or `ready`.
- Check that the target content record is complete (field rules, required AUX, process contract).
- Lock the act to prevent duplicate activation across boxes (e.g., by updating `aux.status` to `activated` with `who=this_box`).
- If complete, start a Devin CLI session with the right playbook.
- If incomplete, write a `memory-register` Ghost record explaining what is missing and mark the scheduled act as `ghost`.

Configuration:

- `~/.lab/scheduler.env` with `SUPABASE_URL`, `SUPABASE_SERVICE_KEY`, `DEVIN_BIN`, `LAB_BOX_ID`.
- Runs as a LaunchAgent on macOS (`~/Library/LaunchAgents/com.minilab.lab-scheduler.plist`).
- Polling interval: 60 seconds.

### 3. Devin CLI headless trigger

```bash
# Example scheduler command
lab scheduler run --due-hash <content_hash>
```

The scheduler invokes:

```bash
devin -p "!lab_read_first
Run process <target_process> for content_hash <content_hash> using playbook <playbook_macro>. Read the target record from the Lab ledger, execute it, and produce a memory-register or evidence-closure receipt." \
  --respect-workspace-trust
```

Or, for a fully programmable experience, the scheduler invokes the `lab-acp` ACP agent directly:

```bash
lab-acp run --target-hash <content_hash>
```

### 4. `lab-acp` ACP agent

A custom ACP agent that plugs into Devin Desktop. It is launched when the scheduler asks for a session, or manually from the Devin Desktop agent picker.

Responsibilities:

- Implement ACP `initialize`, `session/new`, `session/prompt`, `session/cancel`.
- On `session/new`, receive the working directory and any MCP servers.
- On `session/prompt`, read the target act from `logline_acts` by `content_hash`.
- Load the appropriate playbook (by `playbook_id` or `macro`).
- Execute the process: run experiment, verify run, doc audit, etc.
- Stream progress back to Devin Desktop via `session/update`.
- At the end, write the output to `logline_acts` as a canonical receipt.
- Return `stopReason: end_turn` with a summary.

The ACP agent is built in Rust (using `agent-client-protocol` crate) or TypeScript.

### 5. Local ingress bridges (replace Devin Web Automations)

Instead of Devin Web Automations, use local bridges:

- **GitHub**: a small script that polls GitHub API or listens to a local webhook, and writes `memory-register` records for PRs, CI failures, `/devin` comments.
- **Linear**: a script that polls Linear API or webhook, writes `memory-register` records for labeled/assigned issues.
- **Slack**: a bot that listens to `#lab` and writes `memory-register` records.
- **Webhook**: an HTTP endpoint (e.g., `lab webhook` on port 7000) that receives external events and writes `memory-register` records.
- **Custom scheduler**: `lab-scheduler` itself can create `schedule_target` records from cron declarations.

All bridges are cheap because they do not run Devin. They only write to the ledger.

## Data flow example: morning brief

1. A cron bridge (or the scheduler itself) writes this record at 08:55 UTC:

```json
{
  "who": "lab-256",
  "did": "schedule_target",
  "this": "morning-brief-2026-06-22",
  "when": "2026-06-22T09:00:00Z",
  "status": "scheduled",
  "aux": {
    "target_process": "activate.projection_build.v1",
    "target_content_hash": "...",
    "playbook_macro": "!lab_morning_brief",
    "idempotency_key": "lab-256/morning-brief/2026-06-22",
    "status": "scheduled"
  }
}
```

2. `lab-scheduler` on lab-256 sees the act is due, checks completeness, and locks it by setting `aux.status` to `activated`.
3. The scheduler runs:

```bash
devin -p "!lab_read_first
Run !lab_morning_brief for target_hash <hash>. Query logline_acts for the last 24h, identify movement/blockers/ghosts, produce a brief projection, and register it as a memory-register or evidence-closure receipt."
```

4. The Devin session executes the playbook and writes a `memory-register` or `evidence-closure` record to `logline_acts`.
5. The scheduler marks the original `schedule_target` act as `done`.

## Data flow example: GitHub PR

1. A local GitHub bridge (running as a LaunchAgent or webhook receiver) detects a new PR on `Santo-Andre-Laboratory/Meu-Lab`.
2. It writes a `memory-register` record:

```json
{
  "who": "github-bridge",
  "did": "github_event",
  "this": "pr-123",
  "when": "2026-06-22T10:00:00Z",
  "status": "registered",
  "aux": {
    "event_type": "pr_opened",
    "repo": "Santo-Andre-Laboratory/Meu-Lab",
    "pr_number": 123,
    "title": "..."
  }
}
```

3. A separate evaluation step (or the scheduler) checks if the PR should be reviewed. If yes, it creates a `route_to_devin` envelope with `target_content_hash` pointing to the PR record and `when` set to now or a scheduled time.
4. The scheduler activates the `route_to_devin` envelope, starting a Devin session with `!lab_verify_and_criticize`.
5. The session writes an `evidence-closure` record.

## Implementation phases

### Phase 1: Scheduler MVP (Rust, inside `lab` CLI)

- Add `lab scheduler` subcommand to `lab` CLI.
- `lab scheduler poll`: one-shot poll and activate due acts.
- `lab scheduler daemon`: background loop with 60s interval.
- `lab scheduler run --hash <hash>`: manually activate a scheduled act.
- Store state in `~/.lab/scheduler.state.json` (last poll, activated hashes, failures).
- Write a LaunchAgent plist for auto-start on login.

### Phase 2: Ingress bridges (local scripts)

- `lab github-bridge`: poll or webhook mode.
- `lab linear-bridge`: poll or webhook mode.
- `lab slack-bridge`: connect to Slack RTM or socket mode.
- `lab webhook`: HTTP endpoint on port 7000.
- All bridges write `memory-register` records only.

### Phase 3: ACP agent (optional but recommended)

- Build `lab-acp` binary implementing ACP protocol.
- Register in `~/.windsurf/acp/registry.json` or team registry.
- The scheduler can invoke `lab-acp run --target-hash <hash>` instead of `devin -p`, giving the agent direct access to the ledger and tools.
- The ACP agent can also be selected manually in Devin Desktop for interactive Lab work.

### Phase 4: Evaluation and activation rules

- Add a lightweight process evaluator in `lab` CLI.
- `lab evaluate --hash <hash>`: check if a record satisfies its process contract.
- `lab activate --hash <hash>`: create a `route_to_devin` or `worker-run` envelope if complete.
- The scheduler uses these commands before waking Devin.

## Security and cost limits

- Each bridge and the scheduler must have a `rate_limit` and `budget` in `aux`.
- The scheduler refuses to activate any act whose `aux.acu_limit` is missing or exceeds the box's daily budget.
- The scheduler writes a `memory-register` Ghost record instead of running if the box is offline or the budget is exhausted.
- No bridge may hold GitHub/Linear/Slack tokens in code; they live in `~/.lab/bridge.env` and are read by the bridge process.
- The ACP agent runs under the local user with no extra privileges.

## Files to create

- `lab` CLI additions:
  - `src/commands/scheduler.rs` — scheduler daemon and one-shot runner.
  - `src/commands/bridge.rs` — shared bridge utilities.
  - `src/commands/evaluate.rs` — process contract evaluator.
  - `src/commands/activate.rs` — envelope creator.
- New binaries:
  - `lab-acp/src/main.rs` — ACP agent.
- Config templates:
  - `CORPUS/configs/lab-scheduler.env.template`
  - `CORPUS/configs/launchd/com.minilab.lab-scheduler.plist`
  - `CORPUS/configs/acp/registry.json`
- Documentation:
  - `14_LAB_ACP_AGENT_PLAN.md` (this file)
  - `15_LAB_SCHEDULER_OPERATIONS.md` (runbook)

## Migration from Devin Web

| Devin Web feature | Lab replacement |
|---|---|
| Devin Web Automation (GitHub PR) | local `github-bridge` + `lab-scheduler` + `devin -p` |
| Devin Web Automation (Linear) | local `linear-bridge` + `lab-scheduler` |
| Devin Web Automation (Slack) | local `slack-bridge` + `lab-scheduler` |
| Devin Web Scheduled Session | `schedule_target` record in `logline_acts` + `lab-scheduler` |
| Devin Web Playbook | still used, invoked by `devin -p` or ACP agent |
| Devin Web Knowledge | still used, loaded by `!lab_read_first` |

## Success criteria

1. A scheduled act in `logline_acts` wakes a local Devin session at the right time.
2. No Devin Web Automation or Scheduled Session is needed for routine Lab work.
3. The monthly Devin Cloud bill from automations/schedules drops to near zero.
4. Every session output is registered back in `logline_acts` as a LogLine receipt.
5. The system survives box offline: missed acts become Ghost records, not silent failures.

## Open decisions

1. **Language**: Rust (preferred, consistent with `lab` CLI) or Python (faster bridge prototyping)?
2. **Scheduler residence**: inside `lab` CLI binary, or separate `lab-scheduler` binary?
3. **ACP agent**: build now or defer to Phase 3? `devin -p` is enough for MVP.
4. **Lock mechanism**: use `aux.status` update in Supabase, or a separate `lab_scheduler_locks` table?
5. **Multi-box coordination**: does every box poll, or only the designated scheduler box?
6. **GitHub/Linear webhooks**: can we receive them on the public internet, or should we poll?
7. **Cron repeat**: store RRULE in `aux`, or expand repeats into individual `schedule_target` records?
