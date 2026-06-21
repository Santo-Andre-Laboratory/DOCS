---
process_id: activate.github_check.v1
title: Publish GitHub Check or PR Comment
status: active
kind: external_effect
version: v1
owner: Santo Andre Laboratory
process_class: effect
wakes:
  - github_app
requires_infra:
  - github_app
composable: true
requires_target_hash: false
idempotency: required
evidence_required: true
---

# Publish GitHub Check or PR Comment

## Purpose

Publishes Lab result information back to GitHub as a check, comment, or review signal.

If complete, the GitHub App publishes the requested check/comment. The publication result is registered as evidence.

## Activation Rule

A record may run this process only when:

1. `AUX.process` equals `activate.github_check.v1`.
2. All required slot rules pass.
3. All required AUX fields exist.
4. The GitHub App infrastructure is available and configured.
5. The idempotency rule passes.

## Machine Contract

```yaml
process_class: effect
composable: true
requires_target_hash: false

required_slots:
  who: authenticated
  did:
    one_of:
      - request_github_check
      - publish_check
      - post_comment
      - update_pr_status
  this: addressable
  when:
    required_modes:
      - requested_at
      - completed_at
  confirmed_by:
    one_of:
      - evidence_ref
      - worker_result_hash
      - authenticated_lab_decision
  if_ok:
    one_of:
      - post_github_check
      - post_pr_comment
      - update_check_status
  if_doubt:
    one_of:
      - freeze
      - request_missing_fields
      - ask_human
  if_not:
    one_of:
      - do_not_publish
      - notify_operator
      - create_failure_evidence
  status:
    one_of:
      - registered
      - pending_completion
      - activatable

required_aux:
  - process
  - github_repo
  - github_target
  - commit_sha
  - result_summary
  - evidence_ref
  - idempotency_key
```

## Does Not

- Does not admit truth.
- Does not close the underlying Lab task.
- Does not mutate evidence bundles.
- Does not run if GitHub App is not configured.
- Does not bypass repository access checks.
- Does not retry indefinitely on GitHub API failures.

## Completion Failure Response

If required fields are missing:

```json
{
  "registered": true,
  "processable": false,
  "requested_process": "activate.github_check.v1",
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
