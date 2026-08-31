# Weekly Research Synthesis — Projection Candidate

**Window:** 2026-08-24T09:02:00Z → 2026-08-31T09:02:00Z
**Process contract named:** `activate.projection_build.v1` (class `projection`, kind `projection`) — **draft** in `09_processes/lab/PROCESS_CATALOG.md`, so this document is a **projection candidate**, not an admitted projection.
**Activation state:** `pending_completion` — the process contract is draft and the ledger was unreachable, so no required evidence obligation can be satisfied.
**Author:** Devin (route of execution, not semantic authority).

> This document is not truth, not canon, and not a projection of the ledger. Every statement below is either (a) a repo-file observation, or (b) explicitly marked **Ghost** / **no evidence**.

---

## 1. Verified state (evidence: repository files only)

Evidence base: `Santo-Andre-Laboratory/DOCS` at commit `958b9ec` ("Initial commit: Santo Andre Laboratory canonical documentation", 2026-06-21). Commands run: `git log --since=2026-08-24` (zero commits), directory listing of `10_research/`.

| Front | Lane | Profile | Milestone candidate | Short-term action candidate | Experiment card | Run folder | Verification | Critique |
|---|---|---|---|---|---|---|---|---|
| `if-doubt-as-engine` | A | yes | `MILESTONE_001.candidate` | `SHORT_TERM_ACTION_001.candidate` | none | none | none | none |
| `ghost-records` | A | yes | candidate | candidate | none | none | none | none |
| `pre-ghost-immune-recognition` | A | yes | candidate | candidate | `EXP-001.candidate.act.json` | none | none | none |
| `tuple-chemistry` | B | yes | candidate | candidate | none | none | none | none |
| `aux-to-pack-emergence` | B | yes | candidate | candidate | none | none | none | none |
| `auditable-mathematical-simulation` | C | yes | candidate | candidate | none | none | none | none |
| `projection-lies-and-rebuild-tests` | C | yes | candidate | candidate | none | none | none | none |
| `human-ai-relay-as-actstream` | D | yes | candidate | candidate | none (has `CARD_LENS.md` + `declared_card_lens.candidate.act.json`) | none | none | none |
| `failure-ecology` | D | yes | candidate | candidate | none | none | none | none |
| `epistemic-field-computing` | D | yes | candidate | candidate | none | none | none | none |

Root research records, all with `status: candidate`:

- `10_research/01_RESEARCH_PROFILE.act.json` — `santo-andre.research-profile.v1`, `when: 2026-06-14T19:43:28Z`.
- `10_research/02_RESEARCH_MILESTONES.act.json` — M01–M10, one per front.
- `10_research/03_SHORT_TERM_ACTIONS.act.json` — ST01–ST10.

Every milestone M01–M10 declares the same success criteria: experiment card + run folder + verification + critique + Dan decision candidate. No `runs/` directory exists in this repository.

## 2. Ledger query — NO EVIDENCE

The single ledger is `public.logline_acts` in Supabase project `ipfbjwhnhgbxoynqmfxz`.

- `get_project` returned `status: INACTIVE` (project `santoandre.database`, eu-west-1, Postgres 17.6.1.127).
- Four attempts (`execute_sql` ×3, `list_tables` ×1) each failed: `Failed to run sql query: Connection terminated due to connection timeout`.
- The connected Supabase MCP server exposes no pause/restore capability, so the project could not be resumed from this session.

**Therefore: zero acts were read for the window. No experiment, evidence-closure, or projection activity in the last 7 days is confirmed or denied by this synthesis.**

Query to run once the project is restored:

```sql
select who, did, this, "when", status, confirmed_by, content_hash
from public.logline_acts
where "when" >= now() - interval '7 days'
order by "when" desc;
```

(Column names above are unverified — `information_schema` could not be read either.)

## 3. Progress per front — Ghost

**Ghost G-01 — weekly movement per front is unknown.** Repo-side material is unchanged since 2026-06-21, and the ledger is unreadable. Absence of repo commits is *not* evidence of absence of registered acts: the `lab` CLI writes to Supabase, not to this repository. Movement per front is therefore preserved as doubt, not reported as zero.

**Ghost G-02 — admission state of the research chain is unknown.** All ten fronts hold `status: candidate` records referencing `santo-andre.research-profile.v1` by name, not by hash (`01_RESEARCH_PROFILE.act.json` `if_doubt`: "do not accept dependent experiments until profile hash is filled from admitted Act"). Whether the profile was admitted, and whether the dependent chain is consequently unfrozen, cannot be determined without the ledger.

**Ghost G-03 — `EXP-001` (pre-ghost detector) outcome is unknown.** The experiment card exists with acceptance criteria (`replay_hash_matches`, `invariants_passed`, `score_minimum: 0.75`) and an autonomy budget (3 cycles, 4h, 30 files). No run folder, `score.json`, `replay_hash.txt`, verification, or critique exists in the repository. Whether it ran, and with what result, is doubt.

## 4. Blockers

1. **B-01 (hard) — ledger paused.** Supabase project `ipfbjwhnhgbxoynqmfxz` is INACTIVE. Nothing in the Lab can be verified, closed, or projected while this holds; this blocks every process whose evidence obligation resolves against `public.logline_acts`. Owner: Dan. Action: restore the project, then re-run this synthesis.
2. **B-02 — `activate.projection_build.v1` is draft.** There is no contract document under `09_processes/lab/processes/` for it (unlike the nine active/infra-dependent processes). A weekly synthesis has no runnable activation path, so it can only ever be registered via `activate.memory_register.v1` until the contract is written.
3. **B-03 — no run folders exist.** `CURRENT_RUNNABLE_PROCESSES.md` reports `activate.research_experiment.v1` as `experiment_worker_not_started`. Every milestone requires a run folder, so all ten M1 milestones are structurally unreachable until the experiment worker runs.
4. **B-04 — profile hash not bound.** The chain composes by name string, not `content_hash`, contradicting the root law ("composition is by content-addressed reference"). Until the admitted profile's hash is written into dependent records, the chain is name-bound material.

## 5. Next experiments (proposed, priority order)

Lane A first, per `01_RESEARCH_PROFILE.act.json` (`first_experiment: pre-ghost-immune-recognition/EXP-001`).

1. **Restore ledger, then re-run this synthesis** — precondition for everything else. Not an experiment.
2. **`pre-ghost-immune-recognition/EXP-001`** (ST06, 1 day, lane A) — run the deterministic pre-ghost detector over fixture Acts; produce run folder, `score.json`, `replay_hash.txt`, verifier and critic output. Already has a complete card; it needs a worker, not a design.
3. **`if-doubt-as-engine/EXP-001`** (ST02, lane A) — first card does not yet exist; write it before running.
4. **`ghost-records/EXP-001`** (ST03, lane A) — first card does not yet exist. Note: this week's synthesis itself generated three Ghosts (G-01..G-03), which are usable fixture material for this front.
5. **`projection-lies-and-rebuild-tests/EXP-001`** (ST08, lane C) — directly relevant to B-02: a synthesis document that cannot be rebuilt from memory *is* a projection lie. Suggested first rebuild test: drop and rebuild this file from `logline_acts` alone and compare hashes.

## 6. What this document does NOT do

- It does not admit any Act.
- It does not claim any front advanced or stalled during the window.
- It does not treat the repository as a source of truth about ledger state.
- It does not produce external consequence.
