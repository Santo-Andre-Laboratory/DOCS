# Lab Morning Brief — 2026-07-21 13:00 UTC

```yaml
record: memory-register
process_class: content
kind: memory
status: candidate-only
admission: not-claimed
projection_window:
  start: 2026-07-20T13:00:00Z
  end: 2026-07-21T13:00:00Z
owner_for_decisions: Dan
produced_by: devin-session:devin-27b1708263314ac78ec284a71f2c15bd
skill: lab-read-first
playbook: lab-morning-brief
rebuildable: yes
```

> This brief is a **projection candidate**, not truth, evidence closure, or an admitted Act.
> No merge, publication, notification, admission, or other external consequence was created.
> Git/PR evidence only; the `logline_acts` ledger was not queried (see limits). No admission is claimed.

## What changed vs the prior cycle

- **Quieter window than last cycle.** Last cycle (07-19→07-20) had three in-window candidates
  (brief + audit + weekly synthesis). This window produced **two**, and only one is a genuine
  new job: the **07-20 weekly doc-drift audit** (PR #30, 07-20 17:06Z). The prior morning brief
  (PR #29) landed at the window's start edge (07-20 13:05Z). The weekly research synthesis did
  **not** fire in this window (it is weekly; last ran 07-20 09:07Z as #28, before this window).
- **The 07-21 half of the window was empty.** Between 07-21 00:00Z and 13:00Z there were **zero**
  new commits or PRs across all four repos before this brief. This brief (→ PR #31) is the first
  activity of 07-21.
- **PR backlog grew 28 → 30** (+2), all DOCS, all this cycle's own candidate PRs. Still
  **0 merged, 0 closed** all-time in DOCS. `main` remains at the single initial commit
  (`958b9ec`, 06-21) — now **~30 days** with no admission and no advance.
- **The audit produced a real run folder this cycle** (unlike last cycle, which had none):
  `CORPUS/audit/runs/2026-07-20_doc_drift_audit/` with a manifest, command log, and 6 findings.

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `DOCS/00_STRUCTURE.md` + `DOCS/11_VISION.md` directly. Canon separations intact: projection ≠ authority, unknown ≠ false, Devin output = candidate, activation is contractual, registration is universal. | — |
| `lab-read-first` | Skill read from `DOCS/CORPUS/.agents/skills/lab-read-first`. | — |
| `public.logline_acts` | Not queried. No `lab` CLI on PATH; no Supabase/Mongo read credentials in session. | Ledger admissions and Act-level movement remain **unknown**. |
| Git activity | `git log --all --since=window` across all 4 repos. 2 in-window commits, both in DOCS on `devin/*` branches (below). | Authoritative for git; says nothing about the ledger. |
| Pull requests | `gh pr list` per repo: DOCS 30 open (1 draft, #21); PROJECTIONS / AUTOMATION / ATLAS 0 open. DOCS 0 merged / 0 closed all-time. | Non-merge = deferral **or** bottleneck; cannot distinguish from git alone. |
| CI | No `.github/workflows` in any of the 4 repos. | No CI to report — **absent**, not green. |
| Run folders | New this cycle: `CORPUS/audit/runs/2026-07-20_doc_drift_audit/` (manifest + logs + 6 findings, evidence-closure + memory-register records). No **qualified worker run** (execution) this cycle. | Run folder = operational evidence, not admitted; audit registers findings, does not fix them. |

## Cycle cards

### Card 1 — Movement: weekly doc-drift audit fired with a full run folder (PR #30)

`d6c4238` (07-20 17:06Z) registered the 2026-07-20 weekly doc-drift audit: 15 files, a
`manifest.json`, a command trace, and **6 findings** (F1–F4 carried & confirmed, F5 preserved as
a Ghost, **F6 new**). This evidences that the audit schedule fired and produced conformant
candidate material — **not** that the findings are admitted or that any doc was fixed (none was).
The audit also resolved a prior Ghost (`GHOST-2026-07-13-01`): the standalone `CORPUS` repo is
404 because the corpus was consolidated into `DOCS/CORPUS/`, not lost.

### Card 2 — Blocker: confirmed doc-drift keeps re-registering, never remediated

F1–F4 are high/medium **confirmed** drift findings (deprecated `lab_log` still called the
canonical ledger; `CURRENT_RUNNABLE_PROCESSES.md` lists deprecated `devin_session` as runnable;
frontmatter/body status contradiction; invented MCP write wiring). They have been **carried over
and re-registered every weekly audit for weeks and are all still open**. The audit registers; no
process admits a fix. This is the backlog pathology made concrete: material accumulates, nothing
closes.

### Card 3 — Ghost: ledger state and Gate intent remain unobserved

The single ledger of record (`public.logline_acts`, Supabase `ipfbjwhnhgbxoynqmfxz`) was not
queryable this cycle, so admissions, Ghost accumulation, and remediation status are all
**unknown, not empty**. Treat any inference of health, closure, or admission as unsupported.

`if_doubt`: rebuild this projection from the ledger, git history, open-PR checks, and
run-folder hashes once read-only ledger access is provisioned.

## Movement

- Weekly doc-drift audit (#30) fired in-window and produced a full run folder + 6 findings.
- Prior morning brief (#29) landed at the window-start edge (07-20 13:05Z).
- Weekly research synthesis did **not** fire this window (ran 07-20 09:07Z as #28, pre-window).
- The 07-21 00:00–13:00Z half of the window had **zero** new commits/PRs before this brief.
- PR backlog 28 → 30 (+2), entirely this cycle's own candidates.
- `main` unchanged since `958b9ec` (06-21 initial commit) — ~30 days.
- PROJECTIONS / AUTOMATION / ATLAS: no in-window activity (last 06-22 / 06-21 / 06-17).

## Blockers

1. **Confirmed doc-drift F1–F4 carried for weeks, never remediated.** Audits re-register the same
   high/medium findings each cycle; no process admits or applies a fix.
2. **30 open PRs, 0 admitted (~30 days).** Candidate stack grows every cycle; `main` frozen.
3. **No ledger read path.** No `lab` CLI or Supabase creds → briefs stay git-only projections.
4. **No CI in any repo.** No-fake-green / conformance cannot be machine-checked.

## Risks / ghosts

1. **False quiet:** an unqueried ledger ≠ an inactive ledger; the empty 07-21 half is a git fact only.
2. **Fake green:** absence of CI is not passing CI.
3. **Compounding drift:** F1–F4 confirmed findings re-registering weekly with no closure widens the
   gap between docs and canon.
4. **F5 Ghost open:** doc code-line citations (`src/main.rs:255`, `crates/lab-clock/...`) are
   unverifiable in this repo (CLI source lives elsewhere) — uncertainty, not falsehood.
5. **F6 stale map:** `ECOSYSTEM.md:102` still names the dead `CORPUS` repo and omits DOCS/AUTOMATION/PROJECTIONS.
6. **Candidate misuse:** this file must not become a hidden source of truth or be read as admission.

## Decisions for Dan (≤3)

1. **Decide a remediation path for confirmed doc-drift (F1–F4).** They are confirmed and have been
   carried for weeks; the audit only registers them. Decide who/what applies and admits fixes — at
   minimum regenerate `CURRENT_RUNNABLE_PROCESSES.md` (F2) and correct `ECOSYSTEM.md` (F6). Absent a
   closure path, weekly audits will keep re-registering the same drift indefinitely.
2. **Set a Gate/backlog policy.** 30 PRs, 0 admissions in ~30 days — decide per stream whether
   candidates are admitted, kept register-only by design, or triaged/closed. Confirm the
   never-merge-to-`main` model is intentional vs a stuck Gate.
3. **Provision read-only ledger access** (`lab` CLI + scoped Supabase read) so briefs can observe
   `logline_acts` instead of projecting from git alone.

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across
all repos; (3) open-PR reviews + CI checks; (4) run-folder artifact existence, evidence
obligations, idempotency, and hash matches. No admission is claimed.
