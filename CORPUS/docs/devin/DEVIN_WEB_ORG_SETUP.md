# Devin Web Organization Setup

Status: web setup checklist.

## Objectives

Configure Devin Web as a professional research staff platform.

## Required setup

### 1. Organization and repositories

- connect GitHub organization/repositories;
- index repositories;
- define which repos are active vs archived;
- record repo purpose in Knowledge.

### 2. Service user

Create a service user only for schedules/API workflows.

Required properties:

- named `santo-andre-lab-service` or equivalent;
- least privileges needed for schedules/playbooks/sessions;
- API key stored in secret manager, not docs;
- rotation policy;
- budget scope.

### 3. Knowledge library

Create Knowledge entries:

- Lab Constitution and Canon Boundary;
- Santo Andre Research Method;
- No Fake Green / Documentation Honesty;
- Devin Boundary: output is material, not truth;
- Research Run Folder Standard;
- Verification/Critic/Daily Brief procedure;
- Security and data handling rules.

### 4. Playbooks

Create Team playbooks from `devin/playbooks/`:

- `!lab-morning-brief`;
- `!lab-run-experiment`;
- `!lab-verify-and-criticize`;
- `!lab-doc-audit`;
- `!lab-ui-lineage`;
- `!lab-release-evidence`;
- `!lab-incident-postmortem`.

### 5. Schedules

Create schedules only after the corresponding playbook works manually.

Recommended first schedules:

- Daily Morning Brief;
- Weekly Documentation Drift Audit;
- Weekly Dependency/Security Audit;
- Weekly UI Lineage Audit;
- Monthly Research Object Packaging.

### 6. Automations

Start with low-risk triggers only:

- CI failure -> investigate and propose report;
- PR opened -> run verification playbook;
- docs changed -> stale-doc check;
- release tag -> release evidence bundle.

Do not auto-merge. Do not auto-publish. Do not auto-admit Acts.

## Evidence expected

After setup, export or record:

- list of active playbooks;
- list of schedules;
- service user ID, without key;
- repositories indexed;
- Knowledge entries present;
- first successful manual run for each playbook.
