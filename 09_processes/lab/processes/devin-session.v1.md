---
process_id: activate.devin_session.v1
title: Start Devin Session
status: active
kind: external_execution
version: v1
owner: Santo Andre Laboratory
process_class: content
wakes:
  - devin_mcp
requires_infra:
  - devin_mcp
composable: true
requires_target_hash: false
idempotency: required
evidence_required: true
---

# Start Devin Session (Deprecated)

> **Deprecated.** This process is superseded by [`activate.route_to_devin.v1`](./route-to-devin.v1.md).
>
> `devin_session.v1` incorrectly treated Devin as the content. Devin is a route/backend, not the substantive content. The content is the experiment, run, doc audit, or task. Devin is the execution surface.
>
> Do not activate new records against `activate.devin_session.v1`. Use `activate.route_to_devin.v1` instead.

## Purpose (historical)

Starts a Devin session for a complete Lab work request.

If complete, the Lab requests a Devin session through Devin MCP. The Devin session ID is recorded. The result must return as evidence or worker-result candidate.

## Activation Rule

A record may run this process only when:

1. `AUX.process` equals `activate.devin_session.v1`.
2. All required slot rules pass.
3. All required AUX fields exist.
4. The Devin MCP infrastructure is available.
5. The idempotency rule passes.

## Machine Contract

```yaml
process_class: content
composable: true
requires_target_hash: false

required_slots:
  who: authenticated
  did:
    one_of:
      - request_devin_session
      - request_external_execution
  this: addressable
  when:
    required_modes:
      - requested_at
  confirmed_by:
    one_of:
      - human_confirmation
      - authenticated_session
      - github_webhook_signature
  if_ok:
    one_of:
      - submit_worker_result_candidate
      - attach_evidence_candidate
  if_doubt:
    one_of:
      - request_missing_fields
      - ask_human
      - freeze
  if_not:
    one_of:
      - cancel
      - mark_invalid_for_activation
      - notify_operator
  status:
    one_of:
      - registered
      - pending_completion
      - activatable

required_aux:
  - process
  - target_repo
  - task_summary
  - acceptance_criteria
  - evidence_expected
  - idempotency_key
  - blast_radius
```

## Does Not

- Does not admit truth.
- Does not close the task.
- Does not publish to GitHub by itself.
- Does not mutate evidence.
- Does not run if target repo is missing.
- Does not bypass the idempotency check.
- Does not schedule future work (see `schedule-target.v1.md`).

## Completion Failure Response

If required fields are missing:

```json
{
  "registered": true,
  "processable": false,
  "requested_process": "activate.devin_session.v1",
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
