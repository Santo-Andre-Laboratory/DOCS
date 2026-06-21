---
process_id: activate.schedule_target.v1
title: Schedule Target
status: active
kind: schedule
version: v1
owner: Santo Andre Laboratory
process_class: envelope
wakes:
  - scheduler
requires_infra:
  - scheduler
composable: true
requires_target_hash: true
idempotency: required
evidence_required: true
---

# Schedule Target

## Purpose

Schedules a future Lab process without executing it immediately.

The schedule is an **envelope**, not the content itself. It cites a target content record by `target_content_hash` and a target process by `target_process`.

The scheduler does not run the target content directly. At `scheduled_for`, the scheduler reads the envelope, fetches `target_content_hash`, reads `target_process`, and runs `check_activation(target_content_hash, target_process)`. If complete, the content is offered for activation. If incomplete, `if_doubt` applies. If impossible or expired, `if_not` applies.

## Activation Rule

A record may run this process only when:

1. `AUX.process` equals `activate.schedule_target.v1`.
2. All required slot rules pass.
3. All required AUX fields exist.
4. The scheduler infrastructure is available.
5. The idempotency rule passes.

## Machine Contract

```yaml
process_class: envelope
composable: true
requires_target_hash: true

required_slots:
  who: authorized
  did:
    one_of:
      - schedule_target
      - schedule_process
  this: addressable
  when:
    required_modes:
      - scheduled_for
  confirmed_by:
    one_of:
      - human_confirmation
      - authenticated_session
      - authorized_process_signature
  if_ok:
    one_of:
      - recheck_target_process
      - enqueue_target_process
  if_doubt:
    one_of:
      - hold_for_completion
      - ask_human
      - request_missing_fields
  if_not:
    one_of:
      - expire_schedule
      - cancel_schedule
      - notify_operator
  status:
    one_of:
      - registered
      - pending_completion
      - activatable

required_aux:
  - process
  - target_content_hash
  - target_process
  - scheduled_for
  - idempotency_key

optional_aux:
  - timezone
```

## Does Not

- Does not admit truth.
- Does not execute the target process directly.
- Does not bypass the target process's own contract.
- Does not reschedule automatically if the target fails.
- Does not run if the scheduler is not started.
- Does not guarantee exact-time execution (best-effort wake).
- Does not mutate the target content record.
- Does not create or modify the target content — it only cites it by hash.

## Completion Failure Response

If required fields are missing:

```json
{
  "registered": true,
  "processable": false,
  "requested_process": "activate.schedule_target.v1",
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
