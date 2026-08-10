# Weekly Research Synthesis — 2026-08-03 → 2026-08-10

Status: **projection candidate**. Not admitted. Not truth.
Class: `projection` (candidate for `activate.projection_build.v1`).
Produced by: Devin session `devin-940d53be6f3c4a60a5078a7cd4cbcdf8` under `!lab_read_first` + `!lab_weekly_synthesis`.

This document is a rebuildable read model over inspected material. It creates no consequence,
admits nothing, and asserts nothing beyond the evidence listed below.

---

## 1. Evidence inspected

| Source | Access | Result |
|--------|--------|--------|
| `10_research/01_RESEARCH_PROFILE.act.json` | read | 10 fronts, 4 priority lanes, `status: candidate` |
| `10_research/02_RESEARCH_MILESTONES.act.json` | read | M01–M10, one per front, `status: candidate` |
| `10_research/03_SHORT_TERM_ACTIONS.act.json` | read | ST01–ST10, `status: candidate` |
| `10_research/fronts/*` | read | 10 front folders, each with `profile.md`, `MILESTONE_001`, `SHORT_TERM_ACTION_001` |
| `git log --since=2026-08-03` on `Santo-Andre-Laboratory/DOCS` | read | **0 commits in the window**; repo has a single commit dated 2026-06-21 |
| `runs/` run folders | attempted | **absent** — no run folder exists in this repo |
| `logline_acts` (Supabase `ipfbjwhnhgbxoynqmfxz`) | attempted | **not readable** — project status `INACTIVE` (paused); every SQL call terminated on connection timeout |

### Evidence gap (blocking)

The playbook's core input — experiments, `evidence-closure`, and `projection` records from the
last 7 days in `logline_acts` — **could not be read**. The Santo André Supabase project is
paused. No ledger claim in this document is therefore evidence-backed; the ledger section is a
Ghost, not a summary.

Restoring the project is an external effect and was not performed without review
(`Lab Devin Boundary`, `Lab Security & Trust` rule 7).

---

## 2. Progress per front — window 2026-08-03 → 2026-08-10

Movement in the window is measured over material this session could actually read
(repository state + git history). **No front shows movement in the window.** The table
records standing state, not weekly progress.

| Front | Lane | Standing artifacts (all `status: candidate`) | Movement in window | Chain position |
|-------|------|----------------------------------------------|--------------------|----------------|
| `if-doubt-as-engine` | A | profile, M02, ST02 | none observed | before experiment card |
| `ghost-records` | A | profile, M03, ST03 | none observed | before experiment card |
| `pre-ghost-immune-recognition` | A | profile, M06, ST06, **EXP-001 experiment card** | none observed | card issued, no sandbox/run |
| `tuple-chemistry` | B | profile, M01, ST01 | none observed | before experiment card |
| `aux-to-pack-emergence` | B | profile, M07, ST07 | none observed | before experiment card |
| `auditable-mathematical-simulation` | C | profile, M05, ST05 | none observed | before experiment card |
| `projection-lies-and-rebuild-tests` | C | profile, M08, ST08 | none observed | before experiment card |
| `epistemic-field-computing` | D | profile, M04, ST04 | none observed | before experiment card |
| `human-ai-relay-as-actstream` | D | profile, M09, ST09, `CARD_LENS.md`, `declared_card_lens.candidate.act.json` | none observed | lens declared, no experiment card |
| `failure-ecology` | D | profile, M10, ST10 | none observed | before experiment card |

Only one front (`pre-ghost-immune-recognition`) has reached the experiment-card step of the
operating chain. Nine fronts sit at short-term-action level. Zero fronts have a run folder,
verification, or critique in this repository.

Every milestone declares the same success criteria (experiment card + run folder +
verification/critique + Dan decision candidate) and the same minimum corpus (10 fixture Acts or
3 real runs). Against those criteria, **no milestone is met and none can currently be scored**,
because the run-folder substrate does not exist here.

---

## 3. Blockers

