# Weekly Research Synthesis — Projection Candidate

- **projection_type:** `weekly_research_synthesis`
- **status:** `candidate` (projection, not authority — not admitted, no consequence)
- **produced:** 2026-07-06T09:02Z
- **ledger window (last 7 days):** 2026-06-29T00:00Z → 2026-07-06T09:02Z
- **source ledger:** `logline_acts` on `santoandre.database` (`ipfbjwhnhgbxoynqmfxz`)
- **secondary ledger checked:** `logline_acts` on `lab.database` (`dtmhymciiwinnjhljozl`) — **0 rows**
- **confirmed_by:** `ledger_query:logline_acts:window[2026-06-29..2026-07-06]`

> This is a rebuilt read model over the Act timeline. It admits nothing, seals nothing,
> and creates no institutional consequence. Every claim is either cited to a ledger record
> or explicitly marked **Ghost** (preserved doubt / no evidence). Do not treat as truth.

---

## Headline

**No Acts were registered in the 7-day window (2026-06-29 → 2026-07-06).** In either ledger.

- Last 7 days: **0 acts** — measured both by `inserted_at` and by the `when` slot.
- Most recent Act in the ledger: **2026-06-24T13:23Z** (12 days before this report).
- Total acts (all time, `santoandre.database`): **777**, earliest 2026-06-10, latest 2026-06-24.
- Per-front acts in window: **0 for all 10 fronts.**

Because the window is empty, this synthesis reports the honest state (nothing moved this
week) and, for context only, characterizes the most recent prior activity burst
(2026-06-21 → 2026-06-24), clearly dated and **outside** the 7-day window.

---

## Progress per front (last 7 days)

| Front | Lane | Acts in window | Experiment activity in ledger (all time) | Week status |
|---|---|---|---|---|
| pre-ghost-immune-recognition | A | 0 | EXP-001 ran + evidence + decision-gate (2026-06-22/24) | No movement this week |
| if-doubt-as-engine | A | 0 | none beyond baseline registration | **Ghost / no evidence** |
| ghost-records | A | 0 | none beyond baseline registration | **Ghost / no evidence** |
| tuple-chemistry | B | 0 | none beyond baseline registration | **Ghost / no evidence** |
| aux-to-pack-emergence | B | 0 | none beyond baseline registration | **Ghost / no evidence** |
| auditable-mathematical-simulation | C | 0 | none beyond baseline registration | **Ghost / no evidence** |
| projection-lies-and-rebuild-tests | C | 0 | none beyond baseline registration | **Ghost / no evidence** |
| epistemic-field-computing | D | 0 | none beyond baseline registration | **Ghost / no evidence** |
| human-ai-relay-as-actstream | D | 0 | card-lens v0 declared (2026-06-14) | No movement this week |
| failure-ecology | D | 0 | none beyond baseline registration | **Ghost / no evidence** |

"Baseline registration" = the profile / milestones / short-term-action set acts
(2026-06-14) that name every front; they are declarations, not experiment evidence.

### pre-ghost-immune-recognition (only front with prior experiment evidence)

All records below are **outside** the 7-day window and are cited for context only:

- `2026-06-22T02:08:35Z` — `run_experiment` → `experiment.exp-001.pre-ghost-detector` (status `activatable`)
- `2026-06-22T02:08:36Z` — `submit_result_evidence` → `evidence.exp-001.run-20260622` (status `activatable`)
- `2026-06-24T02:04:38Z` — `request_research_experiment` → `experiment.exp-001.pre-ghost-detector` (status `registered`)
- `2026-06-24T02:10:33Z` — `submit_result_evidence` → `experiment.exp-001.pre-ghost-detector.result` (status `candidate`)
- `2026-06-24T09:04:44Z` — `produce_morning_brief_projection` → `projection.morning-brief.2026-06-24` (status `candidate`)
- `2026-06-24T09:07:00Z` — `route_decision_to_dan` → `evidence-closure.exp-001.decision-gate.2026-06-24` (status `candidate`)

The 2026-06-24 morning-brief projection **reports** EXP-001 as `accuracy=1.0, 15/15 invariants passed, replay_hash verified`. This synthesis does **not** verify that claim; it is repeated as a candidate assertion and is subject to Ghost G1 below.

---

## Evidence-closures (last 7 days)

**None in window.** The only evidence-closure record in the ledger,
`evidence-closure.exp-001.decision-gate.2026-06-24` (status `candidate`), predates the
window and remains **unadmitted** — see Blocker B1.

## Projections (last 7 days)

**None in window.** Prior projections: `projection:morning-brief-2026-06-22` (`registered`)
and `projection.morning-brief.2026-06-24` (`candidate`). No weekly synthesis projection
existed before this candidate.

---

## Blockers

- **B1 — EXP-001 evidence awaits Dan admission.** `experiment.exp-001.pre-ghost-detector.result`
  and `evidence-closure.exp-001.decision-gate.2026-06-24` are both `status=candidate`. No admitting
  Dan decision Act is present in the ledger. This blocks progression of milestone
  `M06 / pre-ghost-immune-recognition` and, downstream, Lane A sequencing.
