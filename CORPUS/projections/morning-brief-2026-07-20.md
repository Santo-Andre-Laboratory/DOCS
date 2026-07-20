# Lab Morning Brief — 2026-07-20 13:00 UTC

```yaml
record: memory-register
process_class: content
kind: memory
status: candidate-only
admission: not-claimed
projection_window:
  start: 2026-07-19T13:00:00Z
  end: 2026-07-20T13:00:00Z
owner_for_decisions: Dan
produced_by: devin-session:devin-c077082ee3134ac4ba3d265017ecfc8e
skill: lab-read-first
playbook: lab-morning-brief
rebuildable: yes
```

> This brief is a **projection candidate**, not truth, evidence closure, or an admitted Act.
> No merge, publication, notification, admission, or other external consequence was created.
> Git/PR evidence only; the `logline_acts` ledger was not queried (see limits). No admission is claimed.

## What changed vs the prior cycle

- **Automation moved this cycle.** Unlike the previous four cycles (07-14→07-19 showed
  0 in-window commits), two scheduled jobs fired and produced candidates inside the window:
  the nightly **doc-drift audit** (PR #27, 07-19 23:07Z) and the **weekly research synthesis**
  (PR #28, 07-20 09:07Z). The 07-19 morning brief (PR #26) landed at the window's start edge.
- **Brief cadence held.** After the 07-15→07-18 gap flagged last cycle, the morning brief,
  the nightly audit, and the weekly synthesis all ran on schedule this window.
- **PR backlog grew 25 → 28** (+3), all from this cycle's own candidate PRs. Still **0 merged,
  0 closed** all-time. `main` remains at the single initial commit (`958b9ec`, 06-21).

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `DOCS/00_STRUCTURE.md` + `DOCS/11_VISION.md` directly. Canon separations intact: projection ≠ authority, unknown ≠ false, Devin output = candidate, activation is contractual. | — |
| `lab-read-first` | Skill invoked from `DOCS/CORPUS/.agents/skills/lab-read-first`. | — |
| `public.logline_acts` | Not queried. No `lab` CLI on PATH; no Supabase/Mongo read credentials in session. | Ledger admissions and Act-level movement remain **unknown**. |
| Git activity | `git log --all --since=window` across all 4 repos. 3 in-window commits, all in DOCS on `devin/*` branches (below). | Authoritative for git; says nothing about the ledger. |
| Pull requests | `gh pr list` per repo: DOCS 28 open (1 draft), other repos 0 open. 0 merged / 0 closed all-time. | Non-merge = deferral **or** bottleneck; cannot distinguish from git alone. |
| CI | No `.github/workflows` in any of the 4 repos. | No CI to report — **absent**, not green. |
| Run folders | Only `CORPUS/run_folder_standard` templates + older EXP-001 run material on prior branches. No new run folder in window. | No qualified run executed/verified this cycle. |

## Cycle cards

### Card 1 — Movement: scheduled automation produced candidates on cadence

Three in-window commits, all DOCS `devin/*` branches:
- `58e6bd5` 07-19 13:05Z — morning brief 07-19 (PR #26, window-start edge)
- `3a3b311` 07-19 23:06Z — doc-drift audit findings (PR #27)
- `910cc80` 07-20 09:06Z — weekly research synthesis (PR #28)

This is the first cycle since 07-14 with observable job movement beyond a single brief. It
evidences that the audit and synthesis schedules are firing — **not** that their findings are
correct or admitted.

### Card 2 — Blocker: candidate pile-up with zero admissions (~29 days)

28 open PRs, 0 ever merged or closed since the 06-21 initial commit. Every automated cycle
adds candidates to a stack that only grows; `main` has never advanced. Whether this is a
deliberate register-only model or a stalled Gate is not decidable from git.

### Card 3 — Ghost: ledger state and Gate intent remain unobserved

The single ledger of record (`public.logline_acts`, Supabase `ipfbjwhnhgbxoynqmfxz`) was not
queryable this cycle, so admissions, Ghost accumulation, and doc-drift remediation status are
all **unknown, not empty**. Treat any inference of health, closure, or admission as unsupported.

`if_doubt`: rebuild this projection from the ledger, git history, open-PR checks, and
run-folder hashes once read-only ledger access is provisioned.

## Movement

- Doc-drift audit (#27) and weekly synthesis (#28) fired and produced candidates in-window.
- Morning-brief / audit / synthesis cadence held after last cycle's 4-day gap.
- PR backlog 25 → 28 (+3), entirely this cycle's own candidates.
- `main` unchanged since `958b9ec` (06-21 initial commit).
- PROJECTIONS / AUTOMATION / ATLAS: no in-window activity (last 06-22 / 06-21 / 06-17).

## Blockers

1. **28 open PRs, 0 admitted (~29 days).** Candidate stack grows every cycle; `main` frozen.
2. **No ledger read path.** No `lab` CLI or Supabase creds → briefs stay git-only projections.
3. **No CI in any repo.** No-fake-green / verification cannot be machine-checked.

## Risks / ghosts

1. **False quiet:** unqueried ledger ≠ inactive ledger.
2. **Fake green:** absence of CI is not passing CI.
3. **Backlog drift:** 28 unmerged candidates may diverge from registered memory over time.
4. **Self-referential automation:** cycles may keep producing candidates that never resolve.
5. **Candidate misuse:** this file must not become a hidden source of truth or be read as admission.

## Decisions for Dan (≤3)

1. **Set a Gate/backlog policy.** 28 PRs, 0 admissions in ~29 days — decide per stream whether
   candidates are admitted, kept register-only by design, or triaged/closed. Confirm the
   never-merge-to-`main` model is intentional vs a stuck Gate.
2. **Provision read-only ledger access** (`lab` CLI + scoped Supabase read) so briefs can
   observe `logline_acts` instead of projecting from git alone.
3. **Decide whether CI is in scope** for these repos; if yes, add a minimal conformance check
   so no-fake-green is enforceable.

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across
all repos; (3) open-PR reviews + CI checks; (4) run-folder artifact existence, evidence
obligations, idempotency, and hash matches. No admission is claimed.
