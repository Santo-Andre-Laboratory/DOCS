---
process_id: activate.notification.v1
title: Send Notification
status: active
kind: notification
version: v1
owner: Santo Andre Laboratory
process_class: effect
wakes:
  - notifier
requires_infra:
  - notifier
composable: true
requires_target_hash: false
idempotency: required
evidence_required: true
---

# Send Notification

## Purpose

Sends a notification to a human or external channel.

If complete, the notifier sends the message once. The send receipt is registered as evidence.

## Activation Rule

A record may run this process only when:

1. `AUX.process` equals `activate.notification.v1`.
2. All required slot rules pass.
3. All required AUX fields exist.
4. The notifier infrastructure is available and configured.
5. The idempotency rule passes.

## Machine Contract

```yaml
process_class: effect
composable: true
requires_target_hash: false

required_slots:
  who: authorized
  did:
    one_of:
      - request_notification
      - send_notification
  this: descriptive
  when:
    required_modes:
      - requested_at
      - scheduled_for
  confirmed_by:
    one_of:
      - evidence
      - process
      - human_decision
  if_ok:
    one_of:
      - record_notification_sent
  if_doubt:
    one_of:
      - hold_for_confirmation
      - ask_human
  if_not:
    one_of:
      - do_not_notify
      - archive_inert
      - notify_operator_by_safer_channel
  status:
    one_of:
      - registered
      - pending_completion
      - activatable

required_aux:
  - process
  - recipient
  - channel
  - message
  - reason
  - idempotency_key
  - reversibility_class
```

## Does Not

- Does not admit truth.
- Does not close the underlying task.
- Does not retry indefinitely on delivery failure.
- Does not run if the notifier is not configured.
- Does not send to unverified recipients.
- Does not guarantee read receipt or human attention.

## Completion Failure Response

If required fields are missing:

```json
{
  "registered": true,
  "processable": false,
  "requested_process": "activate.notification.v1",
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
