# Weekly Research Synthesis

> **Status:** projection candidate. This document is a rebuildable projection, not authority.
> It does not claim truth. Unsupported claims are marked Ghost.
>
> **Period:** 2026-06-22 to 2026-06-29 (query window: last 7 days)
>
> **Source:** `public.logline_acts` on Supabase project `ipfbjwhnhgbxoynqmfxz`
>
> **Produced by:** Devin session `devin-08ab7158083244708c484fcd4dd79130`
>
> **Produced at:** 2026-06-29T09:00:00Z

---

## 1. Ledger Summary

| Metric | Value |
|---|---|
| Total Acts in ledger | 777 |
| Acts in period (Jun 22-24) | 222 |
| Heartbeats | 136 |
| Non-heartbeat Acts | 86 |
| Gate admissions | 19 (all `status: closed`) |
| Proposed rules | 9 (8 rules + 1 bundle) |
| Research experiment Acts | 4 (run, evidence, request, result) |
| Projections produced | 2 (morning brief, rule reconciliation) |
| ACP run sessions opened | 8 |
| ACP run steps observed | 8 |
| Judge (infra health) | 11 (all `status: down`) |
| Tests (bell/phoenix) | 7 (all `status: ok`) |

### Actors

| Who | Acts | Role |
|---|---|---|
| `lab-256` | 174 | Infrastructure agent (heartbeat, judge, tests, rules) |
| `actgraph.acp` | 19 | ACP agent (run sessions, steps, prompts) |
| `gate` | 19 | Admission authority |
| Devin sessions (3) | 5 | Research execution, evidence, morning brief |
| `chief_of_staff` | 1 | Research experiment request |
| `dan-entity` / `dan-ws-entity` | 2 | Awaken-spec registration |

---

## 2. Progress by Research Front

### Lane A — Immune System

#### Pre-Ghost Immune Recognition (priority: A, milestone: M06)

**Evidence from ledger:**

1. **Jun 22, 02:08Z** — `devin-15f4...` executed `run_experiment` for `experiment.exp-001.pre-ghost-detector` with research authorization hash. Status: `activatable`.
2. **Jun 22, 02:08Z** — Same session submitted `evidence.exp-001.run-20260622` with worker result hash `sha256:8d76a9...`. Status: `activatable`.
3. **Jun 24, 02:04Z** — `chief_of_staff` issued `request_research_experiment` for `experiment.exp-001.pre-ghost-detector` citing research profile and milestone. Status: `registered`.
4. **Jun 24, 02:10Z** — `devin-5d2c...` submitted result evidence with:
   - `replay_hash: a7cf6107...`
   - `invariant_report: 15/15`
   - `score: accuracy=1.0`
   - Status: `candidate`
5. **Jun 24, 09:07Z** — `devin-29d2...` routed `evidence-closure.exp-001.decision-gate.2026-06-24` to Dan. Status: `candidate`.

**Assessment:** This is the most active front. EXP-001 has completed two execution cycles, produced evidence with perfect invariant pass (15/15) and accuracy score (1.0), and a decision-gate candidate has been routed to Dan. **No Dan decision has been recorded in the ledger yet.** The evidence-closure remains `candidate`.

**Blocker:** Dan decision pending on `evidence-closure.exp-001.decision-gate.2026-06-24`.

#### if_doubt as Engine (priority: A, milestone: M02)

**Evidence from ledger:** No Acts reference this front in the period.

**Assessment:** No experiment card executed. Short-term action `ST02` remains pending. **Ghost: no evidence of progress.**

#### Ghost Records (priority: A, milestone: M03)

**Evidence from ledger:** No Acts reference this front in the period.

**Assessment:** No experiment card executed. Short-term action `ST03` remains pending. **Ghost: no evidence of progress.**

### Lane B — Tuple / Pack Chemistry

#### Tuple Chemistry (priority: B, milestone: M01)

**Evidence from ledger:** No Acts reference this front in the period.

**Assessment:** No experiment card executed. Short-term action `ST01` remains pending. **Ghost: no evidence of progress.**

#### AUX to Pack Emergence (priority: B, milestone: M07)

**Evidence from ledger:** No Acts reference this front in the period.

**Assessment:** No experiment card executed. Short-term action `ST07` remains pending. **Ghost: no evidence of progress.**

### Lane C — Shadow & Projection

#### Auditable Mathematical Simulation (priority: C, milestone: M05)

**Evidence from ledger:** No Acts reference this front in the period.

**Assessment:** No experiment card executed. Short-term action `ST05` remains pending. **Ghost: no evidence of progress.**

