# Weekly Research Synthesis — 2026-08-17 (projection candidate)

Window: 2026-08-10T00:00:00Z → 2026-08-17T09:00:00Z (7 days).

This document is a **projection candidate** under `activate.projection_build.v1` (status: draft process).
It is not a Receipt, not an admitted Act, and not authority. Projections are rebuildable functions of
the timeline; if this document diverges from `public.logline_acts`, this document is wrong.

## Verified state

| Item | Result |
|---|---|
| `10_research/` fronts read | 10 fronts, 1 profile, 1 milestone set, 1 short-term action set |
| Ledger query for the window | **not executed — no evidence** |
| Repo commits inside the window | none observable (single-commit history after `git fetch --unshallow`) |

### Ledger access — no evidence

The single ledger is `public.logline_acts` in Supabase project `ipfbjwhnhgbxoynqmfxz`.
Step 2 of the synthesis procedure (query experiments, evidence-closures, and projections from the
last 7 days) **could not be executed**. Observed:

- `list_projects` / `get_project` report `status: INACTIVE` for `ipfbjwhnhgbxoynqmfxz`.
- `execute_sql` and `list_tables` fail with `Connection terminated due to connection timeout` (3 attempts).
- `https://ipfbjwhnhgbxoynqmfxz.supabase.co/rest/v1/logline_acts?limit=1` → curl exit 6 (host not resolved), HTTP `000`.

Therefore **every statement below about weekly movement is derived from repository files only**, which
are material, not ledger. No claim in this document is evidence-backed with respect to the ledger.
The corresponding Ghost is registered at `ghost.ledger-unreachable.candidate.act.json`.

## Progress per front

Declared corpus per milestone is "10 fixture Acts or 3 real runs". Declared success criteria per
milestone are: experiment card exists, run folder exists, verification + critique exist, Dan decision
candidate exists.

| Front | Lane | Milestone | Card in repo | Run folder | Verification | Critique | Dan decision | Weekly movement |
|---|---|---|---|---|---|---|---|---|
| if-doubt-as-engine | A | M02 | no (`SHORT_TERM_ACTION_001` only) | no | no | no | no | Ghost — no evidence |
| ghost-records | A | M03 | no | no | no | no | no | Ghost — no evidence |
| pre-ghost-immune-recognition | A | M06 | yes (`EXP-001.candidate.act.json`) | no | no | no | no | Ghost — no evidence |
| tuple-chemistry | B | M01 | no | no | no | no | no | Ghost — no evidence |
| aux-to-pack-emergence | B | M07 | no | no | no | no | no | Ghost — no evidence |
| auditable-mathematical-simulation | C | M05 | no | no | no | no | no | Ghost — no evidence |
| projection-lies-and-rebuild-tests | C | M08 | no | no | no | no | no | Ghost — no evidence |
| human-ai-relay-as-actstream | D | M09 | no (`CARD_LENS.md` + `declared_card_lens` candidate) | no | no | no | no | Ghost — no evidence |
| failure-ecology | D | M10 | no | no | no | no | no | Ghost — no evidence |
| epistemic-field-computing | D | M04 | no | no | no | no | no | Ghost — no evidence |

"Weekly movement" is `Ghost — no evidence` for all ten fronts because the ledger window could not be
read. This is *not* a claim that no work happened; it is preserved uncertainty.

Repo-only observations (material, not truth):

- All ten front profiles and all milestone/short-term-action candidates carry `status: candidate`,
  timestamped `2026-06-14T19:43:28Z`. None is admitted.
- The chain root `santo-andre.research-profile.v1` is itself a candidate, and its `if_doubt` says
  dependent experiments must not be accepted until the profile hash is filled from an admitted Act.
  So the whole research tree is currently gated at its root.
- `pre-ghost-immune-recognition/EXP-001` is the declared `first_experiment` and the only front with an
  experiment card. Its acceptance requires `replay_hash_matches`, `invariants_passed`, `score >= 0.75`
  — none of which have observable outputs in the repo.
- No `runs/YYYY-MM-DD/...` run folders exist anywhere in the repo, so the Run Folder Standard has no
  instances to verify.

## Blockers

1. **Ledger unreachable (hard).** Supabase project `ipfbjwhnhgbxoynqmfxz` is `INACTIVE`; DB and REST
   endpoints do not answer. Nothing can be registered, queried, or closed until it is restored.
   No restore capability is available to this session (the Supabase MCP surface exposes no
   `restore_project`), so this needs Dan.
2. **Root of the research chain is unadmitted.** `santo-andre.research-profile.v1` is a candidate;
   its own `if_doubt` blocks acceptance of dependent experiments. Every milestone and action inherits
   this block.
3. **No run folders.** Nine of ten fronts have no experiment card at all, so their M1 success criteria
   cannot begin to be satisfied.
4. **Weekly synthesis has no reproducible input.** Without a ledger read, this projection cannot be
   rebuilt or hash-compared, which is exactly the failure mode front
   `projection-lies-and-rebuild-tests` exists to study.

## Ghosts

| Ghost | Doubt preserved |
|---|---|
| `ghost.ledger-unreachable.candidate.act.json` | Whether any experiments, evidence-closures, or projections were registered in the 7-day window is unknown, not false. |
| Per-front weekly movement (10×) | Movement per front is unknown for the window; repo state is stale material from 2026-06-14. |
| EXP-001 execution state | Whether EXP-001 ever ran (and against which fixtures) is unknown; no `run.log`, `score.json`, or `replay_hash.txt` observable. |
| Profile hash | `source_pdf_sha256` is present but no admitted profile hash exists to bind dependents to. |

## Next experiments

Ordered by dependency, not ambition.

1. **Restore the ledger, then re-run this synthesis.** Nothing else in this list is verifiable first.
   Re-run produces a second projection candidate; compare the two.
2. **`projection-lies-and-rebuild-tests` / M08 — rebuild test on this document.** This synthesis is a
   natural first fixture: build it twice from the ledger and hash-compare. Deception mode to probe:
   a projection that reads confident while its input was unavailable.
3. **`pre-ghost-immune-recognition` / M06 — execute EXP-001 against fixture Acts.** The card, method,
   acceptance thresholds, and autonomy budget already exist; only the run folder is missing. Fixture
   corpus candidate: the 10 front candidate Acts in `10_research/fronts/`, which are known-weak
   (candidate status, unfilled hashes) and should trip the detector.
4. **`ghost-records` / M03 — use this week's Ghosts as corpus.** The Ghosts listed above are real,
   un-staged doubt produced by an actual failure, not fixtures.
5. **`failure-ecology` / M10 — classify this session's failure.** A paused ledger silently degrading a
   weekly synthesis into a repo-only reading is a concrete failure class worth naming.

## Non-claims

- No claim that research progressed or stalled during the window.
- No claim that the repository reflects ledger state.
- No claim that any front satisfies its M1 success criteria.
- This document admits nothing and creates no institutional consequence.

## Provenance

- Read: `10_research/01_RESEARCH_PROFILE.act.json`, `02_RESEARCH_MILESTONES.act.json`,
  `03_SHORT_TERM_ACTIONS.act.json`, `10_research/fronts/*/`.
- Commands run: `git fetch --unshallow`, `git log --since=2026-08-10`, `git rev-list --count HEAD`,
  `curl` against the project REST endpoint, Supabase MCP `list_projects` / `get_project` /
  `execute_sql` / `list_tables`.
- Produced by a Devin Web session (route of execution, not source of truth).
