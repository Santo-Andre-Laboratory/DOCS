---
process_id: activate.evidence_closure.v1
title: Evidence Closure
status: active
kind: evidence
version: v1
owner: Santo Andre Laboratory
process_class: evidence
wakes:
  - evidence_store
requires_infra:
  - evidence_store
composable: true
requires_target_hash: false
idempotency: required
evidence_required: true
---

# Evidence Closure

## Purpose

Attaches, verifies, or closes evidence for a run, result, experiment, or external effect.

If complete, evidence is attached or closed. The closure itself is registered as a Lab record.

## Activation Rule

A record may run this process only when:

1. `AUX.process` equals `activate.evidence_closure.v1`.
2. All required slot rules pass.
3. All required AUX fields exist.
4. The evidence store infrastructure is available.
5. The idempotency rule passes.

## Machine Contract

```yaml
process_class: evidence
composable: true
requires_target_hash: false

required_slots:
  who: authenticated
  did:
    one_of:
      - attach_evidence
      - close_evidence
      - verify_evidence
      - submit_result_evidence
  this: addressable
  when:
    required_modes:
      - completed_at
      - observed_at
  confirmed_by:
    one_of:
      - hashes
      - witness
      - worker_result
      - test_result
      - human_confirmation
  if_ok:
    one_of:
      - mark_evidence_attached
      - submit_result_candidate
      - close_run
  if_doubt:
    one_of:
      - request_missing_artifacts
      - freeze
      - create_ghost_record
  if_not:
    one_of:
      - create_failure_evidence
      - mark_evidence_incomplete
      - open_repair_task
  status:
    one_of:
      - registered
      - pending_completion
      - activatable

required_aux:
  - process
  - evidence_refs
  - artifact_hashes
  - subject_ref
  - idempotency_key
```

## Does Not

- Does not admit truth.
- Does not close the subject unless evidence requirements are satisfied.
- Does not mutate the subject being evidenced.
- Does not bypass hash verification when hashes are provided.
- Does not run if the evidence store is unavailable.
- Does not fabricate missing artifacts.

## Completion Failure Response

If required fields are missing:

```json
{
  "registered": true,
  "processable": false,
  "requested_process": "activate.evidence_closure.v1",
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
