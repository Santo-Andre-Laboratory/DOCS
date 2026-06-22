# EXP-001: Pre-Ghost Detector v0 — Run Report

**Date**: 2026-06-22
**Session**: devin-15f4a656a82b410fb148fac3a9792b15
**Front**: pre-ghost-immune-recognition
**Status**: completed — all acceptance criteria met

## Question

Can weak Acts be detected before they become Ghost Records or false closures?

## Hypothesis

Pre-Ghost risk can be detected from 7 signals: vague actor, vague verb, weak confirmation, empty if_doubt, status mismatch, missing evidence, and contradiction shadow.

## Method

Deterministic simulation over 13 fixture Acts (5 healthy, 8 with known pre-ghost signals). The detector classifies each Act and compares against expected labels.

## Results

| Metric | Value |
|--------|-------|
| Total Acts | 13 |
| True Positives | 8 |
| True Negatives | 5 |
| False Positives | 0 |
| False Negatives | 0 |
| Accuracy | 1.0 |
| Precision | 1.0 |
| Recall | 1.0 |
| **F1 Score** | **1.0** |
| Signal-level Precision | 1.0 |
| Signal-level Recall | 1.0 |
| Determinism | PASS |
| Invariants | PASS (0 violations) |

## Acceptance Criteria

- [x] `replay_hash_matches`: true — `8d76a93f7073fa2734a8daec4031adc95e2cdf3973b9132b81693511b08aab79`
- [x] `invariants_passed`: true — 0 violations across 5 invariant checks
- [x] `score_minimum` (F1 >= 0.75): true — F1 = 1.0

## Signals Tested

| Signal | Fixtures | Detected | Status |
|--------|----------|----------|--------|
| vague_actor | PREGHOST-001, 006 | Yes | PASS |
| vague_verb | PREGHOST-002, 006 | Yes | PASS |
| weak_confirmation | PREGHOST-003 | Yes | PASS |
| empty_if_doubt | PREGHOST-004, 006 | Yes | PASS |
| status_mismatch | PREGHOST-005 | Yes | PASS |
| missing_evidence | PREGHOST-008 | Yes | PASS |
| contradiction_shadow | PREGHOST-007 | Yes | PASS |

## Design Note: weak_confirmation Scoping

The `weak_confirmation` signal only fires when `confirmed_by` is empty AND `status` implies confirmation authority (admitted, verified, activated, closed, completed). A `claimed` status does not require confirmation — this is by design per LogLine semantics where "claimed" is a self-assertion.

## Unknowns

1. **Fixture coverage is narrow** — 13 synthetic Acts. Real-world ledger data may contain edge cases not captured.
2. **Perfect F1 on synthetic data may indicate overfitting to fixture design** — needs validation against real ledger Acts.
3. **Threshold calibration** — the detector uses hard-coded sets of verbs/statuses. Real-world usage may require fuzzy matching or learned thresholds.
4. **contradiction_shadow is coarse** — only checks `did` vs `if_ok` keyword sets. Semantic contradictions within free-text fields are not detected.

## Evidence Bundle

| Artifact | SHA-256 |
|----------|---------|
| score.json | `02216d7b5f0f60aeebd934a1d90315dfb18b640d0a1626fccb54e56fcbcccd63` |
| detection_results.json | `8d76a93f7073fa2734a8daec4031adc95e2cdf3973b9132b81693511b08aab79` |
| invariant_report.json | `6dc1a76376fbf111321402bce7e9e35b9bec002429b4e94e9d9a6bdb16ef60b6` |
| replay_hash.txt | `1ae7156c294a3e0a06d2f1933ff92c3991641f63cf6511efe3f26d21bd6d7c90` |

## Ledger Records

| Record | content_hash |
|--------|-------------|
| research-experiment | `0d1e9f49ac27537d8a01fdb35d4d5c0023329fe0d4e2d3ea4029ffc45c1737f5` |
| evidence-closure | `4ef75042a4c2c695adf405facad3e3dfdae07760db56d5d7317da439ca7dcbae` |

## Next Actions

1. Run the detector against real ledger Acts (not just synthetic fixtures).
2. Calibrate thresholds if false positives emerge on real data.
3. Integrate as a verifier step in the Lab's process pipeline.
4. Brief Dan on findings for decision.
