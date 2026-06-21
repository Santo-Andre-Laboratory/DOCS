# Devin Web ↔ Meu-Lab Integration Design

## 1. Executive Summary

This document proposes how to make the Meu-Lab repository "alive" by wiring it to the Devin Web engine through playbooks, automations, schedules, knowledge, and sessions.

**Current state:**
- Devin Web has 17 legacy playbooks that will be deleted and rebuilt.
- Meu-Lab has a clean process layer (`09_processes/lab/`) with 9 process contracts. The professional CORPUS layer contains 8 Lab skills that can be mapped to the new doctrine.
- The **single ledger** lives in Supabase project `ipfbjwhnhgbxoynqmfxz`, table `public.lab_log`. It is the canonical memory of the Santo André Laboratory.
- Devin Web has the execution engine (sessions, automations, schedules, knowledge, integrations with GitHub/Linear/Slack).

**Goal:**
- Devin Web becomes the **first external execution backend** used by the Lab.
- Meu-Lab remains the **institutional source of doctrine, process contracts, memory shape, composition rules, and evidence obligations**.
- The **Supabase `lab_log` table remains the single source of Lab memory**. Every process record, every envelope, every evidence closure must be queryable from there.
- Every playbook in Devin Web either implements, checks, wraps, or produces evidence for one or more Lab processes.
- Every automation is an **ingress bridge** that first registers the external event as Lab memory, then activates only if complete.
- Every schedule is a `schedule-target.v1` envelope over an existing Lab content record.

**Rule:** Before any Lab process is activated, consult `lab_log`. After any Devin session runs, write back to `lab_log`.

---

## 2. Devin Web Capabilities (as discovered)

### 2.1 Playbooks
- Stored at `app.devin.ai/settings/playbooks`.
- Can be invoked with `@playbook-name` or `!macro`.
- Can be attached to automations and sessions.

### 2.2 Automations
- Triggers: Slack, GitHub, Linear, Schedule, Webhook.
- Actions: Start session, Message session, Triage Devin, Email notification.
- Can use playbooks and tags.

### 2.3 Schedules
- Recurring cron-based sessions.
- Recommended way to run Devin on a schedule.
- Can attach a playbook.

### 2.4 Knowledge
- 19 notes currently exist, mostly ActGraph-era.
- Knowledge is injected into sessions based on triggers.
- Needs to be rewritten for Lab-era doctrine.

### 2.5 Sessions
- `devin_session_create`, `devin_session_search`, `devin_session_interact`, etc.
- Sessions are the execution unit.

### 2.6 Integrations
- Installed: GitHub, Bitbucket, Linear, Slack.
- MCP servers: Supabase, DeepWiki, etc.

### 2.7 MCP Server
- Base URL: `https://mcp.devin.ai/`.
- Tools for sessions, playbooks, knowledge, schedules, integrations.
- Automations API requires a Personal Access Token (PAT), not a service user key.

---

## 2.5 Single Ledger — Supabase `lab_log`

The canonical memory of the Santo André Laboratory is the `public.logline_acts` table in Supabase project `ipfbjwhnhgbxoynqmfxz`.

**Note:** A legacy `public.lab_log` table existed as a parallel journal. The CLI `lab` was migrated to write exclusively to `logline_acts`. `lab_log` is now deprecated and will be removed.

### Schema (as observed)

```text
content_hash          text           ← primary key, sha256 of JCS-canonical receipt
tuple_hash            text           ← sha256 of the 9 LogLine slots
receipt_version       text           ← logline.receipt.v0
act                   jsonb          ← the full LogLine receipt
who, did, this, when, confirmed_by, if_ok, if_doubt, if_not, status
aux                   jsonb          ← generated from act minus canonical fields
inserted_at           timestamptz    ← row insertion time
envelope_hash         text           ← set when in transit
sent_by, sent_to, sent_at, channel  ← transport metadata (envelope only)
```

### What is already there

- LogLine receipts from the ActGraph era (gate admissions, runs, etc.).
- New CLI heartbeats, scans, judge verdicts, audit drift, converge, manhattan receipts, notifications — all as canonical receipts.

