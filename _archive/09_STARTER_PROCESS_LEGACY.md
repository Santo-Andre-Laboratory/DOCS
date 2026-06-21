Santo Andre Laboratory — Starter Process Catalog

0. Doctrine

The Lab registers everything, but processes only complete records.

A record may be admitted into Lab memory even when it is vague, partial, contradictory, unconfirmed, or unfinished. Registration preserves reality.

Processing is different. A registered record may activate real infrastructure behavior only when it matches a current Lab process contract.

Therefore:

Registration needs the Lab slot shape.
Processing needs a process contract.

The stable Lab register slots are:

who
did
this
when
confirmed_by
if_ok
if_doubt
if_not
status
AUX

Each process contract defines how those slots must be filled for that process to run.

A missing field does not make a record invalid as memory. It makes the record inert for the requested process.

⸻

1. Canonical Process Template

Every runnable Lab process should be documented using this template.

Process Identity

process_id: activate.example.v1
title: Human-readable process name
status: draft | active | experimental | disabled | deprecated
version: v1
owner: Santo Andre Laboratory
kind: memory | execution | external_effect | schedule | evidence | notification | projection | research
wakes:
  - none | local_worker | devin_mcp | github_app | scheduler | notifier | projector | evidence_store

Purpose

Short description of what this process does.

This process activates when a registered Lab record requests...

Activation Rule

A record may run this process only when:

1. AUX.process equals this process_id.
2. All required slot rules pass.
3. All required AUX fields exist.
4. The target infrastructure is available.
5. The idempotency rule passes.

If these are not true, the record remains registered but inert.

Slot Completion Rules

who

Defines who is allowed to request or perform this process.

required: true | false
accepted_forms:
  - human_identity_hash
  - agent_passport_hash
  - github_actor
  - github_app_installation
  - devin_session_hash
  - lab_worker_hash
activation_requirement: weak | authenticated | signed | authorized

Completion rule:

For this process, `who` must identify the actor responsible for the requested consequence.

did

Defines the action verb that selects or agrees with this process.

required: true
accepted_values:
  - request_process
  - request_run
  - request_devin_session
  - request_github_check
  - attach_evidence
  - schedule_action
  - send_notification

Completion rule:

`did` must describe the movement requested by the record and must be compatible with AUX.process.

this

Defines the object, substrate, or target.

required: true
accepted_forms:
  - canonical_object_hash
  - file_path
  - repo_ref
  - github_issue_ref
  - github_pr_ref
  - run_id
  - evidence_bundle_hash
  - experiment_id

Completion rule:

`this` must be addressable without guessing.

when

Defines the temporal meaning required by the process.

required: true
accepted_modes:
  - registered_at
  - happened_at
  - scheduled_for
  - not_before
  - deadline
  - retry_after

Completion rule:

`when` must state whether the record describes a past event, present request, or future scheduled action.

confirmed_by

Defines what proof, witness, signature, or authority is required.

required: true | false
accepted_forms:
  - author_signature
  - github_webhook_signature
  - human_confirmation
  - worker_result_hash
  - run_folder_hash
  - evidence_bundle_hash
  - test_result
  - none

Completion rule:

`confirmed_by` must provide the level of proof required before this process may produce consequence.

if_ok

Defines the success continuation.

required: true
accepted_forms:
  - submit_result_candidate
  - enqueue_worker
  - start_devin_session
  - post_github_check
  - send_notification
  - close_record
  - attach_evidence

Completion rule:

`if_ok` must name the next consequence if the process succeeds.

if_doubt

Defines the uncertainty path.

required: true
accepted_forms:
  - freeze
  - pending_completion
  - ask_human
  - request_missing_fields
  - create_ghost_record
  - retry_after
  - hold_for_confirmation

Completion rule:

`if_doubt` must tell the Lab what to do when it cannot honestly proceed.

if_not

Defines the safe exit path.

