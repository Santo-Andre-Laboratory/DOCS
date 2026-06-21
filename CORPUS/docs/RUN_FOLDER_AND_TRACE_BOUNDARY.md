Status: audited-addendum
Scope: Santo André Laboratory research method package v2
Owner: Dan / Santo André Laboratory
Last reviewed: 2026-06-14
Source of truth: material source, not semantic authority; admission requires LogLine Act/Gate


# Run Folder and Trace Boundary

## Rule

A Run Folder is operational evidence. It is not the ledger.

Standard layout:

```text
runs/YYYY-MM-DD/<program>/<task-id>/
  README.md
  experiment_card.act.yaml
  agent_assignment.act.yaml
  sandbox_provision.act.yaml
  input/
    fixture_acts.json
    source_refs.json
  output/
    score.json
    invariant_report.json
    replay_hash.txt
    final_state.json
  logs/
    run.log
    test.log
    terminal.json
  trace/
    trace.logline.jsonl
  candidate_acts/
  artifacts/
  report.md
  charts/
  tables/
  notebooks/
  admission/
    admitted_refs.json
    rejected_refs.json
    pending_refs.json
```

## Verifier questions

A run folder should let the Verifier answer:

```text
Can this be replayed?
Were the required outputs produced?
Do the hashes match?
Did the invariants pass?
Is the claim supported?
```

## Candidate trace vs ledger

```text
candidate_acts      = proposed semantic Acts
trace.logline.jsonl = local run trace
Lab                 = admission substrate
ledger              = admitted Acts only
```

Never call a run trace the ledger.

## Preservation from PDF

This doc restores PDF sections 17-18 into first-class package material.
