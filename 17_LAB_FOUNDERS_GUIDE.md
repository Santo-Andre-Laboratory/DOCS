# Lab Founders Guide
> For Dan Voulez · Santo Andre Laboratory · June 21, 2026
> The single document that explains how the Lab works

---

## 1. What the Lab Is (One Paragraph)

The Lab is an append-only, content-addressed memory and activation system that runs on your own machines. Supabase stores the ledger. The local `lab` CLI is the only write path. The clock turns due scheduled records into queue items. The executor consumes the queue and starts Devin execution under budget, pause, idempotency, and process-contract checks. Devin performs work, but results return to the Lab as new records and evidence. Everything is hashed (JCS-RFC8785 + sha256), nothing is mutated, and the ledger is the source of custody.

The Lab studies LogLine by operating through LogLine. Its scientific question is not whether agents can produce outputs, but whether a small institution can accumulate intelligence through many cheap, grammar-bound, scored, admitted, and remembered micro-consequences over time.

---

## 2. The Core Idea

### 2.1 Registration is not processing

The Lab registers everything. A vague half-thought, a complete experiment plan, a failed build, a screenshot — all are admitted into `logline_acts` as soon as they arrive. Registration never fails (except if the ledger is unreachable).

But **registration is not processing**. A registered record only activates real behavior when:

1. It matches a current Lab process contract.
2. All required slots are filled.
3. All required AUX fields exist.
4. The target infrastructure is available.
5. The idempotency rule passes.

If any of these fail, the record stays registered but inert. It is remembered, not rejected.

### 2.2 Content vs envelope

The Lab distinguishes two things:

- **Content** — the substantive object: an experiment, a memory, a piece of evidence.
- **Envelope** — how that content is carried, scheduled, routed, or retried.

A content record gets a `content_hash`. An envelope record gets its own `envelope_hash` and cites the target content by `target_content_hash`. Neither mutates the other. Composition is by reference, not by wrapping.

### 2.3 Append-only, always

There is no UPDATE. There is no DELETE. Every state change is a new row:

```
scheduled  →  queued  →  executing  →  done
                              ↘  ghost
```

The original `scheduled` act stays exactly as it was. The `queued` act is a new row. The `done` act is another new row. If you want to know what happened, you read the ledger in chronological order.

### 2.4 Content-addressed composition

Every receipt is hashed with JCS-RFC8785 (audited crate) + sha256. The hash covers the content minus generated fields (`id`, `inserted_at`, `content_hash`, `hashes`, `json_canonicalization`). This means:

- Two identical acts have identical hashes.
- You can cite any act by its `content_hash`.
- You can prove that an act was what you say it was.
- The ledger is the source of custody, not the source of mathematical validity. The hash is minted on write, not enforced by the database. `conformance` can verify later whether a row satisfies the canonical hashing and process rules.

### 2.5 The same content, many envelopes

A single experiment can be wrapped many ways without mutation:

```
hash:experiment_request_v1
  wrapped by hash:schedule_tomorrow
  wrapped by hash:route_to_devin
  wrapped by hash:notify_dan_on_doubt
  wrapped by hash:retry_after_one_hour
```

Each wrapper is a separate registered record. The experiment content remains unchanged. Composition is by reference, not by wrapping.

### 2.6 Ghosts are honest

The Lab preserves uncertainty as Ghost records rather than coercing everything into true/false. A missed beat, an incomplete target, a budget exhaustion — all produce material Ghost records. The ledger never silently drops anything.

### 2.7 Projections are rebuildable, not authoritative

MongoDB, dashboards, reports, and views are invisible projection stores. They read from the ledger; they do not write truth directly. If a projection diverges from memory, the projection is wrong, not the memory.

### 2.8 The attention field is bounded

The Lab does not try to do everything. It surfaces 1–3 cards per cycle, chosen from a clock of due work. Intelligence compounds through small, scored, remembered micro-consequences, not through omniscient dashboards.

### 2.9 Field completion levels

Each of the nine slots has graded completion levels. A process contract declares which level it requires.

| Slot | Weak | Medium | Strong |
|------|------|--------|--------|
| `who` | `who.weak` — any identifier | `who.authenticated` — verified session | `who.authorized` — explicit authorization for this process |
| `did` | `did.descriptive` — any verb | `did.compatible` — compatible with `AUX.process` | `did.canonical` — one of the process contract's canonical values |
| `this` | `this.descriptive` — a description | `this.addressable` — concrete pointer (file, repo, issue) | `this.canonical` — a hash or UUID that resolves without ambiguity |
| `when` | `when.registered_at` — when registered | `when.happened_at` — when the event occurred | `when.scheduled_for` / `when.deadline` — future activation or hard deadline |
| `confirmed_by` | `confirmed_by.none` | `confirmed_by.human_confirmation` | `confirmed_by.signature` / `confirmed_by.evidence_hash` |
| `if_ok` | `if_ok.empty` | `if_ok.named` | `if_ok.compatible` — compatible with process kind |
| `if_doubt` | `if_doubt.empty` | `if_doubt.named` | `if_doubt.compatible` |
| `if_not` | `if_not.empty` | `if_not.named` | `if_not.compatible` |
| `status` | `status.registered` | `status.pending_completion` / `status.activatable` | `status.processing` / `status.closed` |

