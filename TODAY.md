# TODAY.md -- War Room Projection -- 2026-06-22 12:00 UTC

> **This is a projection, not truth.** Rebuildable from `public.logline_acts` in
> Supabase project `ipfbjwhnhgbxoynqmfxz`. If this diverges from the ledger,
> the ledger wins.

## Ledger snapshot

| Metric | Value |
|---|---|
| Total acts | 735 |
| Oldest | 2026-06-10 19:14 UTC |
| Newest | 2026-06-22 10:21 UTC |
| Today (Jun 22) | 179 acts |
| Receipt version | `logline.receipt.v0` (100%) |
| Duplicate content_hashes | 0 |
| Missing core slots | 0 |

## Canon validation

All 735 acts pass structural conformance against `logline.receipt.v0.schema.json`:

- 9 flat string slots present on every row: `who`, `did`, `this`, `when`, `confirmed_by`, `if_ok`, `if_doubt`, `if_not`, `status`
- `content_hash` and `tuple_hash` present and non-empty on every row
- `receipt_version = logline.receipt.v0` on every row
- 0 duplicate `content_hash` values (append-only integrity holds)
- `aux` column is JSONB (free-form AUX per schema)
- Envelope transport fields (`sent_by`, `sent_to`, `sent_at`, `channel`, `envelope_hash`) present as flattened columns

**Schema observation**: The DB stores `envelope_hash` as a column on `logline_acts`. Per canonical schema, `envelope_hash` belongs only on the Envelope wrapper, not the resting receipt. This is a known flattening for query convenience; not a conformance violation if the column is nullable and not included in `content_hash` computation.

## Fleet status

### LAB-256 (workstation / cockpit)

| Signal | Evidence |
|---|---|
| Last heartbeat | 2026-06-22 **06:17 UTC** (~5h43m stale) |
| Heartbeat cadence | ~5 min intervals (manhattan-daemon + manhattan-agent) |
| Last substantive act | 2026-06-22 **10:21 UTC** (8 rule proposals) |
| Judge service | **DOWN** -- 26 consecutive `judge -> down` since 2026-06-21 17:45 UTC |
| Bell channels | ws: OK, email: OK (tested 08:28-08:30 UTC) |
| L-29 privacy perms | **MISSING** -- notification sent to dan@minilab.work at 02:26 UTC |

**Assessment**: Box is partially alive (rule proposals at 10:21), but Manhattan heartbeat loops stopped at 06:17. Judge service is not self-recovering. Two separate issues: (1) Manhattan loop crash, (2) judge process down.

### LAB-8GB (orchestration / control plane)

| Signal | Evidence |
|---|---|
| Total acts ever | **1** (cross-box awaken test `harmless-8gb`, 2026-06-21) |
| Heartbeats | **0** |
| Status | **DARK** -- not operational |

### LAB-512 (inference / model serving)

| Signal | Evidence |
|---|---|
| Total acts ever | **1** (cross-box awaken test `harmless-512`, 2026-06-21) |
| Heartbeats | **0** |
| Status | **DARK** -- not operational |

## Status distribution (all 735 acts)

| Status | Count | % |
|---|---|---|
| claimed | 420 | 57.1 |
| closed | 204 | 27.8 |
| down | 26 | 3.5 |
| candidate | 24 | 3.3 |
| confirmed | 18 | 2.4 |
| sent | 12 | 1.6 |
| registered | 11 | 1.5 |
| ok | 8 | 1.1 |
| other (activatable, open, queued, refused, scheduled, cancelled, retired) | 12 | 1.6 |

## Today's activity (179 acts since 00:00 UTC)

| Action (`did`) | Count |
|---|---|
| heartbeat | 136 |
| judge (down) | 11 |
| proposed.rule.v1 | 8 |
| test | 7 |
| bell-test-ws | 2 |
| awakened | 2 |
| awaken-spec | 2 |
| Other (notify, experiment, evidence, morning brief, reconciliation, etc.) | 11 |

## Movement since last brief (09:00 UTC)

### 8 constitution rules proposed (10:21 UTC)

LAB-256 submitted 8 `proposed.rule.v1` candidates:

1. `rule:terminology/lab-current-root`
2. `rule:constitution/current-custody-surface`
3. `rule:constitution/status-lifecycle`
4. `rule:constitution/rulemaking-procedure`
5. `rule:constitution/active-law-projection`
6. `rule:constitution/projection-code`
7. `rule:constitution/process-contract-code`
8. `rule:constitution/weekly-production-cycle`