### How the Lab uses it

- `memory-register.v1` → inserts a canonical receipt with `did = register`.
- `route_to_devin.v1` → reads target receipt by `content_hash`, then creates a Devin session.
- `evidence-closure.v1` → inserts a receipt with `did = attach_evidence` and evidence refs.
- `schedule-target.v1` → inserts a receipt with `did = schedule_target` and `aux.target_content_hash`.
- `projection-build.v1` → queries `logline_acts` and rebuilds a read model.

### Rule

> All Lab memory lives in `logline_acts`. No local file, no Devin session, no projection is authoritative unless it is registered there as a LogLine receipt.

---

## 3. Meu-Lab Process Layer

### 3.1 Active Processes

| Process ID | Class | Kind | Wakes | Purpose |
|------------|-------|------|-------|---------|
| `activate.memory_register.v1` | `content` | `memory` | none | Register anything without activating. |
| `activate.route_to_devin.v1` | `envelope` | `external_execution_route` | `devin_mcp` | Route a complete content record to Devin for execution. |
| `activate.evidence_closure.v1` | `evidence` | `evidence` | `evidence_store` | Attach/close evidence. |
| `activate.github_check.v1` | `effect` | `external_effect` | `github_app` | Publish to GitHub. |
| `activate.worker_run.v1` | `content` | `execution` | `local_worker` | Run local worker. |
| `activate.schedule_target.v1` | `envelope` | `schedule` | `scheduler` | Schedule future activation. |
| `activate.notification.v1` | `effect` | `notification` | `notifier` | Send notifications. |
| `activate.research_experiment.v1` | `content` | `research` | `local_worker`, `evidence_store` | Run experiment. |

### 3.2 Draft Processes

- `activate.projection_build.v1` | `projection` | `rebuildable_read_model` | Build a read model or view from registered Lab memory. Rebuildable from source records.
- `activate.external_effect_airlock.v1` | `effect` | `external_effect` | Generic airlock for crossing into external systems with reversibility class and blast radius controls.

### 3.3 CORPUS Skills

These skills live in `CORPUS/.agents/skills/` and map to Lab process contracts:

| Skill | Maps to |
|-------|---------|
| `lab-read-first` | Context loading before any Lab work. |
| `lab-run-experiment` | `activate.research_experiment.v1` |
| `lab-verify-run` | `activate.evidence_closure.v1` |
| `lab-critic` | Ghost detection / critique. |
| `lab-doc-audit` | Doc drift / fake wiring detection. |
| `lab-release-evidence` | Evidence release / GitHub check. |
| `lab-ui-lineage` | UI/projection lineage audit. |
| `lab-incident-postmortem` | Incident analysis. |

### 3.4 Local Schedules

- `daily_morning_brief.schedule.json`
- `weekly_doc_drift_audit.schedule.json`

These are local declarations. They need to be mirrored in Devin Web to actually run.

---

## 4. Match: Devin Web ↔ Meu-Lab

| Devin Web | Meu-Lab Role | Lab Process |
|-----------|--------------|-------------|
| Playbook | Procedure template | Implements, checks, wraps, or produces evidence for Lab processes. |
| Automation | Ingress bridge | First registers the external event as Lab memory; then activates only if complete. |
| Schedule | Cron envelope | `activate.schedule_target.v1` over an existing content record; never invents the target. |
| Knowledge | Always-on context | Doctrine, process contracts, canon rules, with explicit precedence tiers. |
| Session | Execution surface | `activate.route_to_devin.v1` envelope over a target content record. |
| GitHub integration | Effect channel | `activate.github_check.v1` |
| Slack integration | Notification channel | `activate.notification.v1` |
| Linear integration | Work intake | Creates `memory-register` or `research-experiment` records. |
| MCP server | Platform API | Used by local Lab CLI to orchestrate Devin Web. |

---

## 5. Proposed New Devin Web Playbooks

All old playbooks should be deleted. Rebuild these from the Lab process contracts:

