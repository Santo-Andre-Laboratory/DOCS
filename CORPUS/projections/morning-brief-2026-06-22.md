# Morning Brief Projection — 2026-06-22 09:00 UTC

> **This is a projection, not truth.** Rebuildable from `public.logline_acts` in
> Supabase project `ipfbjwhnhgbxoynqmfxz`. If this diverges from the ledger,
> the ledger wins.

## Observation window

`2026-06-21 09:00 UTC` → `2026-06-22 09:00 UTC`

**349 total records** | 277 heartbeats | 26 judge-down | 46 substantive acts

---

## Movement

### 1. Engine awakening system validated

Between 11:48–12:17 on Jun 21, the Lab tested the membrane awakening pipeline
across multiple engine specs and box sizes:

- `selftest-256`: deterministic wake → `lab whoami` → closed (result: `lab-256`)
- `harmless-256`: deterministic wake → closed
- `harmless-8gb`: cross-box wake from 256 → closed (result: `lab-8gb`)
- `harmless-512`: cross-box wake from 256 → closed (result: `lab-512`)
- `evil-256`: wake attempted → **refused** (reason: `verb-not-allowed`)
- `inf-256`: wake attempted → **refused** (reason: `mode-out-of-scope`)

Evidence: 9 `awaken-spec` registrations, 5 `wake` sends, 6 `awakened` closures, 2 refusals. The permission boundary is working: forbidden verbs and out-of-scope modes are rejected.

### 2. Legislative reconciliation registered

At 08:23 on Jun 22, three acts registered from the reconciliation between
the current Lab zip and PROJECTIONS@b9b2648:

- `registered.legislative_reconciliation.v1` → status: `claimed`
  - Source: `Meu-Lab-clean.zip`; reports: `RULE_RECONCILIATION_REPORT.md`, `LAW_ANALYSIS_REPORT_RECONCILED.md`, `LEGISLATIVE_AUDIT_2026-06-22.md`
  - `non_authoritative_until_admitted: true`
- `registered.current_rule_projection.v1` → status: `claimed`
  - 5 Mongo projection collections registered; `mongo_is_projection_store: true`
- `proposed.rule_bundle.v1` → status: `candidate`
  - 8 candidate rules including terminology, constitution, status lifecycle, rulemaking procedure
  - `review_required: true`

### 3. Bell notification e2e tested

Between 05:42–08:30 on Jun 22, bell channels were validated:

- `bell-verification`, `raw-phoenix`, `raw-phoenix-2`, `raw-msg` series: all status `ok`
- `bell-e2e-test`: status `ok`
- `bell-test-ws` → awakened → closed (verb: `ws`)
- `bell-test-email` → awakened → closed (verb: `email`)

Both websocket and email bell channels are operational.

### 4. EXP-001 pre-ghost detector executed

At 02:10 on Jun 22, Devin session `devin-15f4a656a82b410fb148fac3a9792b15` registered:

- `run_experiment` for `experiment.exp-001.pre-ghost-detector` → status: `activatable`
- `submit_result_evidence` for `evidence.exp-001.run-20260622` → status: `activatable`

Method: deterministic simulation over 13 fixture Acts (5 healthy, 8 pre-ghost).
Both records await review/closure.

### 5. Dan entity specs registered

At 06:43–06:44 on Jun 22:

- `dan-entity` registered as person, path: `email`
- `dan-ws-entity` registered as person, path: `ws`

---

## Blockers

### Judge service persistently down

26 consecutive `judge → down` records from 17:45 Jun 21 through at least 06:13 Jun 22. The judge process on `lab-256` is not recovering on its own.

### L-29: LAB_256 privacy permissions missing

Notification sent at 02:26 Jun 22 to `dan@minilab.work`:
> "Remote access privacy permissions are missing on LAB_256. Open System Settings > Privacy & Security. Enable Accessibility, Input Monitoring, and Screen Recording."

This requires physical/remote action on the box.

---

## Ghosts (preserved doubts)

1. **Rule bundle not yet admitted.** 8 candidate rules from reconciliation are status `candidate` with `review_required: true`. No evidence they have been reviewed. `if_doubt: do_not_promote_without_rulemaking`.

2. **EXP-001 evidence not closed.** Both the experiment run and evidence submission are `activatable` — no closure, no verification, no critique registered yet.

3. **Inference mode scope undefined.** `inf-256` awaken was refused with `mode-out-of-scope`. No evidence that inference mode is planned or documented as a future capability.

---

## Cards (3)

### Card 1: Rule Bundle Awaiting Rulemaking Review

| Field | Value |
|---|---|
| hash | `09e081208833e6b5cc1c63c730fcc5f7951684db46fccfee4af2751e215c013e` |
| status | `candidate` |
| decision | Admit via rulemaking procedure, defer, or reject |
| risk | Lab has no declared active law until this is resolved |

**Route to Dan.**

### Card 2: EXP-001 Evidence Awaiting Closure

| Field | Value |
|---|---|
| experiment hash | run: see ledger `run_experiment` at 02:10 |
| evidence hash | see ledger `submit_result_evidence` at 02:10 |
| status | `activatable` |
| decision | Review results, close run, or request missing artifacts |

**Route to Dan.**

### Card 3: Judge Down + L-29 Box Permissions

| Field | Value |
|---|---|
| judge records | 26 consecutive `down` since 17:45 Jun 21 |
| L-29 notification | sent 02:26 Jun 22 |
| decision | Fix LAB_256 permissions; investigate judge service |

**Route to Dan.**

---

## Summary counts

| Category | Count |
|---|---|
| Total records (24h) | 349 |
| Heartbeats | 277 |
| Judge-down | 26 |
| Awaken-spec registrations | 9 |
| Successful awakenings (closed) | 6 |
| Refused awakenings | 2 |
| Tests passed | 8 |
| Legislative/rule acts | 3 |
| Experiment acts | 2 |
| Entity registrations | 2 |
| Notifications | 1 |
| Schedule/route acts | 3 |

---

## Provenance

- **Source**: `public.logline_acts` (Supabase `ipfbjwhnhgbxoynqmfxz`)
- **Query**: `WHERE inserted_at >= now() - interval '24 hours'`
- **Produced by**: Devin session `devin-c89dfae7a4254ec899205591f9f56046`
- **Playbook**: Lab Morning Brief
- **Timestamp**: 2026-06-22T09:00:00Z
- **This document is a projection.** Not authority. Not truth.