A missing field does not make a record invalid as memory. It makes the record inert for the requested process.

### 2.10 Activation states (lifecycle)

Records move through states, never mutating:

```
registered → incompleto → completável → ativável → processando → fechado
     ↘          ↘            ↘            ↘            ↘
     inert      inert        inert        inert        doubted → processando
```

| State | Meaning |
|-------|---------|
| `registered` | Admitted into memory. No evaluation yet. |
| `incompleto` | Evaluated against a contract; missing required fields. Remains in memory. |
| `completável` | All required fields present for at least one contract. |
| `ativável` | Complete + infrastructure available. Ready to wake. |
| `processando` | Dispatched to infrastructure. In flight. |
| `fechado` | Terminal state. Evidence attached or explicitly closed. |
| `doubted` | Uncertainty raised during processing. May resolve or freeze. |
| `inert` | A property, not a state. A record may be `registered` and `inert` (frozen by operator). |

---

## 3. The Components

### 3.1 The ledger: `public.logline_acts`

One table. One schema (`logline.receipt.v0`). Nine canonical slots + AUX:

```
who          — who registered this
 did          — what verb happened
 this         — what object it happened to
 when         — UTC timestamp or scheduling instant (RFC3339). May carry happened_at, registered_at, scheduled_for, not_before, deadline, or retry_after semantics. Richer temporal modes may live in AUX.
 confirmed_by — who confirmed it
 if_ok        — what to do if this succeeds
 if_doubt     — what to do if this is uncertain
 if_not       — what to do if this fails
 status       — scheduled | queued | executing | done | ghost | sent
 AUX          — expansion chamber: everything outside the 9 slots
```

Plus generated columns:

```
content_hash     — sha256 of JCS-canonical receipt (primary key)
tuple_hash       — sha256 of the 9 slots alone
receipt_version  — "logline.receipt.v0"
aux              — JSONB: act minus the 9 canonical slots (DB-generated)
inserted_at      — row insertion time
envelope_hash    — set when in transit
sent_by, sent_to, sent_at, channel — transport metadata (envelope only)
```

**AUX generation rule:** In the conceptual LogLine shape, AUX is the expansion chamber. In the database implementation, AUX is materialized automatically from non-slot top-level keys. You never set `aux` directly. You set keys on the receipt, and the DB separates canonical slots from AUX.

### 3.2 The CLI: `lab`

A single Rust binary (`~/cli/src/main.rs`, ~3200 lines). It is the **only** thing that holds Supabase credentials and the **only** thing that writes to `logline_acts`. Every other tool, script, and agent calls `lab`.

```
~/cli/                          ← source
~/.cargo/bin/lab  → ~/cli/target/release/lab   ← binary on PATH
~/.radar/sync.env               ← credentials (RADAR_SUPABASE_URL, RADAR_SUPABASE_KEY)
~/cli/.env                      ← optional local override
~/cli/commands/                 ← auto-discovered plugin scripts
```

### 3.3 The clock: `lab clock`

A UTC metronome. It slides a ruler over `logline_acts` and, at every tick, finds acts whose `when <= now` and `status = scheduled`. For each due act, it writes a new `queued` record to the ledger and drops a JSON file in `~/.lab/queue/`.

The clock **never executes**. It only guarantees admission to the queue at the right instant.

```bash
lab clock tick           # one tick (manual)
lab clock daemon [60]    # tick every N seconds, forever
lab clock backfill --from <t> --to <t>   # recover missed beats
lab clock now            # print current UTC time
```

Runs as a `launchd` LaunchAgent: `com.minilab.lab-clock`.

### 3.4 The executor: `lab executor`

Consumes from `~/.lab/queue/`. For each item:

1. Checks ACU budget.
2. Checks `~/.lab/PAUSE` (human kill switch).
3. Builds a prompt from the act's `playbook_macro`, `target_process`, and `content_hash`.
4. Runs `devin -p "<prompt>"`.
5. Removes the queue file on success (or leaves it on failure for retry).

```bash
lab executor run         # pop and execute one item
lab executor daemon [10] # poll forever
```