### 5.1 Operational Playbooks

| Playbook | Macro | Purpose | Lab Process Binding |
|----------|-------|---------|---------------------|
| `Lab Morning Brief` | `!lab_morning_brief` | Daily brief: movement, blockers, ghosts, decisions. | Projection playbook; future binding: `activate.projection_build.v1`. |
| `Lab Weekly Synthesis` | `!lab_weekly_synthesis` | Weekly research synthesis across fronts. | Projection playbook; future binding: `activate.projection_build.v1`. |
| `Lab Doc Drift Audit` | `!lab_doc_drift_audit` | Detect stale docs, fake wiring, drift. | `lab-doc-audit` skill; may create `memory-register` + `evidence-closure`. |
| `Lab Custody Audit` | `!lab_custody_audit` | Verify run folders, evidence, hashes. | `lab-verify-run` + `lab-critic`; produces `evidence-closure`. |
| `Lab Morning War Room` | `!lab_war_room` | Canon validator + TODAY projection. | Projection playbook; future binding: `activate.projection_build.v1`. |

### 5.2 Execution Playbooks

| Playbook | Macro | Purpose | Lab Process Binding |
|----------|-------|---------|---------------------|
| `Lab Run Experiment` | `!lab_run_experiment` | Execute a research experiment. | `activate.research_experiment.v1` |
| `Lab Verify Run` | `!lab_verify_run` | Verify a run folder and close evidence. | `activate.evidence_closure.v1` |
| `Lab Critic` | `!lab_critic` | Critique a result for unsupported claims. | `lab-critic` skill |
| `Lab Fix Red Gate` | `!lab_fix_red_gate` | Repair failed conformance or broken build. | `activate.worker_run.v1` + `github-check.v1` |
| `Lab Release Evidence` | `!lab_release_evidence` | Publish evidence to GitHub. | `activate.github_check.v1` |
| `Lab New Agent` | `!lab_new_agent` | Bootstrap a new agent/skill. | `memory-register` + `worker-run` |
| `Lab New Grammar` | `!lab_new_grammar` | Define a new grammar/scorecard. | `memory-register` |
| `Lab UI Lineage` | `!lab_ui_lineage` | Audit UI/projection lineage. | `lab-ui-lineage` skill |
| `Lab Incident Postmortem` | `!lab_incident_postmortem` | Analyze an incident. | `lab-incident-postmortem` skill |

### 5.3 Governance Playbooks

| Playbook | Macro | Purpose |
|----------|-------|---------|
| `Lab Read First` | `!lab_read_first` | Always-on context loader. |
| `Lab Verify and Criticize` | `!lab_verify_and_criticize` | Combined verification + critique. |

---

## 6. Proposed Devin Web Ingress Automations

**Rule:** Every automation first registers the external event as Lab memory. Only complete records may create an activation envelope.

**Status:** Not yet created. Devin automations are currently created through the Devin Web UI. The `/v3beta1/organizations/{org_id}/automations` API rejects service-user keys; it requires a human Personal Access Token (PAT), which is in closed beta.

**Manual creation checklist below.** Use the Devin Web UI form: Automation name → Triggers → Instructions → MCPs → Limits → Devin mode → Network policy.

### 6.1 GitHub-triggered

| Trigger | Condition | First: Lab Record | Then: if complete |
|---------|-----------|-------------------|-------------------|
| PR opened | repo = Meu-Lab | `memory-register` of the PR as content. | Create `route_to_devin` envelope over the PR record for verification/critique. |
| CI check failed | conclusion = failure | `memory-register` of the CI failure. | Create `worker-run` or `route_to_devin` envelope for repair. |
| Issue comment starts with `/devin` | any | `memory-register` of the request. | Parse command; if complete, create `route_to_devin` envelope over the target content. |

### 6.2 Linear-triggered

