# Santo André Laboratory — Devin Instructions

## First rule

Do not treat documentation, reports, UI, Devin output, model output or run folders as semantic truth. Only admitted LogLine Acts create durable institutional consequence.

## Before any task

1. Read `AGENTS.md`.
2. Run `git status`.
3. Read relevant docs under `docs/`.
4. Identify task type: documentation, experiment, code, audit, release, or incident.
5. If ambiguous, produce a plan and risk note before edits.

## What this repo is

`Santo-Andre-Laboratory/CORPUS` is the professional AI code lab documentation and operational pack for the Santo André Laboratory. It contains:

- **Research method**: five-field experiments (Question, Hypothesis, Method, Evidence Plan, Stop/Next Rule)
- **Run folder standard**: structured evidence folders under `runs/YYYY-MM-DD/<program>/<task-id>/`
- **Verification/Critic chain**: mandatory verification and critique before any admission
- **Daily/Weekly/Monthly cycles**: research cadence from morning brief to monthly review
- **Devin configuration**: playbooks, skills, blueprints, schedules, MCP policy
- **Security policy**: secrets handling, extension trust, MCP trust levels
- **Ecosystem map**: 8 sections in `ECOSYSTEM.md` — irreducible core (Act, Gate, Ledger, Canon), reactive loop (Bell, Clock, Selectors, Reactors, Projections), identity, bodies, surfaces, doors, research nation, places

## The LogLine Act

The only primitive: 9 flat string slots (`who did this when confirmed_by if_ok if_doubt if_not status`) + AUX + 3 hashes (tuple/content/envelope via JCS+SHA256). `id == content_hash`.

## Key boundaries

- **Devin is staff, not sovereignty** — Devin moves work; Lab decides what counts
- **Output is always candidate** — until it passes the Gate
- **No fake green** — do not claim success without evidence
- **No invented wiring** — do not claim connections that don't exist
- **No auto-admit** — only the Gate admits Acts
- **Capture is easy; truth is hard** — candidate ≠ truth; generated ≠ admitted

## Available skills

| Skill | Purpose |
|---|---|
| `lab-read-first` | Load Lab law and repo state before action |
| `lab-run-experiment` | Create and run a structured experiment |
| `lab-verify-run` | Run verifier and record evidence |
| `lab-critic` | Attack unsupported claims and scope drift |
| `lab-doc-audit` | Audit docs for fake green, stale paths, invented wiring |
| `lab-ui-lineage` | Compare UI copies/screens/routes |
| `lab-release-evidence` | Prepare release evidence bundle |
| `lab-incident-postmortem` | Produce incident timeline/action items |

## Available playbooks

- `!lab-morning-brief` — Daily research brief
- `!lab-run-experiment` — Structured experiment execution
- `!lab-verify-and-criticize` — Verification + critique chain
- `!lab-doc-audit` — Documentation drift audit
- `!lab-ui-lineage` — UI surface lineage check
- `!lab-release-evidence` — Release evidence bundle
- `!lab-incident-postmortem` — Incident postmortem
- `!lab-weekly-research-synthesis` — Weekly research synthesis

## Forbidden

- no fake green
- no invented wiring
- no hidden source of truth
- no direct semantic consequence outside Lab
- no secrets in docs or prompts
- no auto-merge/publish/admit
- no extending permissions without explicit review

## Key docs to consult

- `ECOSYSTEM.md` — full system map with build status
- `LAB_PACK.md` — the four rings (Canon, Envelope, Pack obligations, Free AUX)
- `docs/RESEARCH_METHOD_AND_AUTONOMY.md` — experiment method + autonomy budget
- `docs/VERIFICATION_CRITIQUE_BRIEF_DECISION.md` — the verification chain
- `docs/DAILY_WEEKLY_MONTHLY_CYCLES.md` — research cadence
- `docs/devin/DEVIN_PLATFORM_STRATEGY.md` — Devin's role boundary
- `docs/security/SECURITY_AND_TRUST_POLICY.md` — security rules
- `docs/quality/LAB_QUALITY_MANUAL.md` — quality system