All status: `candidate`. All require rulemaking review (`if_doubt: candidate requires status/rulemaking review`).

### Morning brief registered (09:08 UTC)

Previous Devin session (`devin-c89dfae7a4254ec899205591f9f56046`) produced:
- `registered.morning_brief_projection.v1` -- projection of 24h window
- `attach_evidence` -- evidence:morning-brief-query-2026-06-22

## Blockers

### CRITICAL: Manhattan heartbeat gap on LAB-256

Heartbeats stopped at 06:17 UTC. Box continued producing acts until 10:21 UTC. This means Manhattan's launchd loops (`com.project-manhattan.daemon` and `com.project-manhattan.agent`) crashed or were killed, but the `lab` CLI itself still works when invoked manually. The daily 06:00-07:00 rejuvenation window (per `07_MANHATTAN_FLEET_CANON.md`) may have killed the loops without successful restart.

**Evidence**: Last heartbeat pair at 06:16-06:17. No heartbeat since. Rule proposals at 10:21 prove the box is alive.

### CRITICAL: Judge service persistently down

26 consecutive `judge -> lab-256 -> down` records spanning 2026-06-21 17:45 through 2026-06-22 06:13. No recovery observed. The judge process is either misconfigured or missing a dependency.

### CRITICAL: LAB-8GB and LAB-512 are dark

Per `07_MANHATTAN_FLEET_CANON.md`, LAB-8GB is priority 1 (orchestration, auth, control) and LAB-512 is priority 2 (inference). Neither has ever produced a heartbeat. Cross-box awaken tests proved they can receive and close acts, but no Manhattan loops are installed or running.

### L-29: Privacy permissions missing on LAB-256

Notification sent. Requires human action on the physical box.

## Ghosts (preserved doubts)

1. **Rule bundle not admitted.** 8+1 candidate rules pending rulemaking review. Lab has no declared active law until resolved.
2. **EXP-001 evidence not closed.** `run_experiment` and `submit_result_evidence` both `activatable` since 02:10 UTC. No closure or critique registered.
3. **Inference mode undefined.** `inf-256` awaken refused (`mode-out-of-scope`). No evidence that inference mode is planned.
4. **Heartbeat gap cause unknown.** Rejuvenation window or launchd failure? No evidence either way.

## Decisions for Dan (human-only)

### Decision 1: Admit or defer rule bundle

| | |
|---|---|
| Hash | `09e081208833e6b5cc1c63c730fcc5f7951684db46fccfee4af2751e215c013e` (bundle) |
| Content | 8 constitution rules + 1 terminology rule |
| Status | `candidate` |
| Risk | Lab operates without declared active law until admitted |
| Options | (a) Review and admit via rulemaking, (b) Defer with documented reason, (c) Reject |

### Decision 2: Close EXP-001 evidence

| | |
|---|---|
| Experiment | `experiment.exp-001.pre-ghost-detector` |
| Status | `activatable` (run + evidence both pending) |
| Risk | Experiment results decay without closure |
| Options | (a) Review results and close, (b) Request additional artifacts, (c) Mark as Ghost |

### Decision 3: Restore Manhattan loops on LAB-256

| | |
|---|---|
| Evidence | Heartbeats stopped at 06:17, judge down since 17:45 Jun 21 |
| Risk | No autonomous monitoring, no rejuvenation, no heartbeat proof-of-life |
| Options | (a) SSH into LAB-256 and restart launchd services, (b) Route repair to next Manhattan pass |

### Decision 4: Bring LAB-8GB and LAB-512 online

| | |
|---|---|
| Evidence | 1 act each (cross-box test only). 0 heartbeats. |
| Priority | LAB-8GB is P1 (control plane), LAB-512 is P2 (inference) |
| Options | (a) Install Manhattan + lab CLI per `07_MANHATTAN_FLEET_CANON.md`, (b) Defer to next production cycle |

### Decision 5: Fix L-29 privacy permissions

| | |
|---|---|
| Evidence | Notification sent 02:26 UTC |
| Risk | Remote access surfaces (TeamViewer, etc.) may fail without TCC grants |
| Options | (a) Physical access to box, (b) MDM profile push |

---

## Provenance

- **Source**: `public.logline_acts` (Supabase `ipfbjwhnhgbxoynqmfxz`)
- **Queries**: direct SQL against all 735 rows
- **Produced by**: Devin session `devin-9a7d522fdc934325b21489976751fddd`
- **Playbook**: Lab Morning War Room
- **Timestamp**: 2026-06-22T12:00:00Z
- **This document is a projection.** Not authority. Not truth.
