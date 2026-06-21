---
process_id: activate.route_to_devin.v1
title: Route to Devin
status: active
kind: external_execution_route
version: v1
owner: Santo Andre Laboratory
process_class: envelope
wakes:
  - devin_mcp
requires_infra:
  - devin_mcp
composable: true
requires_target_hash: true
idempotency: required
evidence_required: true
---

# Route to Devin

## Purpose

Routes a complete Lab content record to Devin for execution.

Devin is a route/backend, not the substantive content. The content is the experiment, run, doc audit, incident postmortem, or evidence closure. This process is the envelope that carries that content to Devin.

## Activation Rule

A record may run this process only when:

1. `AUX.process` equals `activate.route_to_devin.v1`.
2. `AUX.target_content_hash` points to a complete Lab content record.
3. `AUX.target_process` matches the process contract of the target content.
4. All required slot rules pass.
5. The Devin MCP infrastructure is available.
6. The idempotency rule passes.

## Machine Contract

```yaml
process_class: envelope
composable: true
requires_target_hash: true

required_slots:
  who: authorized
  did:
    one_of:
      - route_to_devin
      - delegate_to_devin
      - schedule_devin_execution
  this: addressable
    # this must be the target_content_hash
  when:
    required_modes:
      - requested_at
  confirmed_by:
    one_of:
      - authorization
      - prior_record_eligibility
      - human_confirmation
  if_ok:
    one_of:
      - start_devin_session
      - create_child_devin_session
  if_doubt:
    one_of:
      - request_missing_fields
      - freeze
      - ask_human
  if_not:
    one_of:
      - cancel_route
      - create_failure_evidence
      - open_repair_task
  status:
    one_of:
      - registered
      - pending_completion
      - activatable

required_aux:
  - process
  - target_content_hash
  - target_process
  - idempotency_key
  - devin_prompt_or_playbook
  - evidence_expected

optional_aux:
  - tags
  - acu_limit
  - parent_session_id
  - notification_targets
```

## Does Not

- Does not define the substantive content. The target content record does.
- Does not admit truth.
- Does not close evidence by itself. The target process may produce evidence.
- Does not bypass the target process contract.
- Does not run if the target content is incomplete or missing.

## Completion Failure Response

If the target content hash is missing or incomplete:

```json
{
  "registered": true,
  "processable": false,
  "requested_process": "activate.route_to_devin.v1",
  "missing_fields": ["target_content_hash", "target_process"],
  "next_status": "pending_completion"
}
```

## Evidence Obligation

```yaml
evidence_required: true
evidence_must_include:
  - input_record_hash
  - target_content_hash
  - process_id
  - started_at
  - completed_at
  - devin_session_id
  - result_status
  - output_summary
  - artifact_refs
```

## Migration Note

This process replaces the previous `activate.devin_session.v1` process, which incorrectly treated Devin as the content. The old process is deprecated; new records should use `activate.route_to_devin.v1`.
