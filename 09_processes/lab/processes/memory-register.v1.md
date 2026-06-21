---
process_id: activate.memory_register.v1
title: Memory Registration
status: active
kind: memory
version: v1
owner: Santo Andre Laboratory
process_class: content
wakes:
  - none
requires_infra:
  - none
composable: true
requires_target_hash: false
idempotency: not_required
evidence_required: false
---

# Memory Registration

## Purpose

Registers material into Lab memory without activating infrastructure.

No infrastructure wakes. The record is stored, searchable, and available for later completion.

## Activation Rule

A record may run this process when:

1. `AUX.process` equals `activate.memory_register.v1` or is absent.
2. `this` is present.
3. `when` includes `registered_at`.
4. `status` is `registered` or `inert`.

If `AUX.process` is absent, the Lab may default to memory registration.

## Machine Contract

```yaml
process_class: content
composable: true
requires_target_hash: false

required_slots:
  who: weak
  did: descriptive
  this: descriptive
  when:
    required_modes:
      - registered_at
  confirmed_by: none
  if_ok: empty
  if_doubt:
    one_of:
      - archive_inert
      - empty
  if_not: empty
  status:
    one_of:
      - registered
      - inert

required_aux: []
optional_aux:
  - source
  - import_metadata
  - raw_payload
  - tags
  - hashes
  - notes
```

## Does Not

- Does not wake any infrastructure.
- Does not require authentication.
- Does not require confirmation.
- Does not produce external effects.
- Does not validate truth claims.
- Does not reject incomplete or vague records.

## Completion Failure Response

If `this` or `when` is missing:

```json
{
  "registered": false,
  "processable": false,
  "requested_process": "activate.memory_register.v1",
  "missing_fields": ["this", "when"],
  "next_status": "pending_completion"
}
```

## Evidence Obligation

```yaml
evidence_required: false
```
