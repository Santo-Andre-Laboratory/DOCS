# Process Catalog

Hyperlinked index of all Lab processes.

Each process declares a `process_class`: `content`, `envelope`, `effect`, `evidence`, or `projection`. See [Content-Addressable Composition](./CONTENT_ADDRESSABLE_COMPOSITION.md) for the class definitions.

## Always Available

Processes that require no external infrastructure.

- [Memory Register](./processes/memory-register.v1.md)
  - `activate.memory_register.v1` | class: `content` | kind: `memory` | wakes: `none`
  - Registers anything into Lab memory without activating infrastructure.

## Active

Processes that are active and can run when their required infrastructure is available.

- [Route to Devin](./processes/route-to-devin.v1.md)
  - `activate.route_to_devin.v1` | class: `envelope` | kind: `external_execution_route` | wakes: `devin_mcp`
  - Routes a complete Lab content record to Devin for execution. Devin is the route, not the content.

- [Evidence Closure](./processes/evidence-closure.v1.md)
  - `activate.evidence_closure.v1` | class: `evidence` | kind: `evidence` | wakes: `evidence_store`
  - Attaches, verifies, or closes evidence for a run, result, or experiment.

## Active but Infra-Dependent

Processes that are active in catalog but require specific infrastructure that may not be configured or running.

- [GitHub Check](./processes/github-check.v1.md)
  - `activate.github_check.v1` | class: `effect` | kind: `external_effect` | wakes: `github_app`
  - Publishes Lab results back to GitHub as checks or comments.

- [Worker Run](./processes/worker-run.v1.md)
  - `activate.worker_run.v1` | class: `content` | kind: `execution` | wakes: `local_worker`
  - Runs a local Lab worker against an addressable object.

- [Schedule Target](./processes/schedule-target.v1.md)
  - `activate.schedule_target.v1` | class: `envelope` | kind: `schedule` | wakes: `scheduler`
  - Temporal envelope: schedules a future Lab process by citing its content hash without executing it immediately.

- [Notification](./processes/notification.v1.md)
  - `activate.notification.v1` | class: `effect` | kind: `notification` | wakes: `notifier`
  - Sends a notification to a human or external channel.

## Experimental

Processes under validation. May change or be removed.

- [Research Experiment](./processes/research-experiment.v1.md)
  - `activate.research_experiment.v1` | class: `content` | kind: `research` | wakes: `local_worker`, `evidence_store`
  - Runs a Lab research experiment with hypothesis, inputs, and acceptance criteria.

## Draft

Processes that exist in design but are not yet implemented or activated.

- `projection-build.v1` | class: `projection` | kind: `projection`
  - Builds a read model or view from registered Lab memory. Rebuildable from source records.

- `external-effect-airlock.v1` | class: `effect` | kind: `external_effect`
  - Generic airlock for crossing into external systems with reversibility class and blast radius controls.

## Deprecated

Old process versions kept for audit. Do not activate new records against these.

- [Devin Session (legacy)](./processes/devin-session.v1.md)
  - `activate.devin_session.v1` | class: `content` | kind: `external_execution`
  - Superseded by `activate.route_to_devin.v1`. Kept for audit only.