Runs as a `launchd` LaunchAgent: `com.minilab.lab-executor`.

### 3.5 The budget: `lab budget`

A simple local JSON file (`~/.lab/budget.json`) with a daily ACU cap:

```json
{
  "daily_acu_max": 20.0,
  "reset_hour_utc": 0,
  "spent_today": 0.0,
  "last_reset": "2026-06-21T00:00:00Z"
}
```

Every scheduled act declares `aux.acu_limit` (default 1.0). The executor refuses to run if `remaining < needed`, writes a `budget_exhausted` Ghost record, and removes the queue item so it is not retried forever.

```bash
lab budget               # show remaining, spent, max, reset time
```

### 3.6 The MCP server: `lab mcp`

A JSON-RPC 2.0 MCP server over stdio. Exposes read-only tools so Devin Web/Desktop can query the Lab ledger at **zero ACU cost**:

- `lab.read` — query `logline_acts` via PostgREST
- `lab.tail` — last N acts
- `lab.clock_now` — current UTC time
- `lab.budget` — ACU budget state
- `lab.queue` — local execution queue

```bash
lab mcp --read-only      # start MCP server
```

This is the free bridge: Devin Web can see the Lab state without triggering expensive automations.

### 3.7 The queue: `~/.lab/queue/`

Local projection. Not truth. Rebuildable from the ledger:

```
~/.lab/queue/
  2026-06-22T09:00:00Z-<content_hash>.json
```

Each file is a copy of the original act plus metadata. If the machine dies, run `lab clock backfill` to rebuild.

### 3.8 The process layer: `09_processes/lab/`

Human-readable, machine-verifiable process contracts. Every process is a Markdown file with a canonical `Machine Contract` YAML block.

**Process classes:**
- `content` — substantive object (memory, experiment, worker request)
- `envelope` — carries content (schedule, route, retry, notify)
- `effect` — external action (GitHub check, notification)
- `evidence` — proof, verification, closure
- `projection` — read model, view, rebuildable from source

**Current processes:**

| Process | Class | Kind | Wakes | Evidence Required |
|---------|-------|------|-------|-------------------|
| `activate.memory_register.v1` | `content` | `memory` | none | no |
| `activate.route_to_devin.v1` | `envelope` | `external_execution_route` | `devin_mcp` | yes |
| `activate.evidence_closure.v1` | `evidence` | `evidence` | `evidence_store` | yes |
| `activate.schedule_target.v1` | `envelope` | `schedule` | `scheduler` | no |
| `activate.worker_run.v1` | `content` | `execution` | `local_worker` | no |
| `activate.github_check.v1` | `effect` | `external_effect` | `github_app` | no |
| `activate.notification.v1` | `effect` | `notification` | `notifier` | no |
| `activate.research_experiment.v1` | `content` | `research` | `local_worker`, `evidence_store` | yes |

**Evidence obligations** (enforced by contract, not by code):

- `route_to_devin`: input record hash, target content hash, process ID, started/completed at, devin session ID, result status, output summary, artifact refs.
- `evidence_closure`: input record hash, process ID, started/completed at, result status, logs/trace, artifact refs.
- `research_experiment`: run folder, input set hash, output scores, result candidate.

**Envelope processes** require:
- `target_content_hash` — the content they carry
- `target_process` — the process to activate on that content
- `idempotency_key` — prevents duplicate activation

**Effect processes** require:
- `reversibility_class` — can this be undone?
- `blast_radius` — how much damage if it goes wrong?
- `idempotency_key`

### 3.9 Devin ↔ Lab integration

Devin provides the execution surface. The local Lab controls when execution starts, under budget, pause, idempotency, and process-contract checks. Devin Web is used for visibility, playbooks, and session management. The Lab remains the institutional source of doctrine, process contracts, and memory shape.

| Devin Web | Lab Role | Lab Process |
|-----------|----------|-------------|
| Playbook | Procedure template | Implements, checks, or produces evidence for Lab processes |
| Automation | Ingress bridge | First registers the event as Lab memory; activates only if complete |
| Schedule | Cron envelope | `activate.schedule_target.v1` over an existing content record |
| Knowledge | Always-on context | Doctrine, process contracts, canon rules |
| Session | Execution surface | `activate.route_to_devin.v1` envelope over target content |
| GitHub integration | Effect channel | `activate.github_check.v1` |
| Slack integration | Notification channel | `activate.notification.v1` |
| Linear integration | Work intake | Creates `memory-register` or `research-experiment` records |
| MCP server | Platform API | Used by local Lab CLI to orchestrate Devin Web |

**Rule:** Before any Lab process is activated, consult `logline_acts`. After any Devin session runs, write back to `logline_acts`.

