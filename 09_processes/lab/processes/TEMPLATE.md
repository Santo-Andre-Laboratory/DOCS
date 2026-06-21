---
process_id: activate.example.v1
title: Human-readable process name
status: draft | active | experimental | disabled | deprecated
version: v1
owner: Santo Andre Laboratory
process_class: content | envelope | effect | evidence | projection
kind: memory | execution | external_effect | schedule | evidence | notification | projection | research
wakes:
  - none | local_worker | devin_mcp | github_app | scheduler | notifier | projector | evidence_store
requires_infra:
  - none | devin_mcp | github_app | local_worker | scheduler | notifier | evidence_store
composable: true | false
requires_target_hash: true | false
idempotency: required | not_required
evidence_required: true | false
---

# Human-readable process name

## Purpose

Short description of what this process does.

This process activates when a registered Lab record requests...

## Activation Rule

A record may run this process only when:

1. `AUX.process` equals this `process_id`.
2. All required slot rules pass.
3. All required AUX fields exist.
4. The target infrastructure is available.
5. The idempotency rule passes.

If these are not true, the record remains registered but inert.

## Machine Contract

```yaml
process_class: <content | envelope | effect | evidence | projection>
composable: <true | false>
requires_target_hash: <true | false>

required_slots:
  who: <see FIELD_COMPLETION_RULES.md>
  did:
    one_of:
      - <canonical_verb>
  this: <addressable | descriptive>
  when:
    required_modes:
      - <mode>
  confirmed_by:
    one_of:
      - <confirmation_type>
  if_ok:
    one_of:
      - <success_continuation>
  if_doubt:
    one_of:
      - <uncertainty_handler>
  if_not:
    one_of:
      - <failure_handler>
  status:
    one_of:
      - <allowed_status>

required_aux:
  - process
  - process_version
  - idempotency_key
  # For envelope processes, also include:
  # - target_content_hash
  # - target_process
  # Add process-specific fields below
```

## Does Not

- Does not admit truth.
- Does not close the task.
- Does not publish to external systems by itself.
- Does not mutate evidence.
- Does not run if required infrastructure is missing.

## Completion Failure Response

If required fields are missing:

```json
{
  "registered": true,
  "processable": false,
  "requested_process": "activate.example.v1",
  "missing_fields": [],
  "next_status": "pending_completion"
}
```

## Evidence Obligation

Every process that does work must return evidence.

```yaml
evidence_required: true | false
evidence_must_include:
  - input_record_hash
  - process_id
  - started_at
  - completed_at
  - result_status
  - logs_or_trace
  - artifact_refs
```