required: true
accepted_forms:
  - cancel
  - mark_invalid_for_activation
  - create_failure_evidence
  - notify_operator
  - archive_inert
  - open_repair_task
  - refuse_external_effect

Completion rule:

`if_not` must tell the Lab what to do when the process is refused, impossible, cancelled, or failed.

status

Defines lifecycle state.

required: true
accepted_values:
  - registered
  - inert
  - pending_completion
  - activatable
  - processing
  - running
  - submitted
  - accepted
  - doubted
  - refused
  - failed
  - closed

Completion rule:

`status` describes lifecycle state. It does not activate behavior by itself.

AUX

Defines process-specific structure.

required: true
must_include:
  - process
  - process_version
  - idempotency_key
optional:
  - target_repo
  - target_branch
  - target_commit
  - worker_backend
  - acceptance_criteria
  - evidence_expected
  - schedule
  - blast_radius
  - reversibility_class
  - model
  - budget
  - trace_id

Completion rule:

AUX must contain the process-specific fields required by this process contract.

Required AUX Fields

required_aux:
  - AUX.process
  - AUX.process_version
  - AUX.idempotency_key

Additional fields depend on the process.

Infrastructure Check

requires_infra:
  - none | devin_mcp | github_app | local_worker | scheduler | notifier | evidence_store
infra_must_be_available: true | false

If infrastructure is unavailable:

registered: yes
processable: no
reason: infrastructure_unavailable
next_status: pending

Idempotency Rule

Every process that wakes infrastructure must define an idempotency key.

The same idempotency key must not cause the same irreversible behavior twice.

Evidence Obligation

Every process that does work must return evidence.

evidence_required: true | false
evidence_must_include:
  - input_record_hash
  - process_id
  - started_at
  - completed_at
  - result_status
  - logs_or_trace
  - artifact_refs

Completion Failure Response

If required fields are missing:

registered: true
processable: false
status: pending_completion
if_doubt: request_missing_fields

The Lab should return:

{
  "registered": true,
  "processable": false,
  "requested_process": "activate.example.v1",
  "missing_fields": [],
  "next_status": "pending_completion"
}

⸻

2. Starter Catalog

2.1 activate.memory_register.v1

process_id: activate.memory_register.v1
title: Memory Registration
status: active
kind: memory
wakes:
  - none

Purpose:

Registers material into Lab memory without activating infrastructure.

Required fields:

who: optional
did: optional
this: required
when: required
confirmed_by: optional
if_ok: optional
if_doubt: optional
if_not: optional
status: required
AUX.process: optional

Slot rules:

who:
  May be known, unknown, anonymous, imported, or system-derived.
did:
  May be any descriptive verb.
this:
  Must contain the material being remembered or a pointer to it.
when:
  Must include registered_at.
confirmed_by:
  May be empty.
if_ok:
  May be empty because no consequence is requested.
if_doubt:
  May be empty or set to archive_inert.
if_not:
  May be empty.
status:
  Must be registered or inert.
AUX:
  May contain source, import metadata, raw payload, tags, hashes, or notes.

Activation behavior:

No infrastructure wakes.
The record is stored, searchable, and available for later completion.

⸻

2.2 activate.devin_session.v1

process_id: activate.devin_session.v1
title: Start Devin Session
status: active
kind: external_execution
wakes:
  - devin_mcp

Purpose:

Starts a Devin session for a complete Lab work request.

Required fields:

who: required
did: required
this: required
when: required
confirmed_by: required
if_ok: required
if_doubt: required
if_not: required
status: required
AUX.process: required
AUX.target_repo: required
AUX.task_summary: required
AUX.acceptance_criteria: required
AUX.evidence_expected: required
AUX.idempotency_key: required
AUX.blast_radius: required

Slot rules:

who:
  Must be an authenticated human, authorized agent, GitHub App installation, or Lab component allowed to request Devin work.
did:
  Must be request_devin_session or request_external_execution.
