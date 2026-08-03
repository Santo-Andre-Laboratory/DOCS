# Weekly Research Synthesis — window 2026-07-27 → 2026-08-03 (UTC)

Status: **projection candidate**. Not admitted. Not truth.
Produced by: Devin session (route, not authority) under `!lab_read_first` + `!lab_weekly_synthesis`.
Projection slot: `activate.projection_build.v1` (draft process — no binding exists yet).

## 0. Evidence boundary (read this before any number below)

| Source | Reachable this run | What it supports |
|--------|--------------------|------------------|
| `10_research/` in `Santo-Andre-Laboratory/DOCS` | yes | declared fronts, milestones, short-term actions, one experiment card |
| Git history of this repo | yes | commit activity in the window |
| `public.logline_acts` ledger (Supabase `santoandre.database`, ref `ipfbjwhnhgbxoynqmfxz`) | **no** | nothing — see G-01 |

The ledger query required by step 2 of the playbook **did not run**. Therefore this document
contains **no** experiment, evidence-closure, or projection counts from the ledger. Any
statement about ledger activity in the last 7 days is marked Ghost, not zero.

Commands run and results:

```text
mcp supabase get_project ipfbjwhnhgbxoynqmfxz     -> status: INACTIVE (paused)
mcp supabase execute_sql "select count(*) from public.logline_acts"
                                                  -> Connection terminated due to connection timeout
mcp supabase list_tables public                   -> Connection terminated due to connection timeout
mcp supabase restore_project ipfbjwhnhgbxoynqmfxz -> Cannot restore a project in read-only mode
git log --since=2026-07-27                        -> no commits in window
git log -1                                        -> 958b9ec 2026-06-21 initial commit
```

## 1. Front status (declared state only)

Every research record in `10_research/` carries `status: candidate` and `when: 2026-06-14T19:43:28Z`
(`declared_card_lens` at `2026-06-14T21:36:59Z`). None is admitted. Nothing was authored, changed,
or closed in this window at the repo level.

| Lane | Front | Milestone | Short-term action | Experiment card | Run folder / evidence |
|------|-------|-----------|-------------------|-----------------|-----------------------|
| A — Immune System | `if-doubt-as-engine` | M02 candidate | ST02 | none | none found |
| A | `ghost-records` | M03 candidate | ST03 | none (`EXP-001.first-fixture-run` named in profile only) | none found |
| A | `pre-ghost-immune-recognition` | M06 candidate | ST06 | `EXP-001` candidate (`experiment.exp-001.pre-ghost-detector`) | none found |
| B — Tuple / Pack Chemistry | `tuple-chemistry` | M01 candidate | ST01 | none | none found |
| B | `aux-to-pack-emergence` | M07 candidate | ST07 | none | none found |
| C — Shadow & Projection | `auditable-mathematical-simulation` | M05 candidate | ST05 | none | none found |
| C | `projection-lies-and-rebuild-tests` | M08 candidate | ST08 | none | none found |
| D — Population & Culture | `human-ai-relay-as-actstream` | M09 candidate | ST09 + `santo-andre.card-lens.v0` declared | none | none found |
| D | `failure-ecology` | M10 candidate | ST10 | none | none found |
| D | `epistemic-field-computing` | M04 candidate | ST04 | none | none found |

Progress per front this week, measured against the milestone success criteria
(experiment card + run folder + verification + critique + Dan decision candidate):

- **All 10 fronts: 0 of 4 criteria met with in-repo evidence.** `pre-ghost-immune-recognition`
  is the only front with criterion 1 (experiment card) satisfied, and it still lacks a run folder,
  verifier output, and critic output.
- No front has a `runs/YYYY-MM-DD/<program>/<task-id>/` folder in this repo, so the Run Folder
  Standard has no instance to verify against.

## 2. Blockers

- **B-01 — Ledger unreachable (hard).** `santoandre.database` is `INACTIVE`; the Supabase MCP
  connection is read-only, so `restore_project` is refused. Until it is restored by a human,
  no weekly synthesis can be evidence-backed, and the Monday 09:00 UTC synthesis schedule
  produces documents like this one instead of a projection over admitted Acts.
- **B-02 — Chain is not hash-bound.** `01_RESEARCH_PROFILE.act.json` declares
  `if_doubt: "do not accept dependent experiments until profile hash is filled from admitted Act"`.
  The profile is still `candidate` and no `content_hash` is present, so every milestone,
  short-term action, and `EXP-001` inherits an unresolved reference. `EXP-001.if_doubt`
  ("hold experiment until missing hashes or fixtures are resolved") is currently the active branch.
- **B-03 — No fixtures.** `EXP-001` requires fixture Acts and a minimum corpus of
  "10 fixture Acts or 3 real runs". Neither exists in the repo.
- **B-04 — Projection process is draft.** `activate.projection_build.v1` is draft, so this file
  cannot yet be a real projection build; it is a hand-made candidate.
- **B-05 — Secret committed (out of scope but blocking hygiene).** `.devin/config.local.json`
  is tracked in this repo and contains a bearer token for `mcp.devin.ai`. Rotation and removal
  from history are a human decision; flagged, not touched.

## 3. Ghosts (preserved uncertainty — unknown, not false)

- **G-01 — Ledger activity in the window is unknown.** Experiments, evidence-closures, and
  projections registered in `public.logline_acts` between 2026-07-27 and 2026-08-03 could not be
  read. Absence of evidence here is **not** evidence of absence: work may have happened via the
  `lab` CLI without touching this repo.
- **G-02 — Whether any front advanced outside the repo is unknown.** Run folders are local
  operational evidence and are not required to be committed here.
- **G-03 — Whether the weekly schedule (`0 9 * * 1`) actually fired in prior weeks is unknown.**
  No prior `Synthesis.md` exists in the repo, and no schedule execution record was inspected.
- **G-04 — Migration `2026-06-21_drop_legacy_lab_log.sql` state is unknown.** Marked Pending in
  `migrations/README.md`; its precondition check (`logline_acts` exists) could not be evaluated.

## 4. Next experiments / next actions (proposed, not scheduled)

1. **Restore the ledger** (human, Supabase owner): un-pause `santoandre.database`, or grant a
   non-read-only path, then re-run this synthesis to replace §1 counts with ledger-derived ones.
2. **Close B-02 before any run**: admit `santo-andre.research-profile.v1` through the Gate and fill
   its hash into the milestone/action/experiment chain. Everything in lane A is blocked behind this.
3. **Lane A first card**: build the `EXP-001` fixture corpus (10 fixture Acts) for
   `pre-ghost-immune-recognition`, then execute under the Run Folder Standard with
   `run.log`, `test.log`, `score.json`, `invariant_report.json`, `replay_hash.txt`, `report.md`.
   Acceptance is already declared: replay hash matches, invariants pass, score ≥ 0.75.
4. **Open the two remaining lane A cards** (`if-doubt-as-engine` ST02, `ghost-records` ST03) only
   after step 2, per their own `if_doubt` branches.
5. **Register G-01…G-04 as Ghost candidates** in the ledger once it is reachable, so that this
   week's uncertainty is preserved rather than silently overwritten by next week's synthesis.

## 5. Non-claims

- This document does not admit anything and creates no institutional consequence.
- It does not claim any front advanced this week; it claims only what the repo shows.
- It does not claim the ledger is empty.
- It is not authority; it is a rebuildable read over the sources listed in §0 and must be
  regenerated once the ledger is reachable.
