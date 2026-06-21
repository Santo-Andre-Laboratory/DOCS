---
process_id: activate.worker_run.v1
title: Local Worker Run
status: active
kind: execution
version: v1
owner: Santo Andre Laboratory
process_class: content
wakes:
  - local_worker
requires_infra:
  - local_worker
composable: true
requires_target_hash: false
idempotency: required
evidence_required: true
---

# Local Worker Run

## Purpose

Runs a local Lab worker against an addressable object.

If complete, the Lab dispatches the worker. The worker must write a run folder and return a result candidate.

## Activation Rule

A record may run this process only when:

1. `AUX.process` equals `activate.worker_run.v1`.
2. All required slot rules pass.
3. All required AUX fields exist.
4. The local worker infrastructure is available and running.
5. The idempotency rule passes.

## Machine Contract

```yaml
process_class: content
composable: true
requires_target_hash: false

required_slots:
  who: authorized
  did:
    one_of:
      - request_worker_run
      - request_run
  this: addressable
  when:
    required_modes:
      - requested_at
  confirmed_by:
    one_of:
      - authorization
      - prior_record_eligibility
  if_ok:
    one_of:
      - submit_worker_result_candidate
      - attach_evidence_candidate
  if_doubt:
    one_of:
      - request_missing_fields
      - freeze
      - ask_human
  if_not:
    one_of:
      - cancel
      - create_failure_evidence
      - open_repair_task
  status:
    one_of:
      - registered
      - pending_completion
      - activatable

required_aux:
  - process
  - worker_id
  - input_ref
  - output_contract
  - evidence_expected
  - idempotency_key
  - budget
```

## Does Not

- Does not admit truth.
- Does not close the parent task.
- Does not publish to external systems by itself.
- Does not mutate evidence after creation.
- Does not run if the worker runtime is not started.
- Does not bypass the worker's own budget or safety limits.

## Completion Failure Response

If required fields are missing:

```json
{
  "registered": true,
  "processable": false,
  "requested_process": "activate.worker_run.v1",
  "missing_fields": [],
  "next_status": "pending_completion"
}
```

## Evidence Obligation

```yaml
evidence_required: true
evidence_must_include:
  - input_record_hash
  - process_id
  - started_at
  - completed_at
  - result_status
  - logs_or_trace
  - artifact_refs
```
