# Observability and Telemetry

Status: operational observability standard.

## Purpose

Ensure AI/code lab work can be debugged without relying on memory.

## Signals

The Lab should collect three operational signals for code/agent runs:

- traces: what path the run took;
- metrics: counts, latency, cost, score, pass/fail;
- logs: human-readable event details.

## Correlation identifiers

Every run-related artifact should include:

```text
experiment_id
run_id
agent_id
session_id
commit_sha
prompt_hash
corpus_hash
scorecard_hash
started_at
closed_at
```

## Minimum run telemetry

- command invoked;
- working directory;
- environment profile;
- inputs and digests;
- outputs and digests;
- status;
- error class;
- scorecard result;
- verifier result;
- critic result.

## Boundary

Telemetry is operational material. It supports debugging and evidence. It is not semantic truth unless registered/admitted by Act.

## Recommended external alignment

- OpenTelemetry naming for traces/metrics/logs where feasible;
- OpenLineage-style job/run/dataset events where data flow matters;
- MLflow/W&B style experiment/run records for model and agent evaluation.
