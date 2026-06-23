# EXP-001 Pre-Ghost Detector — Run 2026-06-23

Run folder for experiment EXP-001: Pre-Ghost Detector.

## Source

- Ledger record: `0d1e9f49ac27537d8a01fdb35d4d5c0023329fe0d4e2d3ea4029ffc45c1737f5`
- Process: `activate.research_experiment.v1`
- Session: `devin-2f0cd1ffa1f4418097d7a8db50504e55`

## Question

Can weak Acts be detected before they become Ghost Records or false closures?

## Result summary

- F1: 1.0 (threshold: 0.75)
- Accuracy: 1.0
- Invariants: 15/15 passed
- Replay: deterministic, hash verified
- All acceptance criteria met

## Files

```
input/fixture_acts.json     — 13 fixture Acts (5 healthy, 8 pre-ghost)
input/source_refs.json      — source references
output/score.json           — scoring results
output/detection_results.json — per-fixture detection results
output/invariant_report.json  — invariant check results
output/replay_hash.txt      — replay hash for determinism verification
output/artifact_hashes.json — SHA-256 hashes of all output files
logs/run.log                — execution log
logs/test.log               — test summary
trace/trace.logline.jsonl   — local trace (not ledger)
artifacts/report.md         — full report with verifier and critic output
candidate_acts/             — candidate Acts for ledger registration
pre_ghost_detector.py       — detector implementation
experiment_card.act.json    — experiment card
```

## Status

This run folder is operational evidence. It is not the ledger.
Candidate Acts in `candidate_acts/` are proposals, not admitted truth.
