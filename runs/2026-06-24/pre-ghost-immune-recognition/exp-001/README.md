# EXP-001 Pre-Ghost Detector

**Front**: pre-ghost-immune-recognition
**Status**: completed (candidate — pending Gate admission)
**Date**: 2026-06-24

## Question

Can weak Acts be detected before they become Ghost Records or false closures?

## Hypothesis

Pre-Ghost risk can be detected from vague actor, vague verb, weak confirmation, empty if_doubt, status mismatch, missing evidence, and contradiction shadow.

## Method

Deterministic simulation over fixture Acts with weighted signal detection and threshold classification.

## Results

| Metric | Value |
|---|---|
| Accuracy | 1.0 |
| Precision | 1.0 |
| Recall | 1.0 |
| F1 | 1.0 |
| Invariants | 15/15 |
| Replay deterministic | Yes |

## Run Folder Contents

```
exp-001/
  README.md                          # this file
  experiment_card.act.json           # experiment card (content record)
  pre_ghost_detector.py              # detector source
  input/
    fixture_acts.json                # 16 fixture Acts
  output/
    score.json                       # per-fixture predictions + metrics
    invariant_report.json            # 15 structural invariant checks
    replay_hash.txt                  # deterministic replay hash
    final_state.json                 # experiment completion state
  logs/
    run.log                          # execution trace
    test.log                         # 10 unit tests
  trace/
    trace.logline.jsonl              # local execution trace
  candidate_acts/
    evidence-closure.candidate.act.json  # evidence-closure candidate
  artifacts/
    report.md                        # full experiment report
  admission/                         # empty — Gate decides
```

## Evidence Hashes

- Replay hash: `a7cf6107dd45ecc9b937bf7880868dc1c0495408bdd0b7b37b933f1b56462559`
- Content hash (experiment): `7db40cd6532b1ae73b79a48b8f721a99f564e66165e9506ae787fa76e7fcbf25`
- Evidence-closure content hash: `9f6600659fc147dd4d3014395a30ba5b7203f393fa481e1bab545ce66b0ab020`

## Session

https://app.devin.ai/sessions/5d2cd9f023214af7aadf64e0c9ea1d2c
