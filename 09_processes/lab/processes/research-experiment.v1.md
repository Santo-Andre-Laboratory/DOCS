---
process_id: activate.research_experiment.v1
title: Research Experiment Run
status: experimental
kind: research
version: v1
owner: Santo Andre Laboratory
process_class: content
wakes:
  - local_worker
  - evidence_store
requires_infra:
  - local_worker
  - evidence_store
composable: true
requires_target_hash: false
idempotency: required
evidence_required: true
---

# Research Experiment Run

## Purpose

Runs a Lab research experiment, such as EXP-001 Pre-Ghost Detector, with explicit hypothesis, inputs, acceptance criteria, and evidence.

If complete, the Lab runs the experiment through the declared worker path. The experiment must produce a run folder, result candidate, and evidence bundle.

## Activation Rule

A record may run this process only when:

1. `AUX.process` equals `activate.research_experiment.v1`.
2. All required slot rules pass.
3. All required AUX fields exist.
4. The local worker and evidence store infrastructure are available.
5. The idempotency rule passes.

## Machine Contract

```yaml
process_class: content
composable: true
requires_target_hash: false

required_slots:
  who: authorized
  did:
    one_of:
      - request_research_experiment
      - run_experiment
  this: addressable
  when:
    required_modes:
      - requested_at
  confirmed_by:
    one_of:
      - research_authorization
      - human_confirmation
      - admitted_short_term_action
  if_ok:
    one_of:
      - submit_experiment_result_candidate
      - attach_evidence
  if_doubt:
    one_of:
      - freeze
      - ask_human
      - request_missing_fields
      - create_ghost_record
  if_not:
    one_of:
      - cancel_experiment
      - create_failure_evidence
      - open_repair_task
  status:
    one_of:
      - registered
      - pending_completion
      - activatable

required_aux:
  - process
  - experiment_id
  - hypothesis
  - inputs
  - method
  - acceptance_criteria
  - evidence_expected
  - idempotency_key
```

## Does Not

- Does not admit truth.
- Does not close the research front.
- Does not publish to external systems by itself.
- Does not mutate evidence after creation.
- Does not run if the experiment worker is not started.
- Does not bypass the experiment's own acceptance criteria.
- Does not guarantee reproducibility (experimental status).

## Completion Failure Response

If required fields are missing:

```json
{
  "registered": true,
  "processable": false,
  "requested_process": "activate.research_experiment.v1",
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