| Trigger | Condition | First: Lab Record | Then: if complete |
|---------|-----------|-------------------|-------------------|
| Issue labeled `experiment` | label = experiment | `memory-register` of the issue. | If it contains experiment card, create `research-experiment` content record + `route_to_devin` envelope. |
| Issue labeled `doc-audit` | label = doc-audit | `memory-register` doc audit request. | Create `route_to_devin` envelope for doc audit. |
| Issue assigned to Devin | assignee = Devin | `memory-register` of the issue. | Create `route_to_devin` envelope after reading. |

### 6.3 Slack-triggered

| Trigger | Condition | First: Lab Record | Then: if complete |
|---------|-----------|-------------------|-------------------|
| Message in `#lab` | channel = lab | `memory-register` of the message. | Triage; if actionable, create `route_to_devin` envelope. |
| Reaction 🚨 | emoji = rotating_light | `memory-register` incident trigger. | Create `route_to_devin` envelope for incident postmortem. |

### 6.4 Webhook-triggered

| Trigger | Source | First: Lab Record | Then: if complete |
|---------|--------|-------------------|-------------------|
| Custom webhook | Local Lab scheduler | `schedule-target` envelope over existing content. | Scheduler evaluates target; if complete, activate. |

### 6.5 Schedule-triggered

| Trigger | Schedule | First: Lab Record | Then: if complete |
|---------|----------|-------------------|-------------------|
| Daily | 9:00 UTC | `schedule-target` envelope over `!lab_morning_brief` projection slot. | Generate projection brief. |
| Weekly | Monday 9:00 UTC | `schedule-target` envelope over `!lab_weekly_synthesis` projection slot. | Generate synthesis projection. |
| Weekly | Sunday 23:00 UTC | `schedule-target` envelope over `!lab_doc_drift_audit` request. | Run doc audit; produce evidence-closure. |

### 6.6 Manual Creation Checklist (Devin Web UI)

Create the following 9 automations in the Devin Web UI at `https://app.devin.ai/automations`.

#### GitHub automations (3)

| # | Automation name | Trigger | Instructions | MCPs | Network policy |
|---|---|---|---|---|---|
| 1 | `lab: github pr opened` | GitHub → PR opened on `Santo-Andre-Laboratory/Meu-Lab` | `!lab_read_first` then register PR as memory-register; if complete, create route_to_devin envelope for verification/critique. | GitHub | `api.devin.ai`, `api.github.com`, Supabase |
| 2 | `lab: github ci failed` | GitHub → Check run conclusion = failure on `Santo-Andre-Laboratory/Meu-Lab` | `!lab_read_first` then register CI failure as memory-register; if complete, create route_to_devin envelope for repair. | GitHub | `api.devin.ai`, `api.github.com`, Supabase |
| 3 | `lab: github /devin command` | GitHub → Issue comment starts with `/devin` on `Santo-Andre-Laboratory/Meu-Lab` | `!lab_read_first` then register request as memory-register; parse command; if complete, create route_to_devin envelope. | GitHub | `api.devin.ai`, `api.github.com`, Supabase |

#### Linear automations (3)

| # | Automation name | Trigger | Instructions | MCPs | Network policy |
|---|---|---|---|---|---|
| 4 | `lab: linear experiment` | Linear → Issue labeled `experiment` | `!lab_read_first` then register issue as memory-register; if contains experiment card, create research-experiment content record + route_to_devin envelope. | Linear, GitHub if needed | `api.devin.ai`, `api.linear.app`, Supabase |
| 5 | `lab: linear doc audit` | Linear → Issue labeled `doc-audit` | `!lab_read_first` then register doc audit request as memory-register; if complete, create route_to_devin envelope for doc audit. | Linear | `api.devin.ai`, `api.linear.app`, Supabase |
| 6 | `lab: linear assigned` | Linear → Issue assigned to Devin | `!lab_read_first` then register issue as memory-register; create route_to_devin envelope after reading target. | Linear | `api.devin.ai`, `api.linear.app`, Supabase |

#### Slack automations (2)

