# Example: Research Experiment + Route to Devin

## Overview

This example demonstrates how a research experiment (content) is wrapped by a Devin execution envelope. Devin is a route/backend, not the substantive content. The experiment content remains unchanged whether it is run locally, routed to Devin, or scheduled for later.

## Step 1: Content — Research Experiment

The substantive content is a research experiment with hypothesis, method, and acceptance criteria.

```yaml
who: research-profile.hash
did: request_research_experiment
this: experiment.exp-001.pre-ghost-detector
when:
  requested_at: 2026-06-21T10:00:00Z
confirmed_by: dan.signature.hash
if_ok: submit_experiment_result_candidate
if_doubt: freeze_and_request_missing_fields
if_not: cancel_experiment_and_create_failure_evidence
status: registered
AUX:
  process: activate.research_experiment.v1
  lab_process_class: content
  composable: true
  experiment_id: exp-001
  hypothesis: Pre-Ghost risk can be detected from weak-field signals before false closure.
  method: Run deterministic simulation over fixture Acts and classify pre-ghost signals.
  acceptance_criteria:
    - replay_hash_matches
    - invariants_passed
    - score_minimum: 0.75
  evidence_expected:
    - run.log
    - test.log
    - score.json
    - invariant_report.json
    - replay_hash.txt
```

This record receives:

```
content_hash: sha256:exp-001-content
```

## Step 2: Envelope — Route to Devin

Devin is an execution surface. It is not the content. The route envelope cites the experiment by hash.

```yaml
who: dan.hash
did: route_to_devin
this: sha256:exp-001-content
when:
  requested_at: 2026-06-21T10:05:00Z
confirmed_by: dan.signature.hash
if_ok: start_devin_session
if_doubt: ask_human
if_not: cancel_route
status: registered
AUX:
  process: activate.devin_session.v1
  lab_process_class: content          # open decision: may become envelope in future
  target_process: activate.research_experiment.v1
  target_content_hash: sha256:exp-001-content
  idempotency_key: route-exp-001-devin
```

> **Note:** In a future version, this envelope may be classified as `process_class: envelope` with `requires_target_hash: true`. For now, `devin-session.v1` remains `content` for backward compatibility.

## Step 3: Optional Envelope — Schedule

The same experiment can also be scheduled independently.

```yaml
who: dan.hash
did: schedule_target
this: sha256:exp-001-content
when:
  scheduled_for: 2026-06-22T09:00:00Z
confirmed_by: dan.signature.hash
if_ok: recheck_target_process
if_doubt: hold_for_completion
if_not: expire_schedule
status: registered
AUX:
  process: activate.schedule_target.v1
  lab_process_class: envelope
  target_process: activate.research_experiment.v1
  target_content_hash: sha256:exp-001-content
  idempotency_key: schedule-exp-001-20260622
```

The schedule envelope and the Devin route envelope are independent. Both cite the same content hash. Neither mutates the original experiment.

## Step 4: Evidence — Closure

After the experiment runs (whether through Devin or local worker), evidence attaches as a new record.

```yaml
who: worker-7a3f
did: attach_evidence
this: sha256:exp-001-content
when:
  completed_at: 2026-06-22T11:30:00Z
confirmed_by: worker_result_hash
if_ok: mark_evidence_attached
if_doubt: request_missing_artifacts
if_not: mark_evidence_incomplete
status: registered
AUX:
  process: activate.evidence_closure.v1
  lab_process_class: evidence
  subject_ref: sha256:exp-001-content
  evidence_refs:
    - sha256:run-folder-7a3f
    - sha256:result-candidate-b2c
  idempotency_key: evidence-exp-001-20260622
```

## Summary

```
sha256:exp-001-content
  -> content record (research experiment)
  -> cited by route-to-devin envelope (09_processes/lab/processes/devin-session.v1.md)
  -> cited by schedule-target envelope (09_processes/lab/processes/schedule-target.v1.md)
  -> cited by evidence-closure record (09_processes/lab/processes/evidence-closure.v1.md)
```

Four separate records. Three distinct hashes. No mutation.

The experiment content is the substantive object. Devin is one possible execution surface. Schedules decide when. Evidence records what happened. Each is a separate registered record that composes by content-addressed reference.