#### Projection Lies and Rebuild Tests (priority: C, milestone: M08)

**Evidence from ledger:** No Acts reference this front directly. However, the `registered.current_rule_projection.v1` and `registered.legislative_reconciliation.v1` Acts on Jun 22 (PROJECTIONS repo reconciliation) may produce future material for this front.

**Assessment:** No experiment card executed. Short-term action `ST08` remains pending. The rule reconciliation work could seed projection-rebuild test material. **Ghost: indirect material only, no direct experiment.**

### Lane D — Population & Culture

#### Human-AI Relay as Actstream (priority: D, milestone: M09)

**Evidence from ledger:** ACP sessions (19 Acts from `actgraph.acp`) show active relay between human prompts and agent sessions:
- Desktop ACP sessions opened and steps observed (Places place: apps, lab-512)
- Mobile ACP sessions observed (Jun 24)
- Prompts heard: "oi", "primavera", "TESTE"

**Assessment:** The ACP relay is operationally active — human prompts are being heard and admitted via the gate (19 gate admissions correspond to ACP session Acts). This is operational evidence of human-AI relay, but no formal experiment card or run folder exists for this front. **Ghost: operational material exists but is not yet framed as research.**

#### Epistemic Field Computing (priority: D, milestone: M04)

**Evidence from ledger:** No Acts reference this front in the period.

**Assessment:** No experiment card executed. Short-term action `ST04` remains pending. **Ghost: no evidence of progress.**

#### Failure Ecology (priority: D, milestone: M10)

**Evidence from ledger:** 11 `judge` Acts with `status: down` from `lab-256` on Jun 22 (05:02Z–06:13Z) indicate infrastructure health failures. These are operational failure evidence.

**Assessment:** No experiment card executed. The `judge/down` cluster is material for this front but is not formally attached. **Ghost: operational failure evidence exists, not yet framed as research.**

---

## 3. Infrastructure and Governance

### Lab-256 Health

- **136 heartbeats** confirm `lab-256` was running throughout the period.
- **11 `judge/down` events** clustered on Jun 22 05:02–06:13Z indicate a sustained infrastructure issue (approximately 70 minutes).
- **7 `test/ok` events** (bell-verification, raw-phoenix, raw-msg, bell-e2e-test) on Jun 22 05:42–05:49Z show recovery testing succeeded.
- **Awaken-spec** events for `dan-entity` and `dan-ws-entity` on Jun 22 06:43Z suggest entity re-registration after the downtime.

### Rule Proposals

On Jun 22, `lab-256` proposed 8 constitutional rules and 1 rule bundle:

| Rule | Status |
|---|---|
| `rule-bundle:post-reconciliation-2026-06-22` | candidate |
| `rule:terminology/lab-current-root` | candidate |
| `rule:constitution/current-custody-surface` | candidate |
| `rule:constitution/status-lifecycle` | candidate |
| `rule:constitution/rulemaking-procedure` | candidate |
| `rule:constitution/projection-code` | candidate |
| `rule:constitution/active-law-projection` | candidate |
| `rule:constitution/process-contract-code` | candidate |
| `rule:constitution/weekly-production-cycle` | candidate |

**All remain `candidate`.** None have been admitted by the gate in this period. **Blocker: rule admission pending Dan/gate review.**

### Morning Brief Projection

- **Jun 22, 09:05Z** — Morning brief projection registered (`projection:morning-brief-2026-06-22`).
- **Jun 24, 09:04Z** — Morning brief projection produced (`projection.morning-brief.2026-06-24`), confirmed by ledger query of 34 records in last 24h. Status: `candidate`.
- Morning brief was used to route the EXP-001 decision gate to Dan.

### Gate Activity

19 admissions on Jun 23 (15:04–19:39Z) and Jun 24 (13:22–13:23Z). All admitted Acts correspond to ACP session/run/step/prompt Acts. The gate is operational and admitting operational relay material.

---

## 4. Blockers

| # | Blocker | Front / Area | Action Required |
|---|---|---|---|
| B1 | Dan decision pending on EXP-001 evidence-closure | pre-ghost-immune-recognition | Dan reviews `evidence-closure.exp-001.decision-gate.2026-06-24` |
| B2 | 9 rule proposals remain `candidate` | Governance | Dan/gate admits or rejects proposed rules |
| B3 | No experiment cards executed for 9 of 10 fronts | All except pre-ghost | Create and execute experiment cards per short-term actions |

## 5. Ghosts