this:
  Must identify the target work object: repo, issue, PR, file path, experiment, or short-term action.
when:
  Must include requested_at. May include scheduled_for if the Devin session should start later.
confirmed_by:
  Must include a signature, authenticated session, GitHub webhook signature, or explicit human confirmation.
if_ok:
  Must specify where the Devin session result should return, usually submit_worker_result_candidate or attach_evidence_candidate.
if_doubt:
  Must specify request_missing_fields, ask_human, or freeze.
if_not:
  Must specify cancel, mark_invalid_for_activation, or notify_operator.
status:
  Must be registered, pending_completion, or activatable before execution. It becomes processing/running only after activation.
AUX:
  Must include process, target_repo, task_summary, acceptance_criteria, evidence_expected, idempotency_key, and blast_radius.

Activation behavior:

If complete, the Lab requests a Devin session through Devin MCP.
The Devin session id is recorded.
The result must return as evidence or worker-result candidate.

⸻

2.3 activate.github_check.v1

process_id: activate.github_check.v1
title: Publish GitHub Check or PR Comment
status: active
kind: external_effect
wakes:
  - github_app

Purpose:

Publishes Lab result information back to GitHub as a check, comment, or review signal.

Required fields:

who: required
did: required
this: required
when: required
confirmed_by: required
if_ok: required
if_doubt: required
if_not: required
status: required
AUX.process: required
AUX.github_repo: required
AUX.github_target: required
AUX.commit_sha: required
AUX.result_summary: required
AUX.evidence_ref: required
AUX.idempotency_key: required

Slot rules:

who:
  Must be a Lab component, GitHub App installation, authorized human, or worker result authorized to publish GitHub state.
did:
  Must be request_github_check, publish_check, post_comment, or update_pr_status.
this:
  Must identify a GitHub PR, issue, commit, or check target.
when:
  Must include requested_at or completed_at.
confirmed_by:
  Must include evidence_ref, run hash, result candidate, or authenticated Lab decision.
if_ok:
  Must specify post_github_check, post_pr_comment, or update_check_status.
if_doubt:
  Must specify freeze, request_missing_fields, or ask_human.
if_not:
  Must specify do_not_publish, notify_operator, or create_failure_evidence.
status:
  Must not become accepted or closed merely because GitHub was updated. GitHub update is an effect, not truth.
AUX:
  Must include repo, target, commit SHA, result summary, evidence reference, and idempotency key.

Activation behavior:

If complete, the GitHub App publishes the requested check/comment.
The publication result is registered as evidence.

⸻

2.4 activate.worker_run.v1

process_id: activate.worker_run.v1
title: Local Worker Run
status: active
kind: execution
wakes:
  - local_worker

Purpose:

Runs a local Lab worker against an addressable object.

Required fields:

who: required
did: required
this: required
when: required
confirmed_by: required
if_ok: required
if_doubt: required
if_not: required
status: required
AUX.process: required
AUX.worker_id: required
AUX.input_ref: required
AUX.output_contract: required
AUX.evidence_expected: required
AUX.idempotency_key: required
AUX.budget: required

Slot rules:

who:
  Must be an authorized human, agent, scheduler, GitHub App, ACP Agent, or Lab process.
did:
  Must be request_worker_run or request_run.
this:
  Must identify the object to be processed: file, Act, candidate, experiment, repo path, or evidence bundle.
when:
  Must include requested_at. May include scheduled_for.
confirmed_by:
  Must include authorization or a prior record that makes the run eligible.
if_ok:
  Must specify submit_worker_result_candidate or attach_evidence_candidate.
if_doubt:
  Must specify request_missing_fields, freeze, or ask_human.
if_not:
  Must specify cancel, create_failure_evidence, or open_repair_task.
status:
  Must be activatable before the worker starts. Running status is written only after dispatch.
AUX:
  Must include worker_id, input_ref, output_contract, evidence_expected, idempotency_key, and budget.

