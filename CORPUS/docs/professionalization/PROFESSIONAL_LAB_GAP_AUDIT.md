# Professional Lab Gap Audit

Status: operational audit for missing documentation and platform setup.

## Finding

The existing Santo Andre package has the core research method: Research Profile, Milestones, Short-Term Actions, Experiment Cards, Run Folders, Verifier, Critic, Daily Brief, Dan Decision, and Lab Admission.

What was still too thin for a professional AI code laboratory:

| Area | Existing coverage | Missing professional layer | Decision |
|---|---|---|---|
| Research method | strong | lab quality manual and SOP index | add |
| Experiments | strong internal chain | standardized run metadata, observability and external experiment tracking bridge | add |
| Data/corpus | partial | Data Management Plan, corpus lineage, retention, poisoning controls | add |
| Models/agents | partial | model evaluation, prompt/grammar registry, model cards, agent scorecards | add |
| Devin | partial | Web setup, Desktop/VS Code profile, Skills, Playbooks, Schedules, MCP, extension policy | add |
| IDE | missing | workspace settings, extension recommendations, tasks, devcontainer | add |
| Supply chain | external registration pack only | daily engineering rules: SBOM, provenance, attestations, release evidence | add |
| Security | scattered | secrets, permissions, extension trust, MCP trust, data redaction | add |
| Observability | weak | OpenTelemetry-style traces/metrics/logs, run IDs, correlation IDs | add |
| Incidents | weak | runbooks and postmortem templates | add |
| Onboarding | weak | operator/developer onboarding and training checklist | add |
| Documentation control | strong philosophy | explicit doc lifecycle and stale/superseded policy | add |

## Rule

Professional lab tooling is allowed only as supporting machinery. It makes work easier to run, inspect, reproduce and publish. It must not become semantic authority.

## Standards used as external references

- Reproducible research / project design: The Turing Way.
- FAIR data principles: GO FAIR / FAIR guidance.
- Open science practice: NASA Open Science materials.
- Experiment/run tracking: MLflow, W&B where useful.
- Data versioning: DVC/lakeFS style principles, without turning them into ledger authority.
- Lineage: OpenLineage and W3C-style provenance where useful.
- Observability: OpenTelemetry traces, metrics and logs.
- Supply chain: SLSA provenance, in-toto attestations, SBOMs and signatures.
- Editor/customization: VS Code settings, devcontainers, agent plugins, MCP.
- Devin: AGENTS.md, Skills, Playbooks, Schedules, Automations, Blueprints, MCP, ACP, Desktop extension workflow.

## Non-goals

- no ISO certification claim;
- no NIST compliance claim;
- no FAIR compliance claim;
- no automatic publication;
- no automatic policy admission;
- no automatic external scheduling;
- no secret storage in docs;
- no extension auto-install without human review.
