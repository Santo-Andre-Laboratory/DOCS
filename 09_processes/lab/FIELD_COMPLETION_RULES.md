# Field Completion Rules

This document defines what counts as strong versus weak field completion. Each process contract references these levels rather than repeating explanations.

## Slot: `who`

| Level | Meaning |
|-------|---------|
| `who.weak` | Any identifier, known, unknown, anonymous, imported, or system-derived. |
| `who.authenticated` | The actor has been verified through an authenticated session, passport, or installation token. |
| `who.signed` | The actor has provided a cryptographic or human signature. |
| `who.authorized` | The actor has explicit authorization for this specific process. |

## Slot: `did`

| Level | Meaning |
|-------|---------|
| `did.descriptive` | Any verb that describes the action. No process binding required. |
| `did.compatible` | The verb is compatible with `AUX.process`. |
| `did.canonical` | The verb is one of the canonical values accepted by the process contract. |

## Slot: `this`

| Level | Meaning |
|-------|---------|
| `this.descriptive` | A description of the target object. May require guessing. |
| `this.addressable` | A concrete pointer: file path, repo ref, issue ref, PR ref, run ID, evidence bundle hash, or experiment ID. |
| `this.canonical` | A canonical hash or UUID that resolves without ambiguity. |

## Slot: `when`

| Level | Meaning |
|-------|---------|
| `when.registered_at` | The record states when it was registered. |
| `when.happened_at` | The record states when the described event occurred. |
| `when.scheduled_for` | The record states a future time for activation. |
| `when.deadline` | The record includes a hard deadline. |

## Slot: `confirmed_by`

| Level | Meaning |
|-------|---------|
| `confirmed_by.none` | No confirmation required or provided. |
| `confirmed_by.human_confirmation` | A human has explicitly confirmed. |
| `confirmed_by.signature` | A cryptographic or session signature is present. |
| `confirmed_by.evidence_hash` | A prior evidence bundle hash supports this record. |
| `confirmed_by.github_webhook_signature` | GitHub webhook signature verified. |

## Slot: `if_ok`

| Level | Meaning |
|-------|---------|
| `if_ok.empty` | No success continuation is specified. |
| `if_ok.named` | A named consequence is specified. |
| `if_ok.compatible` | The named consequence is compatible with the process kind. |

## Slot: `if_doubt`

| Level | Meaning |
|-------|---------|
| `if_doubt.empty` | No uncertainty path is specified. |
| `if_doubt.named` | A named uncertainty handler is specified. |
| `if_doubt.compatible` | The handler is compatible with the process kind. |

## Slot: `if_not`

| Level | Meaning |
|-------|---------|
| `if_not.empty` | No failure path is specified. |
| `if_not.named` | A named failure handler is specified. |
| `if_not.compatible` | The handler is compatible with the process kind. |

## Slot: `status`

| Level | Meaning |
|-------|---------|
| `status.registered` | The record is in memory but not yet evaluated. |
| `status.inert` | The record is known to be incomplete or incompatible. |
| `status.pending_completion` | The record awaits missing fields. |
| `status.activatable` | The record is complete and infrastructure is ready. |
| `status.processing` | The record has triggered a process. |
| `status.closed` | The record has reached terminal state. |
