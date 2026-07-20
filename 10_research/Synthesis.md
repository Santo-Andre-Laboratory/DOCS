# Weekly Research Synthesis — Projection Candidate

- **kind:** projection (read model)
- **status:** candidate — NOT admitted, NOT authority
- **generated:** 2026-07-20T09:02Z (UTC)
- **window:** last 7 days (2026-07-13 → 2026-07-20)
- **projection binding:** `activate.projection_build.v1` (draft)
- **sources inspected:** `10_research/` on-disk candidate Acts; `public.logline_acts` (Supabase `ipfbjwhnhgbxoynqmfxz`) — **not reachable this run** (see Evidence).
- **law:** This document is a rebuildable projection of the timeline, not the ledger. It admits nothing. No claim here is truth. Unsupported claims are marked **[GHOST]**.

---

## 0. Evidence status (read this first)

| Source | Reachable | Evidence used |
|--------|-----------|---------------|
| `10_research/` candidate Acts (git working tree) | yes | profile, milestones, short-term actions, experiment cards on disk |
| `public.logline_acts` ledger (Supabase `ipfbjwhnhgbxoynqmfxz`) | **no** | none — project status `INACTIVE` (paused); REST host does not resolve; Supabase MCP is read-only and cannot restore |

**Consequence:** The required query — experiments, evidence-closures, and projections registered in `logline_acts` in the last 7 days — **could not be executed**. Any statement about ledger movement in the last 7 days is therefore **[GHOST]** (preserved uncertainty), not a finding of "no activity."

> **[GHOST] G0 — Ledger movement, last 7 days:** unknown. The single ledger is paused; no admitted Acts, evidence-closures, or projections could be read. `unknown ≠ false`. Resolution: restore project `ipfbjwhnhgbxoynqmfxz` (or supply a non-read-only path to `logline_acts`) and re-run this synthesis.

---

## 1. Fronts and milestones (from on-disk candidates)

Research profile `santo-andre.research-profile.v1` (authored 2026-06-14, **status: candidate**) declares 10 fronts across 4 priority lanes. Milestone set `santo-andre.research-milestones.v1` and short-term actions are likewise **candidate**, not admitted.

> **[GHOST] G1 — Profile/milestone admission:** the profile carries `if_doubt: "do not accept dependent experiments until profile hash is filled from admitted Act"`. No admitted profile hash is available on disk. All dependent experiments below inherit this doubt.

| Lane | Front | Question (abbrev.) | On-disk artifacts | First experiment |
|------|-------|--------------------|-------------------|------------------|
| A — Immune System | if-doubt-as-engine | Can `if_doubt` drive research vs. sink errors? | profile, milestone, STA (candidate) | `EXP-001.first-fixture-run` (placeholder) |
| A | ghost-records | Preserve absence/conflict/incompleteness as future work? | profile, milestone, STA (candidate) | `EXP-001.first-fixture-run` (placeholder) |
| A | pre-ghost-immune-recognition | Detect weak Acts before they become Ghosts? | profile, milestone, STA, **EXP-001 card** (candidate) | `EXP-001.pre-ghost-detector` (specified) |
| B — Tuple/Pack Chemistry | tuple-chemistry | Stable behavior of the 9-slot tuple as molecule? | profile, milestone, STA (candidate) | `EXP-001.first-fixture-run` (placeholder) |
| B | aux-to-pack-emergence | When does repeated AUX earn pack promotion? | profile, milestone, STA (candidate) | `EXP-001.first-fixture-run` (placeholder) |
| C — Shadow & Projection | auditable-mathematical-simulation | Simulation as evidence without becoming government? | profile, milestone, STA (candidate) | `EXP-001.first-fixture-run` (placeholder) |
| C | projection-lies-and-rebuild-tests | How do projections deceive; what rebuild tests reveal it? | profile, milestone, STA (candidate) | `EXP-001.first-fixture-run` (placeholder) |
| D — Population & Culture | human-ai-relay-as-actstream | Right relay between Dan/agents/Devin/models/Apps? | profile, milestone, STA, CARD_LENS, declared_card_lens (candidate) | `EXP-001.first-fixture-run` (placeholder) |
| D | failure-ecology | What ecology of failures makes the Lab safer/smarter? | profile, milestone, STA (candidate) | `EXP-001.first-fixture-run` (placeholder) |
| D | epistemic-field-computing | Do local epistemic states compose into a navigable field? | profile, milestone, STA (candidate) | `EXP-001.first-fixture-run` (placeholder) |

