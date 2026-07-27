# Lab Morning Brief — 2026-07-27 13:00 UTC

```yaml
record: memory-register
process_class: content
kind: memory
status: candidate-only
admission: not-claimed
projection_window:
  start: 2026-07-26T13:00:00Z
  end: 2026-07-27T13:00:00Z
owner_for_decisions: Dan
produced_by: devin-session:devin-2cad92c4aef641e69c5ddec95942fce0
skill: lab-read-first
playbook: lab-morning-brief
rebuildable: yes
```

> This brief is a **projection candidate**, not truth, evidence closure, or an admitted Act.
> No merge, publication, notification, admission, or other external consequence was created.
> Git/PR evidence only; the `logline_acts` ledger was not queried from this session. No admission is claimed.

## What changed vs the prior cycle

- **Movement resumed.** After a ~3-day silence, the window contains **3 commits / 3 PRs** (#34 brief,
  #35 doc-drift audit DA-001, #36 weekly research synthesis). The prior cycle had zero of everything.
- **First run folder ever lands in the repo tree:** `runs/2026-07-26/doc-drift-audit/DA-001/` with
  `output/findings.json`, 9 doc-audit `memory-register` candidates and 1 `evidence-closure` candidate.
  The prior synthesis explicitly listed "no `runs/` tree" as a blocker; that specific gap is now closed
  for one program.
- **Root cause for the ledger blind spot is now observed, not just assumed.** DA-001 (F07) reports the
  ledger Supabase project `ipfbjwhnhgbxoynqmfxz` is **INACTIVE (paused)**, with two SQL probes timing
  out; the 07-27 synthesis reproduced the same failure. Previous briefs recorded "no read path in
  session"; the audit indicates there is currently **no readable ledger at all**.
- **Doc-drift finding set was re-derived, not carried.** DA-001 supersedes the 07-20 F1–F6 set with a
  new **F01–F09** (5 high, 3 medium, 1 low; 7 confirmed, 1 partially confirmed, 1 ghost). The carried
  statuses used by the last several briefs should be considered replaced by DA-001.
- **Backlog grew 33 → 36 open PRs**, still **0 merged / 0 closed all-time**; `main` still `958b9ec`
  (06-21) — now **~36 days with 0 admissions**. Every new artifact this cycle also became a new
  unadmitted candidate.

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `DOCS/00_STRUCTURE.md` + `DOCS/11_VISION.md`. Canon separations intact: registration permissive / activation contractual, projection ≠ authority, unknown ≠ false, Ghost preserved not coerced, 1–3 cards per cycle. | Note: DA-001 F04 confirms `00_STRUCTURE.md`'s own inventory is stale. |
| `lab-read-first` | Read from `DOCS/CORPUS/.agents/skills/lab-read-first/SKILL.md`; procedure followed (inspect state, smallest useful work, evidence + unknowns, candidate only). | — |
| `public.logline_acts` | Not queried from this session (`which lab` → empty; no Supabase creds in env). DA-001 and the 07-27 synthesis both report the ledger project **INACTIVE/paused** with connection timeouts. | In-window Act-level movement is **unknown**, not empty. The pause is a quoted third-party observation, not re-verified here. |
| Git activity | Fresh clones of DOCS / PROJECTIONS / AUTOMATION / ATLAS; `git log --all --since=2026-07-26T13:00Z`. **3 in-window commits, all DOCS branches:** `f1078dd` (07-26 13:03Z, brief), `0bf0bcf` (07-26 23:06Z, DA-001), `38510d7` (07-27 09:04Z, synthesis). Repo tips unchanged: DOCS `958b9ec`, PROJECTIONS `e12f6cb`, AUTOMATION `9b16775`, ATLAS `d3e1e57`. | Authoritative for git; says nothing about the ledger. |
| Pull requests | `gh pr list`: DOCS **36 open** (#34, #35, #36 in-window), 0 merged / 0 closed all-time; PROJECTIONS / ATLAS 0 open; AUTOMATION 0 open (1 merged, 06-21). | Non-merge = deferral **or** stuck Gate; git cannot distinguish. |
| CI | No `.github/workflows` in any of the 4 repos; `statusCheckRollup` empty on all recent PRs. | No CI to report — **absent**, not green. |
| Run folders | **One new run folder in-window:** `runs/2026-07-26/doc-drift-audit/DA-001/`. Contains `README.md`, `output/findings.json`, `candidate_acts/` (9 + 1). Against the Run Folder Standard it **omits** `experiment_card`, `agent_assignment`, `sandbox_provision`, `input/`, `logs/`, `trace/trace.logline.jsonl`, `artifacts/`, `admission/`. | Artifact existence verified by `git show`; hashes and idempotency were **not** re-verified this cycle. |
| Prior briefs | `~/scratchpad/lab_morning_briefs/` holds 07-12..07-15, 07-19..07-23, 07-26. 07-24 / 07-25 remain absent; **cadence held for this cycle**. | Missing files evidence a missing artifact, not necessarily a missing schedule fire. |

## Cycle cards

### Card 1 — Movement: production restarted; all three scheduled loops fired

The daily brief (#34), the weekly doc-drift audit (#35, DA-001) and the weekly research synthesis (#36)
all produced artifacts in-window, ending the ~3-day silence and clearing the "weeklies overdue"
suspicion from the last cycle. Notably DA-001 is the **first real run folder** in the repo, which
answers a blocker the synthesis had raised in the same window. Cause of the earlier silence remains
unobserved — this is resumption evidence, not an explanation.

### Card 2 — Blocker (now diagnosed): the ledger is paused, so no loop can close

Two independent sessions report `ipfbjwhnhgbxoynqmfxz` as **INACTIVE** with SQL timeouts. That
reframes a long-standing ghost: briefs, audits and syntheses are not merely *unable to read* the
ledger from a given session — there is currently **no live ledger to register into**. Consequently
every artifact the Lab produces necessarily terminates as a repo-side candidate, and DA-001's own
"next action" (register candidates via the `lab` CLI) is blocked at step 1. Resuming the project is a
single infrastructural act that unblocks the audit chain, the synthesis, and the brief simultaneously.

### Card 3 — Ghost/risk: production accelerates while admission stays at zero

The Lab produced 3 PRs, 1 run folder and 11 new candidate Acts this cycle — and admitted none. Open
PRs went 33 → 36; `main` has been frozen ~36 days with 0 merges ever. Combined with Card 2, the
candidate backlog is now growing faster than any plausible manual review, and DA-001's findings
(F01–F09) supersede a finding set that earlier briefs were still carrying — i.e. **the unadmitted
backlog is starting to contradict itself**. Whether this is deliberate register-only operation or a
stuck Gate is **not observable** from git.

`if_doubt`: rebuild this projection from `logline_acts`, git history, open-PR checks, run-folder
hashes, and the automation schedule's own fire log once the ledger is resumed.

## Movement

- **3 in-window commits / 3 new PRs**, all in DOCS: #34 (morning brief 07-26), #35 (doc-drift audit
  DA-001), #36 (weekly research synthesis 07-27).
- **New run folder** `runs/2026-07-26/doc-drift-audit/DA-001/` — 12 files, 9 doc-audit
  `memory-register` candidates + 1 `evidence-closure` candidate + `output/findings.json`.
- **Weekly synthesis** (window 07-20..07-27) recorded: 0/10 milestones met by repo evidence; only
  `pre-ghost-immune-recognition` (EXP-001) and `human-ai-relay-as-actstream` (card-lens.v0) carry
  material beyond the seed triplet; ledger section returned "no evidence" (unreadable, not empty).
- **Doc-drift set refreshed:** F01–F09 (5 high / 3 medium / 1 low), replacing the 07-20 F1–F6 carry.
- Brief cadence held (07-26 and 07-27 both produced); 07-24 / 07-25 remain absent.
- DOCS PR backlog **33 → 36**, 0 merged / 0 closed all-time; `main` unchanged since `958b9ec` (06-21).

## Blockers

1. **Ledger project paused** (`ipfbjwhnhgbxoynqmfxz` INACTIVE; SQL timeouts). No registration, no
   admission, no evidence closure, no ledger-based brief. Reported by DA-001 F07 and the 07-27 synthesis.
2. **36 open PRs, 0 admitted (~36 days).** `main` frozen; no recorded Gate/backlog policy.
3. **F01–F09 doc drift unremediated**, including 5 high: deprecated `devin_session.v1` listed as
   runnable (F01), `lab_log` vs `logline_acts` contradiction (F02), automations wired to the
   nonexistent `Meu-Lab` repo (F03), and unverifiable live-ledger/migration claims (F07, ghost).
4. **DA-001's run folder is partial** against the Run Folder Standard (no trace, logs, input,
   scorecard, verifier/critic output, admission) — verification and critique cannot be completed on it.
5. **Research profile not admitted** — `if_doubt` on `01_RESEARCH_PROFILE.act.json` holds every
   milestone and dependent experiment transitively.
6. **No ledger read path in this session** (no `lab` CLI, no Supabase creds) and **no CI in any repo**.

## Risks / ghosts

1. **False quiet / false busy.** An unqueried, paused ledger ≠ an inactive Lab; equally, 3 PRs of
   projections are not 3 units of admitted consequence.
2. **Contradictory carried findings.** Briefs before this one carried the 07-20 F1–F6 labels; DA-001
   re-derives F01–F09 with different numbering. Anyone reading the backlog linearly will see two
   incompatible finding sets. Neither is admitted.
3. **`00_STRUCTURE.md` is itself drifted** (F04) yet is a baseline doctrine input to this brief.
4. **Ghost `ghost.ledger-window-unreadable.2026-07-27`** and the F07 ghost both stand: state of
   `public.lab_log`, the drop migration, and Devin playbook/schedule wiring are unverifiable (403/timeouts).
5. **Fake green.** Absent CI is not passing CI; a partial run folder is not a verified run; a
   `findings.json` is not an admitted audit.
6. **Decision-loop fatigue.** Gate policy and ledger access have now recurred across many briefs with
   no recorded decision; if Dan already decided, that intent is recorded nowhere the brief can observe.
7. **Candidate misuse.** This file must not become a hidden source of truth or be read as admission.

## Decisions for Dan (≤3)

1. **Resume (or formally retire) the ledger Supabase project `ipfbjwhnhgbxoynqmfxz`.** Highest
   leverage this cycle: while it is paused, no candidate anywhere in the Lab can be registered or
   admitted, and every loop — brief, audit, synthesis, experiment — terminates in a repo candidate.
   If the pause is intentional, record that so briefs stop reporting it as a blocker.
2. **Set and record a Gate/backlog policy for the 36 open PRs (0 admitted, ~36 days).** Confirm per
   stream whether candidates are admitted, kept register-only by design, or triaged/closed — and
   whether never merging to `main` is intentional. The backlog now contains superseded, mutually
   inconsistent finding sets (07-20 F1–F6 vs DA-001 F01–F09).
3. **Rule on DA-001's high-severity findings before doc repair.** F01/F02/F03 are confirmed and
   cheap to fix (deprecated process listed runnable, `lab_log` vs `logline_acts` contradiction,
   automations pointing at a nonexistent `Meu-Lab` repo). DA-001 deliberately edited nothing and waits
   on human review; a single decision unblocks the repair task.

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all
repos; (3) open-PR reviews + CI checks; (4) run-folder artifact existence, evidence obligations,
idempotency, and hash matches for `runs/2026-07-26/doc-drift-audit/DA-001/`; (5) the automation
schedule's fire/failure log. No admission is claimed.