Activation behavior:

If complete, the Lab dispatches the worker.
The worker must write a run folder and return a result candidate.

⸻

2.5 activate.scheduled_action.v1

process_id: activate.scheduled_action.v1
title: Scheduled Action
status: active
kind: schedule
wakes:
  - scheduler

Purpose:

Schedules a future Lab process without executing it immediately.

Required fields:

who: required
did: required
this: required
when: required
confirmed_by: required
if_ok: required
if_doubt: required
if_not: required
status: required
AUX.process: required
AUX.target_process: required
AUX.scheduled_for: required
AUX.idempotency_key: required

Slot rules:

who:
  Must be authorized to schedule this target process.
did:
  Must be schedule_action or request_scheduled_process.
this:
  Must identify the future process target.
when:
  Must include scheduled_for. May also include registered_at.
confirmed_by:
  Must include human confirmation, authenticated session, or authorized process signature.
if_ok:
  Must specify enqueue_target_process or create_activation_candidate_at_time.
if_doubt:
  Must specify hold_for_confirmation, ask_human, or request_missing_fields.
if_not:
  Must specify cancel_schedule or notify_operator.
status:
  Must be pending until scheduled time, then activatable if still complete.
AUX:
  Must include target_process, scheduled_for, timezone if relevant, and idempotency_key.

Activation behavior:

The scheduler wakes at scheduled_for and re-checks the target process contract.
A scheduled record does not bypass completeness.

⸻

2.6 activate.notification.v1

process_id: activate.notification.v1
title: Send Notification
status: active
kind: external_effect
wakes:
  - notifier

Purpose:

Sends a notification to a human or external channel.

Required fields:

who: required
did: required
this: required
when: required
confirmed_by: required
if_ok: required
if_doubt: required
if_not: required
status: required
AUX.process: required
AUX.recipient: required
AUX.channel: required
AUX.message: required
AUX.reason: required
AUX.idempotency_key: required
AUX.reversibility_class: required

Slot rules:

who:
  Must be a Lab process, authorized human, or agent allowed to request notifications.
did:
  Must be request_notification or send_notification.
this:
  Must identify what the notification concerns.
when:
  Must include requested_at or scheduled_for.
confirmed_by:
  Must include the evidence, process, or human decision that justifies notification.
if_ok:
  Must specify record_notification_sent.
if_doubt:
  Must specify hold_for_confirmation or ask_human.
if_not:
  Must specify do_not_notify, archive_inert, or notify_operator_by_safer_channel.
status:
  Must be activatable before sending.
AUX:
  Must include recipient, channel, message, reason, idempotency_key, and reversibility_class.

Activation behavior:

If complete, the notifier sends the message once.
The send receipt is registered as evidence.

⸻

2.7 activate.evidence_closure.v1

process_id: activate.evidence_closure.v1
title: Evidence Closure
status: active
kind: evidence
wakes:
  - evidence_store

Purpose:

Attaches, verifies, or closes evidence for a run, result, experiment, or external effect.

Required fields:

who: required
did: required
this: required
when: required
confirmed_by: required
if_ok: required
if_doubt: required
if_not: required
status: required
AUX.process: required
AUX.evidence_refs: required
AUX.artifact_hashes: required
AUX.subject_ref: required
AUX.idempotency_key: required

Slot rules:

who:
  Must be the worker, process, human, or agent attaching the evidence.
did:
  Must be attach_evidence, close_evidence, verify_evidence, or submit_result_evidence.
this:
  Must identify the subject being evidenced: run, candidate, experiment, PR, worker result, or notification.
when:
  Must include completed_at or observed_at.
confirmed_by:
  Must include hashes, witness, worker result, test result, or human confirmation.
if_ok:
  Must specify mark_evidence_attached, submit_result_candidate, or close_run.
if_doubt:
  Must specify request_missing_artifacts, freeze, or create_ghost_record.