| # | Automation name | Trigger | Instructions | MCPs | Network policy |
|---|---|---|---|---|---|
| 7 | `lab: slack lab channel` | Slack → New message in `#lab` | `!lab_read_first` then register message as memory-register; triage; if actionable, create route_to_devin envelope. | Slack | `api.devin.ai`, Slack API, Supabase |
| 8 | `lab: slack incident` | Slack → Reaction 🚨 in `#lab` | `!lab_read_first` then register incident trigger as memory-register; create route_to_devin envelope for incident postmortem. | Slack | `api.devin.ai`, Slack API, Supabase |

#### Webhook automation (1)

| # | Automation name | Trigger | Instructions | MCPs | Network policy |
|---|---|---|---|---|---|
| 9 | `lab: webhook schedule-target` | Webhook → Custom HTTP POST from local Lab scheduler | `!lab_read_first` then register incoming schedule-target envelope; scheduler evaluates target; if complete, activate. | None | `api.devin.ai`, Supabase |

#### Common settings for all 9

- **Devin mode:** Normal
- **Run as creator:** enabled (sessions run as your user, not the Automations service)
- **Invocation limit:** 50 per hour (adjust as needed)
- **Spend limit per session:** define a sane cap (e.g., 2.0 ACU) unless emergency

---

## 7. Proposed Devin Web Schedules

Schedules are temporal envelopes over existing content or projection slots. A schedule does not invent the target; it re-evaluates and activates.

| Schedule | Cron | Target | Playbook | Output |
|----------|------|--------|----------|--------|
| Daily Morning Brief | `0 9 * * *` | Morning brief projection slot | `!lab_morning_brief` | Brief.md + decisions. |
| Weekly Research Synthesis | `0 9 * * 1` | Research synthesis projection slot | `!lab_weekly_synthesis` | Synthesis.md. |
| Weekly Doc Drift Audit | `0 23 * * 0` | Pending doc audit request | `!lab_doc_drift_audit` | Drift report + evidence-closure. |
| Daily War Room | `0 12 * * *` | War room projection slot | `!lab_war_room` | TODAY.md + index.html. |
| Nightly Experiment Queue | `0 2 * * *` | Queue of `research-experiment` records | `!lab_run_experiment` | Run queued experiments; produce evidence-closure. |

---

## 8. Proposed Knowledge Base Rewrite

The 19 existing knowledge notes are mostly ActGraph-era. Rewrite into these Lab-era notes with explicit precedence:

### Tier 0 — Always read first

| Note | Trigger | Content Source |
|------|---------|----------------|
| `Lab Structure` | `auto` | `00_STRUCTURE.md` |
| `Lab Terminology Transition` | `auto` | `12_TERMINOLOGY_TRANSITION.md` |
| `Lab Vision` | `auto` | `11_VISION.md` |
| `Lab Doctrine` | `auto` | `REGISTER_DOCTRINE.md` |

### Tier 1 — Process activation

| Note | Trigger | Content Source |
|------|---------|----------------|
| `Lab Process Catalog` | `auto` | `09_processes/lab/PROCESS_CATALOG.md` |
| `Lab Content vs Envelope` | `auto` | `CONTENT_ADDRESSABLE_COMPOSITION.md` |
| `Lab Activation States` | `auto` | `ACTIVATION_STATES.md` |
| `Lab Field Completion Rules` | `auto` | `FIELD_COMPLETION_RULES.md` |

### Tier 2 — Formal and task-specific

| Note | Trigger | Content Source |
|------|---------|----------------|
| `Lab Formal Foundations` | `auto` | `10_FORMAL_FOUNDATIONS_OF_LOGLINE.md` |
| `Lab Run Folder Standard` | When creating runs | `CORPUS/run_folder_standard/` |
| `Lab Devin Boundary` | When Devin outputs | `CORPUS/.devin/rules/devin-boundary.md` |
| `Lab No Fake Green` | When writing docs | `CORPUS/.devin/rules/no-fake-green.md` |
| `Lab Research Method` | When running experiments | `CORPUS/docs/professionalization/AI_CODE_LAB_OPERATING_STANDARD.md` |
| `Lab Verification & Critique` | When verifying | `CORPUS/docs/VERIFICATION_CRITIQUE_BRIEF_DECISION.md` |
| `Lab Security & Trust` | When handling secrets | `CORPUS/docs/security/` |
| `Lab External References` | When consulting standards | `CORPUS/SOURCE_REGISTRY.md` |