### 3.10 The ACP agent (`lab-acp`)

A richer executor than `devin -p`. An ACP agent that plugs into Devin Desktop:

- Receives working directory and MCP servers on `session/new`.
- Reads the target act from `logline_acts` by `content_hash`.
- Loads the playbook (`playbook_id` or `playbook_macro`).
- Executes the process: run experiment, verify, audit, etc.
- Streams progress back to Devin Desktop via `session/update`.
- Writes output to `logline_acts` as a canonical receipt.
- Returns `stopReason: end_turn` with a summary.

The ACP agent is the bridge between the ledger and the Devin Desktop UI. The clock and executor are the same regardless of which agent consumes the queue.

### 3.11 Ingress bridges

Instead of expensive Devin Web Automations, use local bridges that only write to the ledger:

- **GitHub bridge:** polls GitHub API or listens to a local webhook, writes `memory-register` records for PRs, CI failures, `/devin` comments.
- **Linear bridge:** polls Linear API, writes `memory-register` records for labeled/assigned issues.
- **Slack bridge:** bot that listens to `#lab` and writes `memory-register` records.
- **Webhook bridge:** HTTP endpoint (`lab webhook` on port 7000) that receives external events.

All bridges are cheap because they do not run Devin. They only write to the ledger. Devin sessions are triggered only when a scheduled act is due, complete, and budgeted.

### 3.12 The state files

```
~/.lab/
  budget.json              ← ACU budget
  clock.state.json         ← idempotency keys already queued/executed
  queue/                   ← local execution queue
  logs/                    ← daemon stdout/stderr
  PAUSE                    ← human kill switch (create to stop executor)
```

---

## 4. Data Flow: How an Act Lives

### 4.1 You schedule something

```bash
lab schedule --at 2026-06-22T08:00:00Z \
  route_to_devin "morning standup check" \
  --box any \
  --acu-limit 2 \
  --playbook-macro "!lab_read_first" \
  --target-process "standup" \
  --idempotency-key "standup-2026-06-22"
```

This writes one row to `logline_acts`:

```json
{
  "who": "lab-256",
  "did": "route_to_devin",
  "this": "morning standup check",
  "when": "2026-06-22T08:00:00Z",
  "status": "scheduled",
  "aux": {
    "box": "any",
    "acu_limit": 2.0,
    "playbook_macro": "!lab_read_first",
    "target_process": "standup",
    "idempotency_key": "standup-2026-06-22"
  }
}
```

**Note:** This is the compact operational form supported by the CLI. The canonical long form is three separate records: (1) a content record, (2) a `route_to_devin` envelope citing the content hash, (3) a `schedule_target` envelope citing the route envelope hash. The compact form works for day-to-day use; the canonical form is used when strict audit separation is required.

### 4.2 The clock notices it

At `2026-06-22T08:00:00Z` (or shortly after), `lab clock daemon` ticks:

1. Queries `logline_acts` for `status = scheduled` and `when <= now`.
   A route is only clock-visible when it is explicitly scheduled (`status = scheduled`).
2. Filters by `aux.box` (matches this box or `any`).
3. Checks `clock.state.json` for idempotency — already seen? Skip.
4. Writes a new `queued` record to the ledger.
5. Writes `~/.lab/queue/2026-06-22T08:00:00Z-<hash>.json`.

### 4.3 The executor picks it up

`lab executor daemon` polls `~/.lab/queue/`:

1. Pops the oldest file.
2. Checks budget: `remaining >= acu_limit`? If not, write `budget_exhausted` Ghost and remove file.
3. Checks `~/.lab/PAUSE`. If present, stop (do not remove file).
4. Builds prompt: `!lab_read_first\n\nRun process standup for content_hash <hash>...`
5. Runs `devin -p "<prompt>"`.
6. On success: remove queue file. The local `lab` CLI records the result as a new `done` or `memory-register` act. Devin never writes directly to Supabase.
7. On failure: leave queue file for retry.

### 4.4 The result is registered

The Devin session reads the target act from the ledger, executes it, and produces a result artifact. The local `lab` CLI registers that result as a new act:

```json
{
  "who": "lab-256",
  "did": "memory_register",
  "this": "standup result: 3 items cleared, 2 blocked",
  "when": "2026-06-22T08:15:00Z",
  "status": "done",
  "aux": {
    "original_hash": "<hash>",
    "process": "standup"
  }
}
```

The original `scheduled` act is untouched. The `queued` act is untouched. The `done` act is new. The chain is complete and auditable.

### 4.5 Same content, different envelopes (advanced)

A research experiment content record (hash `abc123`) can be wrapped without mutation:

