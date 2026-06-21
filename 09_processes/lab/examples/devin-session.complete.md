# Example: Devin Session — Complete Record

## Context

A human operator requests a Devin session to refactor a module.

## Record

```yaml
who: human_operator_ubl_ops
did: request_devin_session
this: repo://ubl-ops/my-project/src/module.ts refactor extract-helpers
when:
  requested_at: 2026-06-21T14:00:00Z
confirmed_by: authenticated_session
if_ok: submit_worker_result_candidate
if_doubt: request_missing_fields
if_not: cancel
status: activatable
AUX:
  process: activate.devin_session.v1
  target_repo: ubl-ops/my-project
  task_summary: "Refactor src/module.ts: extract helper functions into src/helpers/"
  acceptance_criteria:
    - "All tests pass"
    - "No regressions in dependent modules"
    - "Code review approved"
  evidence_expected:
    - test_results
    - diff
    - review_thread
  idempotency_key: devin-20260621-module-refactor-001
  blast_radius: src/module.ts, src/helpers/, tests/
```

## Evaluation

- `who`: authenticated — human operator with active session.
- `did`: canonical — `request_devin_session` matches contract.
- `this`: addressable — repo path and task description are concrete.
- `when`: `requested_at` present.
- `confirmed_by`: authenticated_session present.
- `if_ok`, `if_doubt`, `if_not`: all named and compatible.
- `status`: activatable.
- `AUX`: all required fields present.

## Result

```json
{
  "registered": true,
  "processable": true,
  "requested_process": "activate.devin_session.v1",
  "missing_fields": [],
  "next_status": "processing"
}
```
