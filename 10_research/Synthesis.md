# Weekly Research Synthesis — Projection Candidate

- window: 2026-07-20T00:00:00Z .. 2026-07-27T00:00:00Z
- status: candidate (projection, not authority)
- produced_by: devin session ee8db87b3b5d48a78e387e261f4c9735
- sources inspected: `10_research/01_RESEARCH_PROFILE.act.json`, `10_research/02_RESEARCH_MILESTONES.act.json`, `10_research/03_SHORT_TERM_ACTIONS.act.json`, `10_research/fronts/*`, git history of this repo
- ledger queried: `public.logline_acts` @ Supabase `ipfbjwhnhgbxoynqmfxz` — **query failed**

This document claims no truth. Every statement below is either a repo-file observation or an explicitly marked Ghost.

## 1. Ledger window — no evidence

`select` against `public.logline_acts` returned `Connection terminated due to connection timeout`; the project reports `status: INACTIVE` (paused). Two attempts, 2026-07-27.

Therefore, for the last 7 days:

- experiments registered: **no evidence**
- evidence-closures: **no evidence**
- projections built: **no evidence**

No absence of activity is claimed. The ledger was unreadable, not empty.

## 2. Repo-side movement in the window

`git log --since=14.days` returns nothing. The repository's only commit is `958b9ec` (2026-06-21). All research Acts under `10_research/` carry `when` timestamps of 2026-06-14, i.e. **outside** the window.

Observed repo state, all `status: candidate`:

- research profile `santo-andre.research-profile.v1`
- milestone set `santo-andre.research-milestones.v1`
- short-term action set `santo-andre.short-term-actions.v1`
- 10 front folders, each with `profile.md`, `MILESTONE_001.candidate.act.json`, `SHORT_TERM_ACTION_001.candidate.act.json`

## 3. Per-front state

| Front | Priority (ST) | Artifacts present | Experiment card | Run folder | Verification | Critique |
|---|---|---|---|---|---|---|
| tuple-chemistry | B | profile, milestone, action | no | no evidence | no evidence | no evidence |
| if-doubt-as-engine | A | profile, milestone, action | no | no evidence | no evidence | no evidence |
| ghost-records | A | profile, milestone, action | no | no evidence | no evidence | no evidence |
| epistemic-field-computing | D | profile, milestone, action | no | no evidence | no evidence | no evidence |
| auditable-mathematical-simulation | C | profile, milestone, action | no | no evidence | no evidence | no evidence |
| pre-ghost-immune-recognition | A | + `EXP-001.candidate.act.json` | yes (candidate) | no evidence | no evidence | no evidence |
| aux-to-pack-emergence | B | profile, milestone, action | no | no evidence | no evidence | no evidence |
| projection-lies-and-rebuild-tests | C | profile, milestone, action | no | no evidence | no evidence | no evidence |
| human-ai-relay-as-actstream | D | + `CARD_LENS.md`, `declared_card_lens.candidate.act.json` | no | no evidence | no evidence | no evidence |
| failure-ecology | D | profile, milestone, action | no | no evidence | no evidence | no evidence |

"no evidence" means this synthesis found none in repo or ledger — not that none exists.

Only two fronts carry material beyond the seed triplet:

- **pre-ghost-immune-recognition** — `EXP-001` (pre-ghost detector) is a fully-formed experiment card: question, hypothesis, deterministic-simulation method, 7-item evidence plan, stop/next rules, autonomy budget (3 cycles / 4h / 30 files), acceptance (`replay_hash_matches`, invariants, score ≥ 0.75). It is the only front where milestone success criteria could be attempted today.
- **human-ai-relay-as-actstream** — `card-lens.v0` declares card/board/deck/table/hand/game as UI nicknames over the single Act primitive, with the explicit anti-drift rule "if a card ever needs to be anything other than a LogLine Act, stop and open a ghost".

Every milestone (M01…M10) requires: experiment card + run folder + verification + critique + Dan decision candidate. By repo evidence, **0 of 10 milestones are met**; 1 of 10 has its first of four elements.

## 4. Blockers

1. **Ledger unreachable.** Supabase project `ipfbjwhnhgbxoynqmfxz` is paused. Until restored, no weekly synthesis can be evidence-based, and no session can honour the universal output rule by registering `memory-register` / `evidence-closure`.
2. **Profile not admitted.** `01_RESEARCH_PROFILE.act.json` `if_doubt`: "do not accept dependent experiments until profile hash is filled from admitted Act". `source_pdf_sha256` is present, but no admitted-Act hash. Every milestone and action is transitively held by this.
3. **No run folders.** No `runs/` tree exists in this repo, so the Run Folder Standard has no instances to verify against.
4. **All A-priority actions unstarted.** ST02, ST03, ST06 are priority A; only ST06 produced an artifact (EXP-001, still candidate).

## 5. Ghosts

- `ghost.ledger-window-unreadable.2026-07-27` — the 7-day `logline_acts` window could not be read; activity in that window is unknown, neither present nor absent.
- `ghost.profile-admission-hash-missing` — `santo-andre.research-profile.v1` names a source-PDF hash but no admitted-Act hash; dependent chain integrity is unverified.
- `ghost.exp-001-readiness-unverified` — EXP-001's `if_ok` requires a readiness check and verifier/critic assignment; no record of either was found.
- `ghost.repo-ledger-divergence` — whether repo candidates under `10_research/` correspond to registered records in `logline_acts` is unknown while the ledger is unreadable.
- `ghost.silent-week` — the repo shows no commits in the window. Whether work happened elsewhere (ledger, run folders, other surfaces) is unknown.

## 6. Next experiments (proposed, not scheduled)

1. Restore Supabase `ipfbjwhnhgbxoynqmfxz` under explicit human review, then re-run this synthesis against the real window; convert `ghost.ledger-window-unreadable` into an `evidence-closure` or a durable Ghost.
2. Fill the profile admission hash, or explicitly freeze dependent experiments per its `if_not` branch. This unblocks the whole chain and is cheap.
3. Execute EXP-001 (pre-ghost-immune-recognition) inside a Run Folder Standard tree: fixtures → deterministic run → `score.json` + `replay_hash.txt` → verifier → critic. It is the only card ready to run and would produce the Lab's first complete milestone evidence set.
4. Open first cards for ST02 (`if-doubt-as-engine`) and ST03 (`ghost-records`) — the other two priority-A actions — reusing EXP-001's card shape as the template.
5. Add a ledger-liveness check as a precondition of the weekly synthesis process, so a paused database surfaces as a named blocker rather than an empty report.

## 7. Claim ladder position

`observed (repo files) < inferred (per-front gaps) << verified (nothing) << admitted (nothing)`.

This file is a projection candidate. It is rebuildable from the sources named in the header and must not be treated as authority. Registration and admission remain with the Lab.
