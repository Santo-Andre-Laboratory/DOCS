# Example: Devin Session — Missing Evidence Expected

## Context

A human operator requests a Devin session but forgets to specify what evidence is required.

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
status: registered
AUX:
  process: activate.devin_session.v1
  target_repo: ubl-ops/my-project
  task_summary: "Refactor src/module.ts: extract helper functions into src/helpers/"
  acceptance_criteria:
    - "All tests pass"
    - "No regressions in dependent modules"
    - "Code review approved"
  # evidence_expected: MISSING
  idempotency_key: devin-20260621-module-refactor-001
  blast_radius: src/module.ts, src/helpers/, tests/
```

## Evaluation

- `who`: authenticated.
- `did`: canonical.
- `this`: addressable.
- `when`: present.
- `confirmed_by`: present.
- `if_ok`, `if_doubt`, `if_not`: present.
- `status`: registered (cannot be activatable yet).
- `AUX.evidence_expected`: **missing**.

## Result

```json
{
  "registered": true,
  "processable": false,
  "requested_process": "activate.devin_session.v1",
  "missing_fields": [
    "AUX.evidence_expected"
  ],
  "next_status": "pending_completion"
}
```

## Resolution

Operator adds `evidence_expected`:

```yaml
AUX:
  evidence_expected:
    - test_results
    - diff
    - review_thread
```

Record re-evaluated as activatable.