---

## 2. Progress per front (last 7 days)

Progress = admitted movement in the ledger. Because the ledger is unreachable, per-front weekly progress is **[GHOST]** for every front. Below is the *static on-disk state* (not weekly movement, not admitted).

- **pre-ghost-immune-recognition (Lane A):** most advanced on disk. Has a concrete experiment card `experiment.exp-001.pre-ghost-detector` with question, hypothesis, five-field method, evidence plan (`run.log`, `test.log`, `score.json`, `invariant_report.json`, `replay_hash.txt`, `report.md`, `candidate_acts/`), stop/next rule, autonomy budget (3 cycles / 4h / 30 files), and acceptance (`replay_hash_matches`, `invariants_passed`, `score_minimum 0.75`). Chain refs present but unadmitted. **[GHOST] G2 — no run folder, verification, critique, or Dan decision found on disk; weekly ledger execution unknown.**
- **human-ai-relay-as-actstream (Lane D):** has extra artifacts (`CARD_LENS.md`, `declared_card_lens.candidate.act.json`) beyond the standard set. Still candidate. **[GHOST] weekly movement unknown.**
- **All other 8 fronts:** carry only profile + milestone + a generic short-term action (e.g. `action.open-tuple-chemistry-first-card-v0`) whose first experiment is the placeholder `EXP-001.first-fixture-run`. No experiment card authored on disk. **[GHOST] weekly movement unknown.**

> No front can be reported as having admitted progress this week. Do not read the above as "no work happened" — read it as "ledger not queried; on-disk state is candidate-only."

---

## 3. Blockers

1. **B1 — Single ledger paused (hard blocker).** Supabase project `ipfbjwhnhgbxoynqmfxz` is `INACTIVE`; `logline_acts` cannot be read. The Supabase MCP is read-only and refused `restore_project` ("Cannot restore a project in read-only mode"). Blocks steps 2–4 of the weekly synthesis and every projection that reads memory. **Owner:** Dan. **Fix:** restore the project (dashboard) or provide a write-capable access path.
2. **B2 — Profile/milestones unadmitted.** Dependent experiments are frozen by the profile's own `if_doubt` until an admitted profile hash exists (G1). Blocks legitimate execution of any front's EXP-001.
3. **B3 — 9 of 10 fronts lack an experiment card.** Only pre-ghost-immune-recognition has a runnable card; the rest still point at placeholder `EXP-001.first-fixture-run`.

---

## 4. Ghosts (preserved uncertainty)

- **G0** — Ledger movement in the last 7 days: unknown (DB paused).
- **G1** — Profile/milestone admission hashes: absent.
- **G2** — pre-ghost EXP-001: no run/verification/critique/decision evidence located.
- **G3** — Whether any Devin session, automation, or `clock`/`executor` beat wrote acts this week: unknown (ledger unreachable; no local `~/.lab/queue` or budget files present on this machine).

---

## 5. Next experiments / next actions

Priority order, respecting Lab law (no admission, evidence-first):

1. **Restore the ledger** (`ipfbjwhnhgbxoynqmfxz`) or grant a non-read-only path, then **re-run `!lab_weekly_synthesis`** so §0–§4 can be backed by real `logline_acts` evidence. Until then this synthesis stands as a candidate projection only.
2. **Admit or explicitly doubt the research profile** so the profile hash exists; unfreeze dependent experiments (resolves G1/B2).
3. **Run pre-ghost-immune-recognition EXP-001** (`experiment.exp-001.pre-ghost-detector`) via `activate.research_experiment.v1` into a Run Folder; produce verification + critique + Dan-decision candidate. It is the only front ready to move.
4. **Author real experiment cards** for the remaining 9 fronts to replace the `EXP-001.first-fixture-run` placeholders, starting with Lane A (if-doubt-as-engine, ghost-records) to keep the immune-system lane coherent.

---

## 6. Provenance & non-claims

- This file is a **projection candidate**. It is not the ledger and confers no institutional consequence.
- No Act is admitted, merged, or published by producing this file.
- Statements sourced only from the git working tree are labelled as on-disk candidates; ledger-derived statements are **[GHOST]** because the ledger was unreachable.
- To register this projection as memory, route it through `activate.memory_register.v1` / `activate.projection_build.v1` under review — do not treat it as truth.
