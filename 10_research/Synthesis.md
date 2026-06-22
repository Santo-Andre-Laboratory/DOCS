# Weekly Research Synthesis

**Period:** 2026-06-15 to 2026-06-22
**Status:** projection candidate (not authority)
**Source:** `logline_acts` query, `10_research/` fronts, repo state
**Produced by:** Devin session `devin-5c2e31c75cc347f2a6cf4dac642de261`

> This document is a projection. It is rebuildable from the ledger.
> It does not claim truth. Unsupported claims are marked Ghost.

---

## Ledger Activity Summary

| Metric | Value |
|---|---|
| Total acts (7 days) | 407 |
| Non-heartbeat acts | 130 |
| Heartbeats | 277 (first: Jun 21 17:23 UTC, last: Jun 22 06:17 UTC) |
| Active days | 5 of 7 (Jun 15, 16, 17, 21, 22) |
| Silent days | 3 (Jun 18, 19, 20) |
| Gate admissions | 29 |
| Unique actors | 18 |
| `judge` checks | 26 (all `down`) |

**Activity distribution:**

| Day | Acts |
|---|---|
| Jun 15 | 48 |
| Jun 16 | 8 |
| Jun 17 | 2 |
| Jun 18-20 | 0 |
| Jun 21 | 180 |
| Jun 22 | 169 |

---

## Progress Per Research Front

### Lane A — Immune System

#### Pre-Ghost Immune Recognition

**Movement:** This is the only front with active experiment evidence this week.

- `run_experiment` act registered by Devin session for `EXP-001.pre-ghost-detector` (Jun 22). Status: `activatable`.
- `submit_result_evidence` act registered with hash-bound artifacts (Jun 22). Status: `activatable`.
- Evidence summary: `f1_score: 1.0`, `accuracy: 1.0`, `replay_deterministic: true`, `invariants_passed: true`.
- 13 fixture Acts used (5 healthy, 8 pre-ghost).
- Acceptance criteria met per the act's own `acceptance_criteria` field.
- **Not admitted.** Both acts are `activatable`, awaiting Gate/Dan review.

**Ghost G-SYN-001:** Whether f1=1.0 on 13 fixtures represents genuine detection capability or fixture overfitting. No independent verification or critique act exists in the ledger for this run. The experiment may pass its own scorecard without passing the Lab's verification-critique chain.

**Next:** Admit or reject EXP-001 evidence. If admitted, run verification + critique cycle. Then open EXP-002 with broader corpus.

#### if_doubt as Engine

**Movement:** None. No experiment card, no run folder, no acts referencing this front in the 7-day window.

**Status:** Short-term action `ST02` (priority A) remains unstarted. Milestone M02 has zero progress.

**Next:** Open first experiment card per `ST02`.

#### Ghost Records

**Movement:** None. No experiment card, no run folder, no acts referencing this front in the 7-day window.

**Status:** Short-term action `ST03` (priority A) remains unstarted. Milestone M03 has zero progress.

**Next:** Open first experiment card per `ST03`.

### Lane B — Tuple / Pack Chemistry

#### Tuple Chemistry

**Movement:** Indirect only. The Lab Pack v0 declaration and admission (Jun 15) provides foundational material that this front's experiments will reference, but no front-specific experiment was opened.

- `santo-andre.lab-pack.v0` declared by Dan, admitted by Gate.
- `santo-andre.lab-pack.v0.contract` registered by claude.fable-5, admitted by Gate.
- `santo-andre.ecosystem-map.v0` registered by claude.fable-5, admitted by Gate.

**Status:** Short-term action `ST01` (priority B) remains unstarted. Milestone M01 has zero progress.

**Next:** Open first experiment card per `ST01`. The admitted Lab Pack provides confirmed substrate.

#### AUX to Pack Emergence

**Movement:** None. No acts referencing this front.

**Status:** Short-term action `ST07` (priority B) remains unstarted.

**Next:** Open first experiment card per `ST07`.

### Lane C — Shadow & Projection

#### Auditable Mathematical Simulation

**Movement:** None. No acts referencing this front.

**Status:** Short-term action `ST05` (priority C) remains unstarted.

**Next:** Open first experiment card per `ST05`.

#### Projection Lies and Rebuild Tests

**Movement:** Indirect only. The legislative reconciliation (Jun 22) is a real projection exercise — rule bundle derived from ledger + zip, registered as non-authoritative. This is relevant material for this front even though no formal experiment was opened.

- `registered.legislative_reconciliation.v1`: reconciliation report registered (claimed, not admitted).
- `registered.current_rule_projection.v1`: MongoDB projection map registered (claimed, not admitted).
- `proposed.rule_bundle.v1`: 27 keep_active, 2 deprecated, 1 conflict_needs_decision, 15 procedural_doctrine. Status: `candidate`.
- Both acts explicitly marked `non_authoritative: true`, `rebuildable: true`.

**Ghost G-SYN-002:** The rule bundle contains 1 `conflict_needs_decision` item. Its resolution status is unknown from the ledger.

**Next:** Open first experiment card per `ST08`. The reconciliation evidence is candidate material for this front.

### Lane D — Population & Culture

#### Human-AI Relay as Actstream

**Movement:** The Card Lens v0 declaration is the first substantive material for this front.

- `santo-andre.card-lens.v0` declared by Dan (Jun 14, inserted Jun 15), admitted by Gate.
- Defines `card/board/deck/table/hand/game` as UI nicknames for Acts.
- Explicit law: "no card is down until the gate admits it", "the nickname creates no authority".
- Links to `passport.minilab.work` as first card/table surface.

**Status:** This front now has its first admitted act. Short-term action `ST09` (priority D) can reference the Card Lens.

**Next:** Open first experiment card per `ST09`, using Card Lens as starting material.