### Precedence rule

Tier 0 must be read before any Lab task. Tier 1 is loaded when activating or evaluating a process. Tier 2 is injected only when the task matches the trigger. No Tier 2 note may override Tier 0 or Tier 1 without explicit admission.

---

## 9. Proposed Local MCP Tools for Lab

The local `lab` CLI already talks to Supabase. These MCP tools expose Lab state to Devin Web:

| Tool | Purpose | Source / Sink |
|------|---------|---------------|
| `lab.list_processes` | List process contracts | `09_processes/lab/processes/*.md` |
| `lab.read_process` | Read one contract | `processes/*.md` |
| `lab.check_activation` | Check if a record can activate | `FIELD_COMPLETION_RULES.md` + contract + `lab_log` row |
| `lab.list_memory` | List registered records | Supabase `lab_log` |
| `lab.read_record` | Read one `lab_log` row by `content_hash` | Supabase `lab_log` |
| `lab.read_composition` | Read composition chain | `CONTENT_ADDRESSABLE_COMPOSITION.md` + `lab_log` joins |
| `lab.register_anything` | Register incomplete record | Inserts row into `lab_log` per `memory-register.v1.md` |
| `lab.submit_evidence` | Submit evidence | Inserts row into `lab_log` per `evidence-closure.v1.md` |
| `lab.schedule_target` | Create schedule envelope | Inserts row into `lab_log` per `schedule-target.v1.md` |
| `lab.projection_build` | Build a projection | Queries `lab_log` per `projection-build.v1.md` |
| `lab.github_check` | Publish GitHub check | Inserts `lab_log` row + calls GitHub API per `github-check.v1.md` |
| `lab.notification` | Send notification | Inserts `lab_log` row + calls notifier per `notification.v1.md` |

---

## 10. Activation Architecture

```text
┌─────────────────────────────────────────────────────────────────────┐
│                    Devin Web — First Execution Backend               │
│  ┌──────────┐  ┌──────────────────┐  ┌──────────┐  ┌─────────────┐  │
│  │ Playbooks│  │ Ingress Automations│  │ Schedules│  │ Knowledge  │  │
│  └────┬─────┘  └────────┬─────────┘  └────┬─────┘  └──────┬──────┘  │
│       │                   │                  │               │         │
│       └───────────────────┴──────────────────┴───────────────┘         │
│                           │                                          │
│                           ▼                                          │
│                    ┌─────────────┐                                   │
│                    │ Devin Session│ (execution route, not truth)      │
│                    └──────┬──────┘                                   │
└───────────────────────────┼────────────────────────────────────────┘
                            │
                            │ route_to_devin envelope
                            │ (reads / writes via lab CLI)
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    Supabase — Single Ledger                            │
│                        public.lab_log                                  │
│                         (source of memory)                             │
└─────────────────────────────────────────────────────────────────────┘
                            │
                            │ reads / writes
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         Meu-Lab Local                                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────┐ │
│  │ Process Layer│  │ CORPUS Skills│  │ Projections  │  │ Records  │ │
│  │ 09_processes/lab│  │ .agents/skills│  │ dashboards   │  │ on disk  │ │
│  └──────────────┘  └──────────────┘  └──────────────┘  └──────────┘ │
│                                                                      │
│  ┌─────────────────────────────────────────────────────────────────┐ │
│  │ lab CLI + MCP server                                             │ │
│  └─────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────┘
```

### 10.1 Typical Flow: Scheduled Experiment