if_not:
  Must specify create_failure_evidence, mark_evidence_incomplete, or open_repair_task.
status:
  Must not become closed unless evidence requirements are satisfied.
AUX:
  Must include evidence_refs, artifact_hashes, subject_ref, and idempotency_key.

Activation behavior:

If complete, evidence is attached or closed.
The closure itself is registered as a Lab record.

⸻

2.8 activate.research_experiment.v1

process_id: activate.research_experiment.v1
title: Research Experiment Run
status: experimental
kind: research
wakes:
  - local_worker
  - evidence_store

Purpose:

Runs a Lab research experiment, such as EXP-001 Pre-Ghost Detector, with explicit hypothesis, inputs, acceptance criteria, and evidence.

Required fields:

who: required
did: required
this: required
when: required
confirmed_by: required
if_ok: required
if_doubt: required
if_not: required
status: required
AUX.process: required
AUX.experiment_id: required
AUX.hypothesis: required
AUX.inputs: required
AUX.method: required
AUX.acceptance_criteria: required
AUX.evidence_expected: required
AUX.idempotency_key: required

Slot rules:

who:
  Must be an authorized Lab researcher, Research Profile, ACP Agent, scheduler, or approved worker.
did:
  Must be request_research_experiment or run_experiment.
this:
  Must identify the experiment or research front.
when:
  Must include requested_at and may include scheduled_for.
confirmed_by:
  Must include research authorization, human confirmation, or an admitted short-term action.
if_ok:
  Must specify submit_experiment_result_candidate and attach_evidence.
if_doubt:
  Must specify freeze, ask_human, request_missing_fields, or create_ghost_record.
if_not:
  Must specify cancel_experiment, create_failure_evidence, or open_repair_task.
status:
  Must be activatable before execution and running only after dispatch.
AUX:
  Must include experiment_id, hypothesis, inputs, method, acceptance_criteria, evidence_expected, and idempotency_key.

Activation behavior:

If complete, the Lab runs the experiment through the declared worker path.
The experiment must produce a run folder, result candidate, and evidence bundle.

⸻

3. Current Runnable Index

The Lab should maintain a generated index of what can run now.

Example:

current_runnable_processes:
  - process_id: activate.memory_register.v1
    status: active
    available: true
    infra: none
  - process_id: activate.devin_session.v1
    status: active
    available: true
    infra: devin_mcp
  - process_id: activate.github_check.v1
    status: active
    available: false
    infra: github_app
    reason: github_app_not_configured
  - process_id: activate.worker_run.v1
    status: active
    available: false
    infra: local_worker
    reason: worker_runtime_not_started
  - process_id: activate.scheduled_action.v1
    status: active
    available: false
    infra: scheduler
    reason: scheduler_not_started
  - process_id: activate.notification.v1
    status: active
    available: false
    infra: notifier
    reason: notifier_not_configured
  - process_id: activate.evidence_closure.v1
    status: active
    available: true
    infra: evidence_store
  - process_id: activate.research_experiment.v1
    status: experimental
    available: false
    infra: local_worker
    reason: experiment_worker_not_started

⸻

4. Required MCP Tools

The Lab MCP Server should expose the process catalog directly.

lab.list_processes
lab.list_runnable_processes
lab.read_process_contract
lab.check_activation
lab.explain_missing_fields
lab.register_anything
lab.complete_record
lab.submit_candidate

lab.check_activation should return:

{
  "registered": true,
  "processable": false,
  "requested_process": "activate.devin_session.v1",
  "missing_fields": [
    "AUX.target_repo",
    "AUX.acceptance_criteria",
    "AUX.evidence_expected"
  ],
  "next_status": "pending_completion"
}

⸻

5. Root Law

A record may be registered by arrival.

A record may only run by matching a current Lab process contract.

Incomplete records are not rejected. They are remembered.

Complete records wake the Lab.