1. **Ledger unreadable.** Supabase project `ipfbjwhnhgbxoynqmfxz` is `INACTIVE`. Without it,
   `!lab_weekly_synthesis`, `!lab_morning_brief`, and `lab clock tick` have no input, and no
   weekly synthesis can be evidence-backed. Owner decision needed: restore, or declare the
   ledger intentionally cold and synthesize from repo only.
2. **No run-folder substrate.** `CORPUS/run_folder_standard/` defines the standard, but no
   `runs/YYYY-MM-DD/...` tree exists in this repository. Every milestone's success criteria
   depend on it, so all ten are structurally unreachable until one run folder exists.
3. **Chain stalls after the experiment card.** `EXP-001.pre-ghost-detector` names an evidence
   plan, autonomy budget, and acceptance thresholds, but no agent contract, sandbox provision,
   or execution trace follows it.
4. **Repo shows no activity in the window.** A single commit dated 2026-06-21 is the entire
   history. Either work is happening outside this repository (untracked by the synthesis input
   the playbook names) or the fronts are dormant.
5. **Two copies of the research tree.** `10_research/fronts/` and `CORPUS/research/fronts/` are
   identical except that the CORPUS copy of `EXP-001` carries `lab_process`,
   `lab_process_class`, and `composable` fields the `10_research` copy lacks. Two locations for
   the same material is a candidate hidden-source-of-truth risk; the divergence means a reader
   cannot tell which copy binds.

---

## 4. Ghosts

Recorded as preserved uncertainty. None of these is a claim of falsehood.

- **G-01 — Ledger silence is unmeasured.** Whether `logline_acts` contains zero acts in the
  window, or many that were unreadable, is unknown. Absence of access is not absence of acts.
  Resolve by reading the ledger once the project is reachable.
- **G-02 — Off-ledger work is unaccounted.** If experiments ran via the `lab` CLI, local run
  folders, or other repositories, this synthesis does not see them. Resolve by naming the
  authoritative surface for weekly movement.
- **G-03 — Milestone scoring is undefined without corpus.** "10 fixture Acts or 3 real runs,
  whichever exists first" has no observed counter. Resolve by producing the first fixture set.
- **G-04 — `EXP-001` readiness is unverified.** Its `if_doubt` branch says to hold until missing
  hashes or fixtures resolve; whether they resolved is unknown.
- **G-05 — Duplicate research tree authority is undeclared.** Which of `10_research/` or
  `CORPUS/research/` is the binding copy has not been stated anywhere read this session.
- **G-06 — Clock/executor liveness is unknown.** `HANDOFF.md` describes `lab clock` and
  `lab executor`, but nothing observed this session shows either running in the window.

---

## 5. Next experiments proposed

Ordered by unblocking value, not by lane priority. All are proposals; none is scheduled.

1. **Decide the ledger question** (owner: Dan). Restore `ipfbjwhnhgbxoynqmfxz` or declare it
   cold. Everything downstream in the weekly cycle depends on this single decision.
2. **Produce the Lab's first run folder** against `EXP-001.pre-ghost-detector`, following
   `CORPUS/run_folder_standard/RUN_FOLDER_STANDARD.md`. Deliberately small: fixture Acts only,
   local trace, `candidate_acts/` output, no admission. This converts lane A from paper to
   evidence and unblocks M06's success criteria.
3. **Verification + critique pass over that run**, producing an `evidence-closure` candidate or
   a Ghost. This exercises the operating chain end to end for the first time.
4. **Declare the binding research tree** with a `memory-register` candidate naming one of
   `10_research/` or `CORPUS/research/` as authoritative, resolving G-05.
5. **Open the first `ghost-records` experiment card** (lane A, ST03), using G-01…G-06 above as
   its input corpus — the Ghosts this synthesis produced are themselves a fixture set.

---

## 6. Non-claims

- This document does not claim any front progressed. It claims only that no movement was
  observed in the material it could read.
- This document does not claim the ledger is empty. It claims the ledger was unreachable.
- This document admits nothing, closes no evidence, and creates no consequence.
- No projection here is authority. If admitted, it is admitted as a projection candidate and
  remains rebuildable from the timeline.