```text
1. Devin Web Schedule fires at cron time.
2. Devin Web starts a session with `!lab_run_experiment_queue`.
3. Session queries Lab memory for pending `research-experiment` records.
4. Session resolves target_content_hash for the next record in queue.
5. Session reads Lab process contract `research-experiment.v1.md`.
6. Session checks activation via `lab.check_activation`.
7. If complete, session creates `route_to_devin` envelope over the record.
8. Devin executes the experiment; worker produces run folder + evidence bundle.
9. Session calls `lab.submit_evidence` to create `evidence-closure` record.
10. Optional: `lab.github_check` publishes result back to GitHub.
11. Optional: `lab.notification` sends Slack alert.
12. Idempotency: schedule uses `idempotency_key` to avoid duplicate runs.
13. Backpressure: if queue is full or worker busy, hold; do not spawn new sessions.
```

### 10.2 Typical Flow: GitHub PR

```text
1. GitHub PR opened on Meu-Lab.
2. Devin Web Ingress Automation fires.
3. Session registers a `memory-register` record about the PR.
4. Session reads Tier 0/Tier 1 knowledge.
5. If PR record is complete for verification, session creates `route_to_devin` envelope.
6. Session inspects the PR diff, runs tests, checks conformance.
7. Session produces critique report (projection, not truth).
8. Session creates `evidence-closure` record for the critique report.
9. Optional: `lab.github_check` posts the report as PR check.
10. Optional: `lab.notification` alerts Dan.
```

### 10.3 Universal Output Rule

Every Devin session must end by producing one of these Lab records:

- `memory-register` — for raw material, doubts, or incomplete observations.
- `evidence-closure` — for verified results, reports, or artifacts.
- `route_to_devin` — if the session itself needs to be routed to another execution surface.

No Devin output is admitted truth. It is material or evidence candidate.

---

## 11. Open Decisions

1. **Local worker**: Will Meu-Lab have a local worker runtime, or will all execution go through Devin Cloud?
2. **Lab memory store**: SQLite, PostgreSQL, or MongoDB as invisible projection?
3. **Authentication**: Devin Web automation API needs a PAT (not service user). Who owns the PAT?
4. **Idempotency key namespace**: How do we namespace `idempotency_key` across Devin Web, Lab CLI, and local workers?
5. **Backpressure threshold**: How many pending `route_to_devin` envelopes may exist before the scheduler holds?
6. **Projection store refresh**: How often do projection-build outputs get rebuilt and where do they live?

---

## 12. Devin Web Rebuild Log

- **2026-06-21** — Deleted 17 legacy playbooks via `devin_playbook_manage`.
- **2026-06-21** — Deleted 19 legacy knowledge notes via `devin_knowledge_manage`.
- **2026-06-21** — Created 16 Lab-era playbooks via `devin_playbook_manage`.
- **2026-06-21** — Created 16 Lab-era knowledge notes (4 Tier 0 + 4 Tier 1 + 8 Tier 2) via `devin_knowledge_manage`.
- **2026-06-21** — Created 5 Lab-era schedules via `devin_schedule_manage`.
- **Pending** — Ingress automations documented for manual creation in Devin Web UI (API requires PAT in closed beta).

---

## 13. Next Steps

1. **~~Delete the 17 legacy Devin Web playbooks~~** ✅ Done.
2. **~~Delete the 19 legacy knowledge notes~~** ✅ Done.
3. **~~Create the `activate.route_to_devin.v1` process contract~~** ✅ Done.
4. **~~Create the new Lab-aligned playbooks~~** ✅ Done.
5. **~~Rewrite the 19 knowledge notes~~** ✅ Done.
6. **~~Create the Devin Web schedules~~** ✅ Done.
7. **Create the Devin Web ingress automations** ⏳ Pending — requires user PAT.
8. **Implement the local `lab` MCP server** with the proposed tools.
9. **Wire the first end-to-end flow**: Daily Morning Brief or Lab Run Experiment.

---

## 14. Key Principle

> Devin Web is the first execution backend used by the Lab.  
> Meu-Lab is the doctrine, process catalog, memory shape, composition law, and evidence standard.  
> The Supabase `logline_acts` table is the single ledger of Lab memory.  
> Every Devin session is a route of execution, not a source of truth.  
> Every Lab record is a LogLine receipt, content-addressed, composable, and non-mutating.  
> Registration is open. Activation is contractual. Evidence returns to the ledger. Projections are rebuildable.