```bash
# 1. Register the content
lab emit request_research_experiment "pre-ghost-exp-001" \
  '{"process":"activate.research_experiment.v1","hypothesis":"Pre-Ghost risk can be detected before false closure","method":"score candidates against weak-field signals","acceptance_criteria":["replay_hash_matches","score_minimum:0.75"]}'
# → content_hash: abc123

# 2. Schedule it for tomorrow
lab schedule --at 2026-06-23T09:00:00Z schedule_target "exp-001" \
  --data '{"target_process":"activate.research_experiment.v1","target_content_hash":"abc123","idempotency_key":"schedule-exp-001"}'
# → envelope_hash: def456

# 3. Route it to Devin when due (the clock + executor handle this)
# The executor reads the schedule envelope, fetches abc123, checks completeness,
# and routes to Devin with the experiment's hypothesis and method.

# 4. Attach evidence when done
lab emit attach_evidence "exp-001 evidence" \
  --data '{"process":"activate.evidence_closure.v1","subject_ref":"abc123","artifact_hashes":["run-folder-hash"],"idempotency_key":"evidence-exp-001"}'
# → new content_hash: ghi789
```

Four separate records. Zero mutations. Full audit chain by hash.

---

## 5. The Commands

### Core I/O

| Command | What it does |
|---------|-------------|
| `lab emit <did> <this> [json] [--status s]` | Canonical write — auto who/when, hashes, lands in `logline_acts` |
| `lab write <table> <json>` | Raw write to any table, JCS-hashed |
| `lab read <table> [postgrest-query]` | Read from any table |
| `lab send <did> <this> [--to <hash>] [--data <json>] [--status s]` | Addressed write — `if_ok` carries frequencies |
| `lab register <name> <data-json>` | Register an awaken-spec, prints its frequency (content_hash) |
| `lab mine <frequency> [limit]` | Rows addressed to this frequency |
| `lab heartbeat [this]` | Heartbeat receipt (health check) |
| `lab tail [n]` | Last N receipts, newest last |
| `lab ping` | Ledger reachable + latency |
| `lab whoami` | Box ID from `scutil` |
| `lab hash <json>` | Standalone JCS+sha256 |
| `lab conformance <json>` | Advisory verdict (exit 0, never blocks) |

### Clock

| Command | What it does |
|---------|-------------|
| `lab clock now` | Print current UTC time |
| `lab clock tick` | One tick: read ledger, queue due acts |
| `lab clock daemon [seconds]` | Tick loop (default 60s) |
| `lab clock backfill --from <t> --to <t>` | Recover missed beats |

### Executor

| Command | What it does |
|---------|-------------|
| `lab executor run` | Pop and execute one queue item |
| `lab executor daemon [seconds]` | Poll loop (default 10s) |

### Queue

| Command | What it does |
|---------|-------------|
| `lab queue [n]` | List local queue files |

### Budget

| Command | What it does |
|---------|-------------|
| `lab budget` | Show ACU budget state |

### Scheduling

| Command | What it does |
|---------|-------------|
| `lab schedule --at <RFC3339> <did> <this> [--data <json>] [--box <box>] [--acu-limit <n>] [--playbook-macro <m>] [--target-process <p>] [--idempotency-key <k>] [--as <who>]` | Write a `status=scheduled` act |

### MCP Server

| Command | What it does |
|---------|-------------|
| `lab mcp --read-only` | Start JSON-RPC 2.0 MCP server over stdio |

**MCP tools exposed:**
- `lab.read` — query `logline_acts` via PostgREST (e.g. `did=eq.heartbeat&limit=10`)
- `lab.tail` — last N acts from the ledger
- `lab.clock_now` — current UTC time
- `lab.budget` — ACU budget state
- `lab.queue` — local execution queue

These tools let Devin Web/Desktop query the Lab ledger at **zero ACU cost**.

### Observability

| Command | What it does |
|---------|-------------|
| `lab scan [subject]` | Radar scan, registered as `did=scan` |
| `lab judge` | Radar judge, registered as `did=judge` |
| `lab radar` | Scan → judge → notify (if critical) |
| `lab notify <subject> [body]` | Email via Maileroo, 12h dedup |

### Infrastructure

| Command | What it does |
|---------|-------------|
| `lab audit` | Manhattan read-only audit |
| `lab converge [--apply]` | Manhattan repair (PLAN by default) |
| `lab manhattan-sync [n]` | Admit Manhattan receipts to ledger |

### Extensibility

| Command | What it does |
|---------|-------------|
| `lab commands` | List builtins + plugins |
| `lab new-command <name>` | Scaffold a new plugin script |
| `lab <custom>` | Run `~/cli/commands/<custom>` if it exists |

### Playbook macros (Devin Web)

