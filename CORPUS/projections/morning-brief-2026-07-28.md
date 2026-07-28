# Lab Morning Brief — 2026-07-28 13:00 UTC

```yaml
record: memory-register
process_class: content
kind: memory
status: candidate-only
admission: not-claimed
projection_window:
  start: 2026-07-27T13:00:00Z
  end: 2026-07-28T13:00:00Z
owner_for_decisions: Dan
produced_by: devin-session:devin-eb80f3c85010447aba5eec91e43b1d1b
skill: lab-read-first
playbook: lab-morning-brief
rebuildable: yes
```

> This brief is a **projection candidate**, not truth, evidence closure, or an admitted Act.
> No merge, publication, notification, admission, or other external consequence was created.
> Git/PR evidence only; the `logline_acts` ledger was not queried from this session. No admission is claimed.

## What changed vs the prior cycle

- **The weekly doc-drift audit fired a second time, 18h after DA-001** — `17d440a` (07-27 17:04Z,
  PR #38) produced `CORPUS/audit/runs/2026-07-27_doc_drift_audit/` with **8 findings labelled F1–F8**,
  explicitly carrying forward the **2026-07-20 F1–F6** set and citing
  `CORPUS/audit/runs/2026-07-20_doc_drift_audit` as "last week's run". It does not mention DA-001.
  The Lab now holds **two parallel, unreconciled audit lineages** for the same corpus at the same
  commit `958b9ec`.
- **Correction to the 07-27 brief:** DA-001 was **not** "the first run folder ever in the repo".
  `CORPUS/audit/runs/2026-07-19_doc_drift_audit/`, `CORPUS/audit/runs/2026-07-20_doc_drift_audit/`
  and `runs/2026-06-22|23|24/pre-ghost-immune-recognition/` all pre-date it on unmerged branches.
  The prior brief (and the synthesis blocker it quoted) were reading only the `runs/` prefix.
- **First run folder this series whose hashes verify.** Re-running `gen_records.py` from
  `17d440a` in a clean checkout reproduced all 15 record files **byte-identical** (`sha256sum` diff
  empty) — idempotency and manifest hashes hold. This is the first time a brief in this series has
  actually re-verified a run folder rather than only checking artifact existence.
- **Backlog 36 → 38 open PRs**, still **0 merged / 0 closed all-time**; `main` still `958b9ec`
  (06-21) — now **~37 days with 0 admissions**. Both in-window artifacts became new candidates.
- **Ledger status unchanged and still unverified here.** No `lab` CLI, no Supabase credentials in
  session. The reported INACTIVE/paused state of `ipfbjwhnhgbxoynqmfxz` is carried from DA-001 F07
  and the 07-27 synthesis; it was **not** re-verified this cycle.

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `DOCS/00_STRUCTURE.md` + `DOCS/11_VISION.md`. Canon separations intact: registration permissive / activation contractual, projection ≠ authority, unknown ≠ false, Ghost preserved not coerced, 1–3 cards per cycle. | `00_STRUCTURE.md` is itself a confirmed drift finding (F8 / F04) and still opens as "Meu-Lab". |
| `lab-read-first` | Read from `DOCS/CORPUS/.agents/skills/lab-read-first/SKILL.md`; procedure followed (inspect state, smallest useful work, evidence + unknowns, candidate only). | — |
| `public.logline_acts` | **Not queried.** `which lab` → empty; no Supabase/ledger credentials in env. Paused-project state carried from DA-001 F07 and the 07-27 synthesis. | In-window Act-level movement is **unknown**, not empty. |
| Git activity | Fresh clones of DOCS / PROJECTIONS / AUTOMATION / ATLAS; `git log --all --since=2026-07-27T13:00Z`. **2 in-window commits, both DOCS branches:** `6edf5fe` (07-27 13:04Z, brief 07-27), `17d440a` (07-27 17:04Z, doc-drift audit 07-27). Repo tips unchanged: DOCS `958b9ec`, PROJECTIONS `e12f6cb`, AUTOMATION `9b16775`, ATLAS `d3e1e57`. | Authoritative for git; says nothing about the ledger. |
| Pull requests | DOCS **38 open** (#37 brief, #38 audit in-window), 0 merged / 0 closed all-time; PROJECTIONS / ATLAS / AUTOMATION 0 open (AUTOMATION 1 merged, 06-21). PR #38: `mergeable_state: clean`, 0 review comments, +1606/−0 across 19 files. | Non-merge = deferral **or** stuck Gate; git cannot distinguish. |
| CI | No `.github/workflows` in any of the 4 repos; commit status for `17d440a` is `pending` with **0 statuses**. | No CI to report — **absent**, not green. |
| Run folders | **One new in-window:** `CORPUS/audit/runs/2026-07-27_doc_drift_audit/` — `README.md`, `gen_records.py`, `manifest.json`, `logs/audit_commands.md`, `records/` (8 `memory-register` + 7 `evidence-closure`). **Verified:** re-generation reproduced all records byte-identical. **Against the Run Folder Standard it omits** `experiment_card`, `agent_assignment`, `sandbox_provision`, `input/`, `output/`, `trace/trace.logline.jsonl`, `artifacts/`, `admission/`, and uses `records/` instead of `candidate_acts/`. | Hashes verified; **admission** was neither performed nor attempted. |
| Prior briefs | `~/scratchpad/lab_morning_briefs/` holds 07-12..07-15, 07-19..07-23, 07-26, 07-27; **cadence held**. | Missing files evidence a missing artifact, not necessarily a missing schedule fire. |

## Cycle cards

### Card 1 — Movement: the audit loop produced its first *verifiable* run folder

`17d440a` (PR #38) is the strongest artifact the Lab has produced so far: a manifest with a stated
canonicalization rule (`sha256(JCS(record))`), a deterministic generator, a command log, and 15
records whose hashes **reproduce byte-for-byte** on re-run in a clean checkout. It changed no docs,
registered findings only, and claimed no admission. Against Verification & Critique this clears
conformance, idempotency, artifact existence, and hash match. Still incomplete: no scorecard, no
verifier/critic output, no `trace/`, and `records/` deviates from the standard's `candidate_acts/`.

### Card 2 — Ghost/blocker: the doc-drift audit has forked into two lineages

The same weekly program ran twice in 18h against the same commit and produced two mutually
inconsistent finding sets in different locations: DA-001 (`runs/2026-07-26/doc-drift-audit/DA-001/`,
**F01–F09**, `output/findings.json`, `candidate_acts/`) and the 07-27 run
(`CORPUS/audit/runs/2026-07-27_doc_drift_audit/`, **F1–F8**, `records/`, carrying the 07-20 lineage).
They largely describe the same drift under different IDs (e.g. DA-001 F01 ≈ 07-27 F2; DA-001 F02 ≈
07-27 F1) — so the *same* drift is now registered twice as distinct candidate material. The 07-27 brief
declared DA-001 the superseding set; the 07-27 audit ignored DA-001 entirely. **Why the program fired
twice is not observable from git** (the schedule's own configuration and fire log are unreadable here).
Preserved as a Ghost: this may be two schedules, one retried schedule, or a hand-run — unknown ≠ false.

### Card 3 — Risk: the unadmitted backlog is now the Lab's largest contradiction surface

38 open PRs, 0 ever merged or closed, `main` frozen ~37 days, ~26 candidate Acts added in the last
48h alone — and the backlog now contains, side by side, two audit sets that disagree about their own
numbering and a brief that misstates the repo's run-folder history. Every additional cycle increases
the cost of the eventual reconciliation, and the "first run folder" error shows briefs already
propagating each other's unreviewed claims. Whether this is deliberate register-only operation or a
stuck Gate remains **not observable** from git.

`if_doubt`: rebuild this projection from `logline_acts`, git history, open-PR checks, run-folder
hashes, and the automation schedule's own fire log once the ledger is resumed.

## Movement

- **2 in-window commits / 2 new PRs**, both in DOCS: #37 (morning brief 07-27, `6edf5fe`),
  #38 (weekly doc-drift audit 07-27, `17d440a`).
- **New run folder** `CORPUS/audit/runs/2026-07-27_doc_drift_audit/` — 19 files; 8 findings
  (F1–F8: 3 high, 3 medium, 2 low; 7 confirmed, F5 Ghost), 8 `memory-register` + 7
  `evidence-closure` records, manifest with per-record hashes.
- **Hash/idempotency verification passed** on that folder (independent re-generation, byte-identical).
- Two new findings this week: **F7** `ECOSYSTEM.md:85` tags Devin (ACP) `[built]` while every plan doc
  puts `lab-acp` in the future; **F8** `00_STRUCTURE.md` index omits `17_LAB_FOUNDERS_GUIDE.md` and
  `HANDOFF.md` and claims 309 files vs 313 tracked (incl. `test_hello.txt`).
- Brief cadence held (07-27 and 07-28 produced).
- DOCS PR backlog **36 → 38**, 0 merged / 0 closed all-time; `main` unchanged since `958b9ec` (06-21).
- No commits in PROJECTIONS, AUTOMATION, or ATLAS in-window.

## Blockers

1. **Audit lineage fork / duplicate weekly fire.** DA-001 (F01–F09) vs 07-27 run (F1–F8) describe the
   same drift at the same commit with different IDs, paths and record layouts. No remediation task can
   be scoped until one lineage is authoritative.
2. **Ledger unavailable / unverified.** No read path in session (no `lab` CLI, no credentials); the
   paused-project report (`ipfbjwhnhgbxoynqmfxz` INACTIVE) is carried, not confirmed. Without it there
   is no registration, no admission, no evidence closure, no ledger-based brief.
3. **38 open PRs, 0 admitted (~37 days).** `main` frozen; no recorded Gate/backlog policy.
4. **Confirmed high-severity doc drift unremediated** in both lineages: deprecated `devin_session`
   listed runnable, `lab_log` vs `logline_acts` contradiction, invented MCP write wiring / automations
   pointing at a nonexistent repo.
5. **Run folders remain partial** against the Run Folder Standard (no scorecard, verifier or critic
   output, no `trace/`, no `admission/`), and the two lineages use incompatible folder conventions.
6. **No CI in any repo**, so no independent check can gate any of the above.

## Risks / ghosts

1. **Ghost `ghost.audit-double-fire-2026-07-26_27`** — cause of the duplicate weekly audit is
   unobservable from git (schedule config and fire log unreadable). Not coerced into "bug" or "intent".
2. **Ghost `ghost.ledger-window-unreadable.2026-07-28`** — Act-level movement in-window is unknown, not
   zero. An unread ledger is not an empty ledger.
3. **F5 Ghost stands** (source-line citations to `src/main.rs`, `crates/lab-clock/...` unverifiable).
   Independently reconfirmed this session: `git clone Santo-Andre-Laboratory/CORPUS` → not found, and
   the org exposes only ATLAS, AUTOMATION, DOCS, PROJECTIONS. Absence ≠ deletion receipt.
4. **Briefs propagating unreviewed claims.** The 07-27 brief's "first run folder ever" is refuted by
   git; it had been inherited from the synthesis. Projections are citing projections.
5. **Fake green.** Absent CI is not passing CI; verified hashes prove *reproducibility*, not that any
   finding is true or admitted; a `manifest.json` is not an admitted audit.
6. **Decision-loop fatigue.** Gate policy and ledger access have recurred across many briefs with no
   recorded decision. If Dan already decided, that intent is recorded nowhere the brief can observe.
7. **Candidate misuse.** This file must not become a hidden source of truth or be read as admission.

## Decisions for Dan (≤3)

1. **Pick one doc-drift lineage and stop the double fire.** Declare either DA-001 (F01–F09) or the
   07-20/07-27 line (F1–F8) authoritative, retire the other's candidates, and fix the run-folder path
   convention (`runs/<date>/<program>/<task-id>/` per the standard vs `CORPUS/audit/runs/<date>_...`).
   Until then the same drift is registered twice and remediation cannot be scoped.
2. **Resume (or formally retire) the ledger Supabase project `ipfbjwhnhgbxoynqmfxz`, and give
   sessions a read path.** Carried, still the highest-leverage single act: while unavailable, every
   loop terminates in a repo-side candidate and no brief can be ledger-based. If the pause is
   intentional, record that so briefs stop reporting it as a blocker.
3. **Set and record a Gate/backlog policy for the 38 open PRs (0 admitted, ~37 days).** Confirm per
   stream whether candidates are admitted, kept register-only by design, or triaged/closed — and
   whether never merging to `main` is intentional. The confirmed, cheap high-severity doc fixes
   (deprecated process listed runnable, `lab_log` contradiction, invented MCP wiring) are waiting on
   this alone.

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all
repos; (3) open-PR reviews + CI checks; (4) run-folder artifact existence, evidence obligations,
idempotency and hash matches for both `CORPUS/audit/runs/2026-07-27_doc_drift_audit/` and
`runs/2026-07-26/doc-drift-audit/DA-001/`; (5) the automation schedule's fire/failure log (to explain
the double audit fire). No admission is claimed.
