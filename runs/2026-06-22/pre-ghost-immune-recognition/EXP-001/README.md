# EXP-001: Pre-Ghost Detector v0

## Question

Can weak Acts be detected before they become Ghost Records or false closures?

## Hypothesis

Pre-Ghost risk can be detected from: vague actor, vague verb, weak confirmation, empty if_doubt, status mismatch, missing evidence, and contradiction shadow.

## Method

Run deterministic simulation over fixture Acts and classify pre-ghost signals; compare against known expected signals.

## Evidence Plan

- `output/score.json` — precision, recall, F1
- `output/detection_results.json` — per-Act classification
- `output/invariant_report.json` — invariant check results
- `output/replay_hash.txt` — determinism proof
- `logs/run.log` — execution log
- `logs/test.log` — invariant test log

## Acceptance Criteria

- `replay_hash_matches`: true
- `invariants_passed`: true
- `score_minimum` (F1): 0.75

## Stop/Next Rule

- Stop if verifier fails twice
- Stop if critic finds high severity issue
- Repeat with calibrated thresholds if overflags
- Brief Dan if score >= threshold and objections are bounded