Playbooks are invoked via `!macro` inside Devin sessions. The Lab uses these macros:

| Macro | Playbook | Purpose |
|-------|----------|---------|
| `!lab_read_first` | Lab Read First | Context loading before any Lab work |
| `!lab_morning_brief` | Lab Morning Brief | Daily brief: movement, blockers, ghosts, decisions |
| `!lab_weekly_synthesis` | Lab Weekly Synthesis | Weekly research synthesis across fronts |
| `!lab_doc_drift_audit` | Lab Doc Drift Audit | Detect stale docs, fake wiring, drift |
| `!lab_custody_audit` | Lab Custody Audit | Verify custody chain, hash integrity |
| `!lab_ghost_check` | Lab Ghost Check | Detect incomplete records, pre-ghost risk |
| `!lab_run_experiment` | Lab Run Experiment | Execute a research experiment |
| `!lab_verify_run` | Lab Verify Run | Verify a completed run against evidence |
| `!lab_release_evidence` | Lab Release Evidence | Package evidence for release |
| `!lab_incident_postmortem` | Lab Incident Postmortem | Analyze an incident |

Playbooks live in Devin Web settings. They implement Lab process contracts and write evidence back to the ledger.

---

## 6. Scheduling: The Calendar

The Lab runs on a calendar prepared in advance. You schedule acts for the future, and the clock enqueues them when their time comes.

### 6.1 Create a scheduled act

```bash
lab schedule --at 2026-06-22T08:00:00Z \
  route_to_devin "morning standup" \
  --box any \
  --acu-limit 2 \
  --playbook-macro "!lab_read_first" \
  --target-process "standup" \
  --idempotency-key "standup-2026-06-22"
```

### 6.2 Build a week in advance

```bash
# Monday
lab schedule --at 2026-06-23T08:00:00Z route_to_devin "weekly planning" --acu-limit 3 --idempotency-key "weekly-plan-2026-06-23"

# Tuesday
lab schedule --at 2026-06-24T09:00:00Z route_to_devin "deep work block" --acu-limit 5 --idempotency-key "deep-work-2026-06-24"

# Sunday
lab schedule --at 2026-06-28T18:00:00Z route_to_devin "weekly synthesis" --acu-limit 4 --idempotency-key "weekly-synth-2026-06-28"
```

### 6.3 What the clock sees

The clock queries:

```
status = scheduled
AND when <= now
AND (aux.box IS NULL OR aux.box = this_box OR aux.box = 'any')
ORDER BY when ASC
LIMIT 200
```

A `route_to_devin` record is only clock-visible when it carries `status = scheduled`. Without `status = scheduled`, it is a route, not a temporal trigger. The same applies to `github_event`, `linear_event`, `slack_event`, and `webhook_event` — they only wake the clock when explicitly scheduled.

If the box was offline, missed beats are caught up on the next tick (or via `lab clock backfill`).

---

## 7. Safety

### 7.1 ACU Budget

Every scheduled act must declare `aux.acu_limit`. The executor refuses to run if the remaining daily budget would be exceeded.

Default budget: 20 ACU/day. Reset at 00:00 UTC.

If budget is exhausted:
- A `budget_exhausted` Ghost record is written to the ledger.
- The queue item is removed (so it is not retried forever).
- The human can increase `daily_acu_max` in `~/.lab/budget.json` and restart the executor.

### 7.2 PAUSE Switch

Create `~/.lab/PAUSE` to stop the executor from starting new Devin sessions. The clock continues running. Remove the file to resume.

```bash
touch ~/.lab/PAUSE      # stop executor
rm ~/.lab/PAUSE         # resume
```

### 7.3 Ghost Records

Any failure that prevents an act from being honored produces a Ghost record. The Lab preserves uncertainty as Ghosts rather than coercing everything into true/false.

| Ghost type | When | Example aux |
|-----------|------|-------------|
| `missed_beat` | Box offline when act was due | `{"reason":"box offline","original_when":"2026-06-22T08:00:00Z"}` |
| `incomplete_target` | Target act missing required fields | `{"missing_fields":["target_content_hash","playbook_macro"],"next_status":"pending_completion"}` |
| `budget_exhausted` | ACU budget exceeded | `{"remaining_acu":0.5,"needed_acu":2.0,"original_hash":"abc123"}` |
| `executor_failed` | Devin session failed or timed out | `{"devin_exit_code":1,"original_hash":"abc123"}` |
| `queue_overflow` | Backpressure limit reached | `{"queue_size":100,"max_queue_size":100}` |

Ghosts are first-class records with `status = ghost`. They are searchable, countable, and auditable. A Ghost is not a bug — it is honest bookkeeping.

