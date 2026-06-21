# Devin Skills, Playbooks, Automations and Schedules

Status: Devin operational catalog.

## Skills

Skills live in `.agents/skills/<skill-name>/SKILL.md` and encode procedures Devin should follow consistently.

Initial Skills:

| Skill | Purpose |
|---|---|
| `lab-read-first` | load Lab law and current repo state before action |
| `lab-run-experiment` | create and run a structured experiment |
| `lab-verify-run` | run verifier and record evidence |
| `lab-critic` | attack unsupported claims and scope drift |
| `lab-doc-audit` | audit docs for fake green, stale paths, invented wiring |
| `lab-ui-lineage` | compare UI copies/screens/routes |
| `lab-release-evidence` | prepare release evidence bundle |
| `lab-incident-postmortem` | produce incident timeline/action items |

## Playbooks

Playbooks are human-invoked or scheduled workflows. They should call Skills by instruction, not hide policy.

Initial playbooks:

- `!lab-morning-brief`
- `!lab-run-experiment`
- `!lab-verify-and-criticize`
- `!lab-doc-audit`
- `!lab-ui-lineage`
- `!lab-release-evidence`
- `!lab-incident-postmortem`
- `!lab-weekly-research-synthesis`

## Schedules

Schedules should be created only after a manual playbook run succeeds.

No schedule may:

- auto-merge;
- auto-publish;
- auto-admit;
- expose secrets;
- run outside a budget/scope;
- skip the brief/decision path.

## Automations

Automation triggers should produce work material, reports or candidate Acts. They must not produce final semantic consequence.
