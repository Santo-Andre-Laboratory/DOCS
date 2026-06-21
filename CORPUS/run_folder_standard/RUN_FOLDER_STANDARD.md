# Run Folder Standard

A Run Folder is operational evidence. It is not the ledger.

```text
runs/YYYY-MM-DD/<program>/<task-id>/
  README.md
  experiment_card.act.json
  agent_assignment.act.json
  sandbox_provision.act.json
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

Names matter:

- `trace.logline.jsonl` is local trace, not ledger.
- `candidate_acts/` contains proposed semantic material, not admitted truth.
- Lab ledger contains admitted Acts only.