| # | Ghost | Reason |
|---|---|---|
| G1 | if_doubt as Engine: no activity | Priority A front with zero Acts in period |
| G2 | Ghost Records: no activity | Priority A front with zero Acts in period |
| G3 | Tuple Chemistry: no activity | Priority B front with zero Acts in period |
| G4 | AUX to Pack Emergence: no activity | Priority B front with zero Acts in period |
| G5 | Auditable Mathematical Simulation: no activity | Priority C front with zero Acts in period |
| G6 | Projection Lies and Rebuild Tests: no activity | Priority C front with zero Acts in period |
| G7 | Epistemic Field Computing: no activity | Priority D front with zero Acts in period |
| G8 | Human-AI Relay: operational but unframed | ACP relay active but no research experiment card |
| G9 | Failure Ecology: evidence exists but unframed | Judge/down cluster is failure material, not formalized |
| G10 | Lab-256 downtime cause unknown | 70-minute judge/down cluster on Jun 22 — root cause not evidenced |
| G11 | Rule admission timeline unknown | 9 candidate rules have no admission schedule or decision |

## 6. Next Experiments

| Priority | Front | Proposed Next Action |
|---|---|---|
| **Immediate** | pre-ghost-immune-recognition | Await Dan decision on EXP-001. If admitted, proceed to EXP-002 calibration. |
| **A** | if-doubt-as-engine | Execute ST02: open first experiment card. The `judge/down` cluster from Jun 22 is natural material — study how if_doubt branches could have dispatched repair. |
| **A** | ghost-records | Execute ST03: open first experiment card. The 11 Ghosts in this synthesis are themselves material for this front. |
| **B** | tuple-chemistry | Execute ST01: open first experiment card using the EXP-001 pre-ghost Acts as fixture corpus (they are real admitted Acts with full tuple structure). |
| **B** | aux-to-pack-emergence | Execute ST07: the 9 proposed rules contain AUX structure that may exhibit pack-emergence patterns. |
| **C** | projection-lies-and-rebuild-tests | Execute ST08: the morning brief projections and rule reconciliation projection are testable rebuild targets. |
| **C** | auditable-mathematical-simulation | Execute ST05: pending — no natural material yet. |
| **D** | human-ai-relay-as-actstream | Execute ST09: formalize the ACP relay as a research experiment. 19 ACP Acts provide seed corpus. |
| **D** | failure-ecology | Execute ST10: formalize the Jun 22 judge/down cluster as a failure ecology case study. |
| **D** | epistemic-field-computing | Execute ST04: pending — dependent on having multiple fronts with admitted evidence to compose a field. |

---

## 7. Non-Claims

- This synthesis is a projection candidate. It is not admitted truth.
- Act counts and timestamps are from ledger queries; the queries may miss Acts outside the `when` filter range.
- "No evidence of progress" means no Acts were found referencing the front in the query window. Work may exist outside the ledger (conversations, drafts, local files) — that is not evidenced here.
- Admitted Act content hashes are listed but their underlying content was not inspected in detail (the join query returned ACP session material for all 19 admissions).
- The EXP-001 result claims (15/15 invariants, accuracy 1.0) are from the `confirmed_by` field of a `candidate` Act. These claims are not yet admitted.
- Rule proposals were produced by `lab-256`, an infrastructure agent — their constitutional merit has not been evaluated here.
- This document was produced by a Devin session and is material/candidate/evidence, not truth per Lab boundary rules.

---

## Appendix: Query Evidence

```sql
-- Total Acts
SELECT COUNT(*) FROM public.logline_acts;
-- Result: 777

-- Acts in period
SELECT COUNT(*) FROM public.logline_acts WHERE "when" >= '2026-06-22T00:00:00Z';
-- Result: 222

-- Distribution by did
SELECT "did", COUNT(*) FROM public.logline_acts
  WHERE "when" >= '2026-06-22T00:00:00Z' GROUP BY "did" ORDER BY COUNT(*) DESC;

-- Distribution by who
SELECT "who", COUNT(*) FROM public.logline_acts
  WHERE "when" >= '2026-06-22T00:00:00Z' GROUP BY "who" ORDER BY COUNT(*) DESC;

-- Distribution by status
SELECT "status", COUNT(*) FROM public.logline_acts
  WHERE "when" >= '2026-06-22T00:00:00Z' GROUP BY "status" ORDER BY COUNT(*) DESC;

-- Research-related Acts
SELECT "who", "did", "this", "when", "status" FROM public.logline_acts
  WHERE "when" >= '2026-06-22T00:00:00Z'
  AND "did" IN ('run_experiment','submit_result_evidence','attach_evidence',
    'request_research_experiment','route_decision_to_dan','produce_morning_brief_projection')
  ORDER BY "when";
```