#### Epistemic Field Computing

**Movement:** None. No acts referencing this front.

**Status:** Short-term action `ST04` (priority D) remains unstarted.

**Next:** Open first experiment card per `ST04`.

#### Failure Ecology

**Movement:** None directly. However, the engine awakening tests (Jun 21) where `evil-256` was refused (`verb-not-allowed`) and `inf-256` was refused (`mode-out-of-scope`) constitute real failure evidence that this front could study.

**Status:** Short-term action `ST10` (priority D) remains unstarted.

**Next:** Open first experiment card per `ST10`. The refused awakenings are candidate material.

---

## Infrastructure Events

### Engine Awakening System (Jun 21-22)

The `lab-256` engine tested a wake/awaken lifecycle:

| Engine | Mode | Result |
|---|---|---|
| selftest-256 | deterministic (`lab whoami`) | closed (OK) |
| harmless-256 | deterministic (`lab whoami`) | closed (OK) |
| evil-256 | deterministic (`lab new-command evil`) | **refused** (verb-not-allowed) |
| inf-256 | inference via membrane | **refused** (mode-out-of-scope) |
| harmless-8gb | deterministic (cross-box from 256) | closed (OK) |
| harmless-512 | deterministic (cross-box from 256) | closed (OK) |
| dan-entity | awaken-spec registered | registered (Jun 22) |
| dan-ws-entity | awaken-spec registered | registered (Jun 22) |

The refusals demonstrate that the permission boundary works: disallowed verbs and out-of-scope modes are rejected.

### Clock & Schedule

- `schedule_target` for `test-clock-tick` — scheduled and queued (Jun 21).
- `route_to_devin` for morning standup — scheduled for Jun 22 08:00 UTC.
- `queued` acts confirm the clock-tick pipeline works.

### Bell Tests (Jun 22)

- 2x `bell-test-ws` (WebSocket) — sent.
- 1x `bell-test-email` — sent.
- 1x `no-spec-test` (no-spec-noop) — sent.
- 2x `awakened` acts closed after bell tests.

### Ledger Write Proof (Jun 17)

- Dan proved `ledger.write.live` from source "casinha" — live write proof from the house.

### Legislative Reconciliation (Jun 22)

- Full rule reconciliation registered: 27 active, 2 deprecated, 1 conflict, 15 procedural doctrine.
- MongoDB projection collections written (non-authoritative).
- Rule bundle proposed as candidate.

---

## Blockers

| ID | Blocker | Evidence |
|---|---|---|
| B-SYN-001 | All 26 `judge` checks return `down` | `lab-256` self-assessment unhealthy throughout Jun 21-22 |
| B-SYN-002 | LAB_256 privacy permissions missing | `notify` act to Dan: "Accessibility, Input Monitoring, Screen Recording" needed |
| B-SYN-003 | EXP-001 evidence not admitted | Both `run_experiment` and `submit_result_evidence` remain `activatable` |
| B-SYN-004 | 3-day silence (Jun 18-20) | No acts of any kind — no heartbeat, no judge, nothing |
| B-SYN-005 | 9 of 10 fronts have zero experiment activity | Only pre-ghost-immune-recognition has evidence |

---

## Ghosts

| ID | Ghost | Reason |
|---|---|---|
| G-SYN-001 | EXP-001 f1=1.0 may be fixture overfitting | 13 fixtures is a small corpus; no independent verification or critique act exists |
| G-SYN-002 | Rule bundle has 1 unresolved conflict | `conflict_needs_decision: 1` — resolution unknown |
| G-SYN-003 | lab-256 persistent `down` may be judge miscalibration | All 26 judge acts return `down` but other lab-256 operations succeed |
| G-SYN-004 | 3-day silence cause unknown | No evidence whether Jun 18-20 gap was planned maintenance, outage, or intentional |
| G-SYN-005 | Heartbeat window starts Jun 21 only | No heartbeats before Jun 21 — unclear if heartbeat system was just deployed or was offline |

---

## Next Experiments (Suggested)

1. **Admit or reject EXP-001** — Gate review of pre-ghost detector evidence. This unblocks the entire Lane A pipeline.
2. **Open EXP cards for Lane A fronts** — `if-doubt-as-engine` (ST02) and `ghost-records` (ST03) are priority A with zero activity.
3. **Investigate lab-256 `down` status** — 26 consecutive `down` judges while other operations succeed. Either fix the health check or open a Ghost for judge calibration.
4. **Resolve rule bundle conflict** — The 1 `conflict_needs_decision` item needs Dan's decision.
5. **Run verification + critique on EXP-001** — Even if admitted, the verification-critique chain is not yet evidenced.

---

## Evidence Used

- `logline_acts` table in `santoandre.database` (Supabase project `ipfbjwhnhgbxoynqmfxz`), queried `inserted_at >= '2026-06-15T00:00:00Z'`.
- `10_research/01_RESEARCH_PROFILE.act.json` — 10 fronts, 4 priority lanes.
- `10_research/02_RESEARCH_MILESTONES.act.json` — 10 milestones (M01-M10).
- `10_research/03_SHORT_TERM_ACTIONS.act.json` — 10 short-term actions (ST01-ST10).
- `10_research/fronts/*/profile.md` — per-front profiles.
- `HANDOFF.md` — current state as of Jun 21.

## Unknowns

- Whether any experiment activity occurred outside `logline_acts` (e.g., local runs not registered).
- Whether the Jun 18-20 gap was planned.
- Whether bell-test results indicate full readiness or partial success.
- Whether `dan-entity` and `dan-ws-entity` awaken-specs (registered Jun 22) have been activated.

---

*This synthesis is a projection candidate. It is not admitted. It does not create authority. Mark as Ghost any claim that cannot be traced to a ledger act.*
