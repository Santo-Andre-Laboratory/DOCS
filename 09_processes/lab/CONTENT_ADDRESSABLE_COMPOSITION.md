# Content-Addressable Composition

## 1. Purpose

This document explains how Lab records, processes, schedules, routes, retries, notifications, evidence, and experiments compose without mutating each other.

The Lab registers everything as memory. Processing only happens when a registered record satisfies a current process contract.

Composition happens by content-addressed references.

A process does not need to rewrite another process in order to extend it. It cites it by hash.

## 2. Root Rule

```
Registration is open.
Activation is contractual.
Composition is by content-addressed reference.
```

A registered record may be incomplete, inert, partial, vague, or unconfirmed.

A process may run only when the record matches a current process contract.

A process may wrap, route, schedule, retry, notify, or evidence another record by citing its hash.

No wrapper mutates the original record.

## 3. Content and Envelope

The Lab distinguishes between **content** and **envelope**.

### Content

Content defines the substantive institutional object.

Examples:

```
research experiment
worker run request
evidence closure
memory register
GitHub check result
notification message
```

Content answers:

```
What is this about?
What is being acted upon?
What is the claim, request, experiment, object, or result?
```

A content record receives a `content_hash`.

### Envelope

An envelope defines how content is carried, routed, scheduled, retried, delivered, or offered for activation.

Examples:

```
scheduled for tomorrow
route to Devin
send to local worker
notify Dan if doubt
retry after one hour
publish to GitHub
```

Envelope answers:

```
When should this be reconsidered?
Where should this be sent?
How should it be offered for activation?
What should happen on doubt or failure?
```

An envelope record receives its own `envelope_hash`.

The envelope cites the content by `target_content_hash`.

## 4. Hashes

The Lab uses content-addressed hashes to preserve stable identity.

```
content_hash  = hash of the canonical content bytes
envelope_hash = hash of the canonical envelope bytes
```

If content changes, it becomes new content with a new hash.

If an envelope changes, it becomes a new envelope with a new hash.

Nothing is silently edited.

## 5. Composition Pattern

A composition has this shape:

```
content record
  has content_hash

envelope record
  has envelope_hash
  cites target_content_hash
  declares target_process
```

Example:

```
research experiment content
+ schedule envelope
+ route-to-devin envelope
+ evidence closure record
```

All are separate records.

All can be registered.

Only complete records activate behavior.

## 6. Example: Scheduled Research Experiment

A research experiment is substantive content.

```yaml
who: research-profile.hash
did: request_research_experiment
this: experiment.pre-ghost-exp-001
when:
  requested_at: 2026-06-21T10:00:00Z
confirmed_by: dan.signature.hash
if_ok: submit_experiment_result_candidate
if_doubt: freeze_and_request_missing_fields
if_not: cancel_experiment_and_create_failure_evidence
status: registered
AUX:
  process: activate.research_experiment.v1
  experiment_id: exp-001
  hypothesis: Pre-Ghost risk can be detected before false closure.
  method: score candidate records against weak-field signals
  acceptance_criteria:
    - replay_hash_matches
    - score_minimum: 0.75
  evidence_expected:
    - run_folder
    - input_set_hash
    - output_scores
    - result_candidate
```

This record receives:

```
content_hash: hash:experiment_request_v1
```

A schedule is an envelope over that content.

```yaml
who: dan.hash
did: schedule_process
this: hash:experiment_request_v1
when:
  scheduled_for: 2026-06-22T09:00:00Z
confirmed_by: dan.signature.hash
if_ok: recheck_target_process
if_doubt: hold_for_completion
if_not: expire_schedule
status: registered
AUX:
  process: activate.schedule_target.v1
  target_process: activate.research_experiment.v1
  target_content_hash: hash:experiment_request_v1
  idempotency_key: schedule-envelope-20260622
```

This record receives:

```
envelope_hash: hash:schedule_envelope_v1
```

At `scheduled_for`, the scheduler does not run the experiment directly.

It does this:

```
1. Read the schedule envelope.
2. Fetch target_content_hash.
3. Read target_process.
4. Run check_activation(target_content_hash, target_process).
5. If complete, offer the content for activation.
6. If incomplete, follow if_doubt.
7. If impossible, expired, or refused, follow if_not.
```

The schedule is not the experiment.

The schedule is a temporal envelope over the experiment.

## 7. Example: Same Experiment, Different Envelopes

The same experiment content can be wrapped many ways.

```
hash:experiment_request_v1
  wrapped by hash:schedule_tomorrow
  wrapped by hash:route_to_devin
  wrapped by hash:notify_dan_on_doubt
  wrapped by hash:retry_after_one_hour
```

Each wrapper is a separate registered record.

The experiment content remains unchanged.

## 8. Process Classes

Every process contract should declare its class.

```yaml
process_class: content | envelope | effect | evidence | projection
```

### Content process

Defines a substantive object or request.

Examples:

```
memory-register.v1
research-experiment.v1
worker-run.v1
```

### Envelope process

Wraps another record by hash.

Examples:

```
schedule-target.v1
route-to-devin.v1
retry-after.v1
notify-on-doubt.v1
```

### Effect process

Crosses into external consequence.

Examples:

```
github-check.v1
notification.v1
```

### Evidence process

Attaches, verifies, or closes evidence.

Examples:

```
evidence-closure.v1
```

### Projection process

Builds a read model from registered memory.

Examples:

```
projection-build.v1
```

## 9. Process Contract Requirements

Every process contract should include:

```yaml
process_id: activate.example.v1
process_class: content | envelope | effect | evidence | projection
composable: true
requires_target_hash: true | false
```

Envelope processes should include:

```yaml
required_aux:
  - target_content_hash
  - target_process
  - idempotency_key
```

Effect processes should include:

```yaml
required_aux:
  - reversibility_class
  - blast_radius
  - idempotency_key
```

Evidence processes should include:

```yaml
required_aux:
  - subject_ref
  - evidence_refs
  - artifact_hashes
```

## 10. No Mutation Rule

Wrapping content creates a new record.

Scheduling content creates a new record.

Routing content creates a new record.

Retrying content creates a new record.

Notifying about content creates a new record.

Attaching evidence creates a new record.

None of these mutate the original content.

If the original content must be changed, the Lab registers a new content record with a new content hash.

## 11. Activation Rule

A record may be registered by arrival.

A record may only run by matching a current Lab process contract.

An envelope may only activate its target if:

```
the envelope is complete
the target_content_hash resolves
the target_process exists
the target record satisfies the target process contract
the required infrastructure is available
the idempotency rule passes
```

If these conditions fail, the record remains registered but inert, pending, doubted, expired, or refused according to its continuations.

## 12. Operational Sentence

The Lab does not compose by editing records.

The Lab composes by registering new records that cite prior records by hash.

Content says what something is.

Envelope says when, where, or how that content is offered for activation.

Evidence says what happened.

Effects say what crossed outward.

Projections say how memory was viewed.

The original record remains intact.
