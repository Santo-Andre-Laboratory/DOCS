# Example: Composition by Hash

## Overview

This example demonstrates how Lab records compose by content-addressed references without mutating each other.

The same content can be wrapped by multiple envelopes. Evidence attaches to content without changing it. Effects cross outward without rewriting their source.

## Composition Chain

```
research-experiment content
  content_hash: hash:exp-001-content

schedule-target envelope
  envelope_hash: hash:exp-001-schedule
  target_content_hash: hash:exp-001-content
  target_process: activate.research_experiment.v1

evidence-closure record
  content_hash: hash:exp-001-evidence
  subject_ref: hash:exp-001-content
  evidence_refs:
    - hash:run-folder-7a3f
    - hash:result-candidate-b2c
```

Each is a separate registered record. None mutates the others.

---

## Step 1: Content — Research Experiment

A research experiment is substantive content. The source card is:

<ref_file file="/Users/ubl-ops/Meu-Lab/CORPUS/research/fronts/pre-ghost-immune-recognition/EXP-001.candidate.act.json" />

Mapped to Lab process contract:

```yaml
who: chief_of_staff
did: issued
this: experiment.exp-001.pre-ghost-detector
when:
  requested_at: 2026-06-14T19:43:28Z
confirmed_by: research_profile:santo-andre.research-profile.v1
if_ok: provision sandbox and assign verifier/critic after readiness check
if_doubt: hold experiment until missing hashes or fixtures are resolved
if_not: reject experiment as ungrounded if chain refs are absent
status: candidate
AUX:
  process: activate.research_experiment.v1
  lab_process_class: content
  composable: true
  experiment_id: exp-001
  hypothesis: Pre-Ghost risk can be detected from vague actor, vague verb, weak confirmation, empty if_doubt, status mismatch, missing evidence, and contradiction shadow.
  method: Run deterministic simulation over fixture Acts and classify pre-ghost signals; compare against verifier and critic findings.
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
    - report.md
    - candidate_acts/
```

This record receives:

```
content_hash: sha256:EXP-001.candidate.act.json
source_path: CORPUS/research/fronts/pre-ghost-immune-recognition/EXP-001.candidate.act.json
```

## Step 2: Envelope — Schedule Target

A schedule wraps the experiment content by hash. It is not the experiment. See:

<ref_file file="/Users/ubl-ops/Meu-Lab/09_processes/lab/processes/schedule-target.v1.md" />

```yaml
who: dan.hash
did: schedule_target
this: sha256:EXP-001.candidate.act.json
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
  target_content_hash: sha256:EXP-001.candidate.act.json
  idempotency_key: schedule-exp-001-20260622
```

This record receives:

```
envelope_hash: sha256:schedule-envelope-v1
source_path: 09_processes/lab/examples/composition-by-hash.md (Step 2)
```

### Behavior at scheduled_for

The scheduler does not run the experiment directly. It performs:

```
1. Read the schedule envelope.
2. Fetch target_content_hash (hash:exp-001-content).
3. Read target_process (activate.research_experiment.v1).
4. Run check_activation(target_content_hash, target_process).
5. If complete, offer the content for activation.
6. If incomplete, follow if_doubt.
7. If impossible, expired, or refused, follow if_not.
```

The schedule is a temporal envelope. The experiment remains unchanged.

## Step 3: Envelope — Route to Devin (Optional)

The same experiment content can be wrapped by a different envelope.

```yaml
who: dan.hash
did: route_to_devin
this: hash:exp-001-content
when:
  requested_at: 2026-06-21T10:05:00Z
confirmed_by: dan.signature.hash
if_ok: start_devin_session
if_doubt: ask_human
if_not: cancel_route
status: registered
AUX:
  process: activate.route_to_devin.v1
  target_process: activate.research_experiment.v1
  target_content_hash: hash:exp-001-content
  idempotency_key: route-exp-001-devin
```

This envelope is independent of the schedule envelope. Both cite the same content hash. Neither mutates the original.

## Step 4: Evidence — Closure

After the experiment runs, evidence is attached as a new record. See:

<ref_file file="/Users/ubl-ops/Meu-Lab/09_processes/lab/processes/evidence-closure.v1.md" />

```yaml
who: worker-7a3f
did: attach_evidence
this: sha256:EXP-001.candidate.act.json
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
  subject_ref: sha256:EXP-001.candidate.act.json
  evidence_refs:
    - sha256:run-folder-7a3f
    - sha256:result-candidate-b2c
  artifact_hashes:
    - sha256:abc123...
    - sha256:def456...
  idempotency_key: evidence-exp-001-20260622
```

This record receives:

```
content_hash: sha256:evidence-closure-v1
```

The evidence record cites the original experiment by `subject_ref`. The original experiment record is not modified.

## Step 5: Effect — GitHub Check

The result is published to GitHub as a new effect record. See:

<ref_file file="/Users/ubl-ops/Meu-Lab/09_processes/lab/processes/github-check.v1.md" />

```yaml
who: lab-component.hash
did: request_github_check
this: pr://ubl-ops/my-project/42
when:
  completed_at: 2026-06-22T11:35:00Z
confirmed_by: evidence_ref
if_ok: post_github_check
if_doubt: request_missing_fields
if_not: do_not_publish
status: registered
AUX:
  process: activate.github_check.v1
  lab_process_class: effect
  github_repo: ubl-ops/my-project
  github_target: pull_request/42
  commit_sha: a1b2c3d4
  result_summary: "Experiment exp-001 complete. Pre-Ghost score: 0.82."
  evidence_ref: sha256:evidence-closure-v1
  idempotency_key: gh-check-exp-001-pr42
```

The GitHub check cites the evidence record by `evidence_ref`. The evidence record and the original experiment remain unchanged.

## Summary

```
sha256:EXP-001.candidate.act.json
  -> content record at: CORPUS/research/fronts/pre-ghost-immune-recognition/EXP-001.candidate.act.json
  -> cited by schedule-target envelope (09_processes/lab/processes/schedule-target.v1.md)
  -> cited by route-to-devin envelope (future)
  -> cited by evidence-closure record (09_processes/lab/processes/evidence-closure.v1.md)
  -> cited by github-check effect (09_processes/lab/processes/github-check.v1.md)
```

Five separate records. Four distinct hashes. No mutation.

The Lab composes by registering new records that cite prior records by hash. Content says what something is. Envelope says when, where, or how that content is offered for activation. Evidence says what happened. Effects say what crossed outward.

---

## Step 6: Multiple Envelopes over the Same Content

The same experiment content can be wrapped by multiple independent envelopes:

```yaml
# Content: research experiment
content_hash: sha256:EXP-001.candidate.act.json

# Envelope 1: schedule for tomorrow
envelope_hash: sha256:schedule-tomorrow
  target_content_hash: sha256:EXP-001.candidate.act.json
  target_process: activate.research_experiment.v1

# Envelope 2: route to Devin
envelope_hash: sha256:route-to-devin
  target_content_hash: sha256:EXP-001.candidate.act.json
  target_process: activate.research_experiment.v1

# Envelope 3: notify on doubt
envelope_hash: sha256:notify-on-doubt
  target_content_hash: sha256:EXP-001.candidate.act.json
  target_process: activate.research_experiment.v1
```

Each envelope is a separate registered record. The experiment content remains unchanged. The envelopes declare how, when, and where the content should be offered for activation. None of them mutates the original.

> **Note on `route-to-devin`:** Devin is a route/backend, not the substantive content. In a future version, `devin-session.v1` may become `route-to-devin.v1` (envelope class) because the content is the experiment or task, and Devin is merely the execution surface.
