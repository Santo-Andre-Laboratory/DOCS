# TODAY — 2026-06-24 12:00 UTC

> Projection built by Devin session `devin-697b165e4f1b4adfbc2d90b75a148f04`.
> This is a **projection**, not authority. Rebuild from `public.logline_acts` if in doubt.

---

## Ledger Summary

| Metric | Value |
|--------|-------|
| Total Acts | 771 |
| Receipt version | `logline.receipt.v0` (769), non-standard (2) |
| Last activity | 2026-06-24 09:07:59 UTC |
| Content hash integrity | 0 missing, 0 duplicates |
| Tuple hash integrity | 0 missing |
| Slot completeness (who/did/status) | 100% |

### Status Distribution

| Status | Count |
|--------|-------|
| claimed | 436 |
| closed | 220 |
| candidate | 27 |
| down | 26 |
| confirmed | 18 |
| registered | 12 |
| sent | 12 |
| ok | 8 |
| activatable | 2 |
| other (open, queued, refused, scheduled, retired, cancelled) | 10 |

---

## Fleet Status — `lab ping`

| Node | Last Heartbeat | Status | Silent Since |
|------|---------------|--------|--------------|
| LAB-256 | 2026-06-22 06:17:05 UTC | DOWN (self-judged) | ~48h silent |
| LAB-8GB | no evidence | GHOST | no heartbeat in ledger |
| LAB-512 | no evidence | GHOST | no heartbeat in ledger |

**Critical:** All fleet nodes are silent. LAB-256 last heartbeat was 2026-06-22 06:17 UTC (over 48 hours ago). LAB-8GB and LAB-512 have never registered a heartbeat in the current ledger. The fleet is effectively offline.

---

## Canon Validation

### Conformance

- **769/771** acts conform to `logline.receipt.v0`.
- **2 acts** use non-standard versions:
  - `v1` — `chief_of_staff` / `request_research_experiment` / `experiment.exp-001.pre-ghost-detector` (registered 2026-06-24 02:06)
  - `logline.receipt.v1` — `devin-5d2cd9f023214af7aadf64e0c9ea1d2c` / `submit_result_evidence` / `experiment.exp-001.pre-ghost-detector.result` (candidate 2026-06-24 02:15)

### Integrity

- All content hashes present and unique.
- All tuple hashes present.
- No null `who`, `did`, or `status` slots.
- No mutations detected (append-only confirmed by absence of duplicates).

### Ghost: receipt_version drift

Two recent exp-001 records use `v1` / `logline.receipt.v1` instead of `logline.receipt.v0`. This may indicate a version transition in progress or a CLI serialization inconsistency. Flagged as Ghost — not blocking, but requires decision.

---

## Active Work Items

### Experiment EXP-001: Pre-Ghost Detector

| Record | Status | Inserted |
|--------|--------|----------|
| `chief_of_staff` issued experiment | candidate | 2026-06-14 |
| `chief_of_staff` request_research_experiment | registered | 2026-06-24 02:06 |
| Devin ran experiment | activatable | 2026-06-22 02:10 |
| Devin submitted evidence (run-20260622) | activatable | 2026-06-22 02:10 |
| Devin submitted result evidence | candidate | 2026-06-24 02:15 |
| Devin routed decision to Dan | candidate | 2026-06-24 09:07 |

**Decision required by Dan:** The exp-001 result evidence is ready. A decision-gate record has been routed to Dan for review.

### Constitution Rules (candidate)

7 proposed constitutional rules from `lab-256` await review (2026-06-22):
- `rule:constitution/weekly-production-cycle`
- `rule:constitution/process-contract-code`
- `rule:constitution/projection-code`
- `rule:constitution/active-law-projection`
- `rule:constitution/rulemaking-procedure`
- `rule:constitution/status-lifecycle`
- `rule:constitution/current-custody-surface`
- `rule:terminology/lab-current-root`
- `rule-bundle:post-reconciliation-2026-06-22`

---

## Decisions for Dan

### DECISION-1: Fleet Recovery

The entire physical fleet is silent (>48h). No heartbeats from any node since 2026-06-22.

**Options:**
- A) Physical check on LAB-256, LAB-8GB, LAB-512 (power, network, SSH)
- B) Accept fleet-offline state and operate Devin-only until physical access

### DECISION-2: EXP-001 Evidence Closure

Experiment result evidence (`experiment.exp-001.pre-ghost-detector.result`) is in `candidate` status. A decision-gate record has been routed.

**Options:**
- A) Review and admit evidence → close experiment
- B) Request re-run with additional criteria
- C) Mark as Ghost (insufficient evidence)

### DECISION-3: Constitution Rules Batch

9 candidate constitutional rules from 2026-06-22 await admission.

**Options:**
- A) Review and admit batch
- B) Review individually
- C) Defer to next cycle

### DECISION-4: Receipt Version Drift

2 acts use non-standard `receipt_version`. Is the Lab transitioning to `logline.receipt.v1`?

**Options:**
- A) Normalize to `logline.receipt.v0` (re-register with correct version)
- B) Formally adopt `logline.receipt.v1` and update canon
- C) Accept as Ghost — no action now

---

## Blockers

1. **Fleet offline** — no physical node has reported in 48+ hours. Devin sessions continue operating but fleet convergence is impossible.
2. **No activated acts** — 0 records in `activated` status. The activation pathway has never fired in the current ledger.
3. **2 activatable records pending** — exp-001 evidence and experiment run are ready but not activated.

---

*This projection was built at 2026-06-24 12:00 UTC. It is a rebuildable function of `public.logline_acts` and has no authority of its own.*
