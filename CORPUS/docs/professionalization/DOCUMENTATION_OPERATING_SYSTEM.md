# Documentation Operating System

Status: documentation control policy.

## Objective

Make documentation safer, more useful and less likely to become theater.

## Documentation classes

| Class | Purpose | Required fields |
|---|---|---|
| Guide | help a person perform a task | purpose, prerequisites, commands, expected output, failures, rollback, evidence |
| Manual | explain a system | what it is, what it is not, concepts, files/routes, operation, limits |
| Rule | set a boundary | rule, reason, scope, allowed, forbidden, negative cases, verification |
| SOP | repeated procedure | trigger, owner, steps, artifacts, check, rollback |
| Runbook | incident/maintenance response | symptom, do-not-do, causes, checks, safe fix, verification |
| Reference | stable inventory | tables, fields, source, last verified |
| ADR | architectural decision | context, decision, alternatives, consequences, status |
| Experiment protocol | research run design | question, hypothesis, method, evidence, scorecard, stop rule |

## Doc lifecycle

```text
draft -> reviewed -> active -> superseded -> archived
```

## Required front matter

```yaml
status: draft|reviewed|active|superseded|archived
owner: dan|chief-of-staff|agent-role
last_verified: YYYY-MM-DD
source_refs: []
evidence: []
not_authority: true
```

## Stale rule

A doc is stale if any of the following is true:

- it claims a command works but no run evidence exists;
- it mentions a service that no longer has a health check;
- it points to a path that no longer exists;
- it names a canon/rule without hash or active pointer;
- it says live/verified/connected without evidence.

## Replacement rule

Do not silently edit a document that has semantic consequence. Supersede it with a new doc pointer and candidate Act.