### 7.4 Backpressure

If the queue grows faster than the executor can consume:

1. After `MAX_QUEUE_SIZE` items (default 100), the clock stops enqueuing new due acts.
2. It writes a `queue_overflow` Ghost record to the ledger.
3. The clock resumes enqueuing when the queue shrinks.

This prevents the system from drowning in work it cannot complete.

### 7.5 Rate limiting

- No more than one Devin session per minute per box by default.
- No more than `aux.max_per_day` executions of the same `idempotency_key` pattern.
- Both limits are enforced by the executor, not by Devin Cloud.

### 7.6 Idempotency

The clock tracks already-seen acts in `~/.lab/clock.state.json` by `idempotency_key` (falls back to `content_hash`). An act is queued only once per key. If you reschedule the same act with the same key, the second one is ignored.

Envelope processes declare `idempotency: required` or `idempotency: not_required`. The `route_to_devin` process requires it. The `memory_register` process does not.

---

## 8. Architecture: The Fleet

### 8.1 Boxes

| Box | Location | Role |
|-----|----------|------|
| `lab-256` | Paris | Workstation, development, primary clock/executor |
| `lab-512` | Lisbon | Inference engine (mistral.rs) |
| `lab-8gb` | Lisbon | Auth + control hub |

`lab-512` and `lab-8gb` are on a direct ethernet `/30` cable (`10.88.0.9/10`). From Paris, reach `lab-8gb` via `ssh8gb.minilab.work` (Cloudflare SSH).

### 8.2 Share-nothing

Each box writes its own acts to the ledger. Nobody calls anybody. If `lab-256` wants `lab-512` to do something, it writes a scheduled act with `aux.box = lab-512`. `lab-512`'s clock picks it up.

### 8.3 Clock per box

Every box can run its own clock. The clock only enqueues acts whose `aux.box` matches it (or `any`). This means:

- `lab-256` can run experiments.
- `lab-512` can run inference jobs.
- `lab-8gb` can run auth checks.

All scheduled in the same ledger, all executed locally.

### 8.4 Scaling

To add a new box:

1. Install Rust, build `lab`, symlink to PATH.
2. Copy `~/.radar/sync.env` for Supabase credentials.
3. Load the LaunchAgents (`lab-clock`, `lab-executor`).
4. Schedule acts with `aux.box = <new-box-id>`.

Nothing else changes. The ledger is the only coordination point.

---

## 9. The Process Layer in Practice

### 9.1 How a process contract works

Every process is a Markdown file in `09_processes/lab/processes/` with a `Machine Contract` YAML block. For example, `route-to-devin.v1.md`:

```yaml
---
process_id: activate.route_to_devin.v1
title: Route to Devin
status: active
kind: external_execution_route
version: v1
owner: Santo Andre Laboratory
process_class: envelope
wakes:
  - devin_mcp
requires_infra:
  - devin_mcp
composable: true
requires_target_hash: true
idempotency: required
evidence_required: true
---

Machine Contract:
  process_class: envelope
  composable: true
  requires_target_hash: true

  required_slots:
    who: authorized
    did:
      one_of:
        - route_to_devin
        - delegate_to_devin
        - schedule_devin_execution
    this: addressable
    when:
      required_modes:
        - requested_at
    confirmed_by:
      one_of:
        - authorization
        - prior_record_eligibility
        - human_confirmation
    if_ok:
      one_of:
        - start_devin_session
        - create_child_devin_session
    if_doubt:
      one_of:
        - request_missing_fields
        - freeze
        - ask_human
    if_not:
      one_of:
        - cancel_route
        - create_failure_evidence
        - open_repair_task
    status:
      one_of:
        - registered
        - pending_completion
        - activatable

  required_aux:
    - process
    - target_content_hash
    - target_process
    - idempotency_key
    - devin_prompt_or_playbook
    - evidence_expected

  optional_aux:
    - tags
    - acu_limit
    - parent_session_id
    - notification_targets
```

### 9.2 How a record becomes runnable

1. **Registered** — `lab emit` or `lab schedule` writes it to `logline_acts`.
2. **Complete?** — Does it have all `required_slots` and `required_aux`?
3. **Matched?** — Does `did` match a known `activate.*` process?
4. **Available?** — Is the infrastructure it `wakes` running?
5. **Idempotent?** — Has this `content_hash` or `idempotency_key` already run?

If all five pass, the record is runnable. The clock may enqueue it. The executor may run it.

### 9.3 How to add a new process

1. Copy `09_processes/lab/processes/TEMPLATE.md`.
2. Fill in the `Machine Contract` block.
3. Write the human-readable prose.
4. Add it to `PROCESS_CATALOG.md`.
5. Generate `CURRENT_RUNNABLE_PROCESSES.md`.
6. Commit to `Meu-Lab` repo.

