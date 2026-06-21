# Example: GitHub Check — Complete Record

## Context

A worker run has completed. The Lab now publishes a GitHub check run for the commit.

## Record

```yaml
who: worker_result_7a3f9c
did: request_github_check
this: pr://ubl-ops/my-project/42
when:
  completed_at: 2026-06-21T15:30:00Z
confirmed_by: worker_result_hash
if_ok: post_github_check
if_doubt: request_missing_fields
if_not: create_failure_evidence
status: activatable
AUX:
  process: activate.github_check.v1
  github_repo: ubl-ops/my-project
  github_target: pull_request/42
  commit_sha: a1b2c3d4
  result_summary: "All tests passed. 2 new warnings in lint."
  evidence_ref: evidence://run-7a3f9c
  idempotency_key: gh-check-20260621-pr42-a1b2c3d4
```

## Evaluation

- `who`: authenticated — worker result is a known Lab component.
- `did`: canonical — `request_github_check` matches contract.
- `this`: addressable — PR reference is concrete.
- `when`: `completed_at` present.
- `confirmed_by`: worker_result_hash present.
- `if_ok`, `if_doubt`, `if_not`: all named and compatible.
- `status`: activatable.
- `AUX`: all required fields present.

## Result

```json
{
  "registered": true,
  "processable": true,
  "requested_process": "activate.github_check.v1",
  "missing_fields": [],
  "next_status": "processing"
}
```