- **B2 — 9 of 10 fronts have no experiment card in the ledger.** Only ST06 (pre-ghost) has been
  executed. Milestones M01–M05, M07–M10 have no replayable evidence.
- **B3 — Ledger duality is unresolved.** `lab.database.logline_acts` is empty (0 rows);
  only `santoandre.database.logline_acts` is populated. Which ledger is canonical for future
  writes is not stated by any Act. (Also Ghost G2.)

---

## Ghosts (preserved doubts — not resolved to true/false)

- **G1 — EXP-001 perfect-score generalization.** Reported `accuracy=1.0` is on known fixtures.
  No evidence of performance on unseen / adversarial pre-ghost signals. Possible overfitting.
  (Carried forward from the 2026-06-24 morning brief; still open.)
- **G2 — Empty week is ambiguous.** Zero acts in the window could mean a genuine research pause
  **or** a broken ingestion / mis-routed writes (consistent with B3's empty `lab.database`).
  The ledger alone cannot distinguish these. No evidence either way.
- **G3 — Unadmitted EXP-001 closure.** `content_hash 9f660065…` remains a candidate; no admission
  Act found. Treating it as closed would be fake-green.
- **G4 — Front capability claims unsupported.** Milestone capability claims for every front
  except pre-ghost have no experiment/run/verification evidence in the ledger. Marked Ghost.

---

## Next experiments (proposed candidates — not admitted)

Ordered by the research profile's priority lanes and the short-term action set (ST01–ST10):

1. **EXP-002 / pre-ghost-immune-recognition** — re-run the detector against unseen / adversarial
   fixtures to test generalization and resolve **G1** (per the 2026-06-24 brief's own decision ask).
2. **ST02 / if-doubt-as-engine** (Lane A) — open first experiment card + run folder.
3. **ST03 / ghost-records** (Lane A) — open first experiment card + run folder.
4. **Resolve B1** — route EXP-001 candidate closure to Dan for an admit/reject decision before
   opening dependent M06→M-next work.
5. **Resolve B3/G2** — declare which `logline_acts` ledger is canonical and confirm ingestion is live,
   so a future empty week is unambiguous.

None of the above are scheduled or admitted here; they are candidate proposals for Dan / the Gate.

---

## Candidate Act (projection material, not admitted)

```json
{
  "who": "devin-c6ebec692cdf4464aad665d3a93a982e",
  "did": "produce_weekly_research_synthesis_projection",
  "this": "projection.weekly-research-synthesis.2026-07-06",
  "when": "2026-07-06T09:02:00Z",
  "confirmed_by": "ledger_query:logline_acts:window[2026-06-29T00:00Z..2026-07-06T09:02Z]:0_records; context_query:last_activity[2026-06-21..2026-06-24]",
  "if_ok": "route_to_dan_for_review",
  "if_doubt": "preserve_as_ghost",
  "if_not": "discard_projection",
  "status": "candidate",
  "process": "activate.memory_register.v1",
  "projection_type": "weekly_research_synthesis",
  "ledger_window": "2026-06-29T00:00Z to 2026-07-06T09:02Z",
  "acts_in_window": 0,
  "latest_act_in_ledger": "2026-06-24T13:23:19Z",
  "movement": [
    "No Acts registered in the 7-day window in either ledger."
  ],
  "blockers": [
    "B1: EXP-001 evidence closure (content_hash 9f660065...) is status=candidate; no Dan admission Act present.",
    "B2: 9 of 10 fronts have no experiment card in the ledger.",
    "B3: lab.database.logline_acts is empty; only santoandre.database is populated; canonical ledger undeclared."
  ],
  "ghosts": [
    "G1: EXP-001 accuracy=1.0 is on known fixtures; no evidence of generalization to unseen/adversarial data.",
    "G2: Empty 7-day window is ambiguous between a genuine pause and broken ingestion; ledger cannot distinguish.",
    "G3: EXP-001 closure remains unadmitted candidate; treating it as closed would be fake-green.",
    "G4: Capability claims for all fronts except pre-ghost-immune-recognition have no experiment evidence."
  ],
  "decisions_needed": [
    "DECISION: Admit or reject EXP-001 evidence closure candidate (content_hash 9f6600659fc147dd4d3014395a30ba5b7203f393fa481e1bab545ce66b0ab020).",
    "DECISION: Declare canonical logline_acts ledger and confirm ingestion is live (resolves B3/G2).",
    "DECISION: Schedule EXP-002 (pre-ghost, adversarial fixtures) and open Lane A cards ST02/ST03."
  ],
  "law": {
    "note": "Projection is a rebuildable read model, not authority. This candidate admits nothing.",
    "shape": "flat_nine_slots_plus_aux"
  }
}
```

_Not sealed: no `content_hash` / `tuple_hash` / `envelope_hash` are asserted here. Hashes are
produced by the Gate on admission, not by this session._
