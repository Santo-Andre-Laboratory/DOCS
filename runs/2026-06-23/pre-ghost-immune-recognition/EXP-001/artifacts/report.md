# EXP-001 Pre-Ghost Detector — Run Report

## Run metadata

| Field | Value |
|---|---|
| Experiment | EXP-001 Pre-Ghost Detector |
| Run date | 2026-06-23 |
| Session | devin-2f0cd1ffa1f4418097d7a8db50504e55 |
| Source record | `0d1e9f49ac27537d8a01fdb35d4d5c0023329fe0d4e2d3ea4029ffc45c1737f5` |
| Process | `activate.research_experiment.v1` |

## Question

Can weak Acts be detected before they become Ghost Records or false closures?

## Hypothesis

Pre-Ghost risk can be detected from vague actor, vague verb, weak confirmation, empty if_doubt, status mismatch, missing evidence, and contradiction shadow.

## Method

Run deterministic simulation over fixture Acts and classify pre-ghost signals; compare against verifier and critic findings.

## Fixtures

13 Acts: 5 healthy, 8 pre-ghost. Each pre-ghost fixture has known expected signals.

## Results

| Metric | Value |
|---|---|
| Accuracy | 1.0 |
| Precision | 1.0 |
| Recall | 1.0 |
| F1 | 1.0 |
| Passes threshold (>=0.75) | Yes |
| Invariants passed | 15/15 |
| Replay deterministic | Yes |
| Replay hash | `73fbd575ae6dad437a275cbd611991cd616632712c3c74342b7d826ecda4a216` |

## Signal coverage

All 7 signal types exercised:

1. `vague_actor` — generic identity (PG-001)
2. `vague_verb` — meaningless verb (PG-002)
3. `weak_confirmation` — trivial authority (PG-003)
4. `empty_if_doubt` — no doubt path on closed act (PG-004)
5. `status_mismatch` — request verb + confirmed status (PG-005)
6. `missing_evidence` — truncated hash in evidence act (PG-006)
7. `contradiction_shadow` — later act contradicts prior on same target (PG-007)

Multi-signal: PG-008 correctly detected 3 simultaneous signals.

## Acceptance criteria

| Criterion | Required | Actual | Met |
|---|---|---|---|
| `replay_hash_matches` | true | true | Yes |
| `invariants_passed` | true | true | Yes |
| `score_minimum` | 0.75 | 1.0 | Yes |

## Verifier output

- Replay hash recomputed independently: matches stored hash.
- All 6 artifact hashes verified against stored `artifact_hashes.json`.
- 15/15 invariants passed.
- Fixture count invariant: 5 healthy + 8 pre-ghost = 13. Passed.
- All signal type coverage invariant: all 7 types detected. Passed.

## Critic output

### Unsupported claims — none found

All claims are backed by output artifacts with verified hashes.

### Overfitting risk — NOTED

F1 = 1.0 on a 13-fixture dataset is a perfect score. This is expected for a deterministic rule-based detector with hand-crafted fixtures, but does not demonstrate generalization to real-world Acts. The detector has not been tested against the live ledger. This is a known limitation, not a claim of generality.

### Projection lies — none found

No projection store is used. All outputs are file-based and hash-verified.

### Scope drift — none found

The experiment stays within the declared method and acceptance criteria.

### Ghost candidates

No Ghost candidates produced. The experiment result is clean within its scope.

## Unknowns

1. Performance on real ledger Acts (735 records) is untested.
2. Threshold calibration for real-world precision/recall tradeoffs is future work.
3. Contradiction shadow detection requires temporal ordering; Acts without `when` fields would be missed.
4. The detector is rule-based; no learning or adaptation is involved.

## Decision path

- Result: all acceptance criteria passed.
- Recommendation: brief Dan, submit as result candidate.
- Next: test against live ledger sample (EXP-001b) if Dan approves.