---

## 10. Quickstart

### 10.1 First time on a new box

```bash
# 1. Install Rust
rustup default stable

# 2. Clone the CLI
cd ~ && git clone <repo> cli   # or copy from existing box
cd cli && cargo build --release

# 3. Symlink to PATH
ln -sf ~/cli/target/release/lab ~/.cargo/bin/lab

# 4. Credentials
mkdir -p ~/.radar
cp <from-existing-box>/.radar/sync.env ~/.radar/sync.env
chmod 600 ~/.radar/sync.env

# 5. Verify
lab whoami        # should print your box ID
lab ping          # should print latency
lab heartbeat     # should write to ledger
lab tail 5        # should show the heartbeat
```

### 10.2 Start the daemons

```bash
# Clock
launchctl load -w ~/Library/LaunchAgents/com.minilab.lab-clock.plist

# Executor
launchctl load -w ~/Library/LaunchAgents/com.minilab.lab-executor.plist

# Verify
launchctl list | grep lab-
```

### 10.3 Schedule your first act

```bash
lab schedule --at $(date -u -v+1M +%Y-%m-%dT%H:%M:%SZ) \
  route_to_devin "hello lab" \
  --box any \
  --acu-limit 1 \
  --idempotency-key "hello-$(date +%s)"
```

Wait one minute. Check `lab queue`. Check `lab tail`.

### 10.4 Check logs

```bash
tail -f ~/.lab/logs/lab-clock.out
tail -f ~/.lab/logs/lab-executor.out
tail -f ~/.lab/logs/lab-clock.err
tail -f ~/.lab/logs/lab-executor.err
```

---

## 11. Files and Where They Live

| File | Purpose |
|------|---------|
| `~/cli/src/main.rs` | The `lab` CLI source (single file, ~3200 lines) |
| `~/cli/Cargo.toml` | Build config |
| `~/cli/launchd/*.plist` | LaunchAgent definitions |
| `~/.cargo/bin/lab` | Symlink to built binary |
| `~/.radar/sync.env` | Supabase credentials |
| `~/.radar/.notify.env` | Maileroo credentials |
| `~/.lab/budget.json` | ACU budget state |
| `~/.lab/clock.state.json` | Idempotency keys seen by clock |
| `~/.lab/queue/` | Local execution queue |
| `~/.lab/logs/` | Daemon stdout/stderr |
| `~/.lab/PAUSE` | Human kill switch (create to stop) |
| `~/Meu-Lab/09_processes/lab/` | Process contracts and catalog |
| `~/Meu-Lab/17_LAB_FOUNDERS_GUIDE.md` | This document |

---

## 12. Principles (Read Before Operating)

1. **The ledger is the source of custody.** `logline_acts` is append-only. Every state change is a new row. Conformance verifies whether a row satisfies canonical hashing and process rules.
2. **The CLI is the only write path.** Nothing else holds Supabase write credentials. Read access may be exposed through `lab mcp`.
3. **Registration is free, processing is guarded.** Every observation is registered. Only complete records run.
4. **Composition is by hash, not mutation.** Cite prior records by `content_hash`. Never mutate the original.
5. **Ghosts are honest.** Every failure produces a material Ghost record. The ledger never silently drops anything.
6. **The clock is a metronome, not a musician.** It enqueues. It does not execute. It does not wait.
7. **Budget is a safety rail, not a ceiling.** Adjust `daily_acu_max` when needed. The default (20) is conservative.
8. **PAUSE is for humans.** Create `~/.lab/PAUSE` anytime. The clock keeps ticking. The executor stops starting new sessions.
9. **Share-nothing across boxes.** Each box has its own clock, executor, and queue. The ledger is the only coordination point.
10. **Devin provides the execution surface. The local Lab controls it.** Devin performs sessions. The local executor decides when to start them, under budget, pause, idempotency, and process-contract checks. Devin Web is used for visibility, playbooks, and session management. The MCP server bridges them at zero ACU cost.
11. **Projections are rebuildable, not authoritative.** If a dashboard or view diverges from the ledger, the projection is wrong, not the memory.
12. **The attention field is bounded.** Intelligence compounds through small, scored, remembered micro-consequences, not through omniscient dashboards.
13. **The Lab studies itself.** The scientific question is not whether agents can produce outputs, but whether a small institution can accumulate intelligence through many cheap, grammar-bound, scored, admitted, and remembered micro-consequences over time.

---

*Generated with [Devin](https://devin.ai)*
*Co-Authored-By: Devin <158243242+devin-ai-integration[bot]@users.noreply.github.com>*
