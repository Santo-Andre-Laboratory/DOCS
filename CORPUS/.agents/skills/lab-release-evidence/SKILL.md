---
name: lab-release-evidence
description: Prepare release evidence and provenance bundle.
---

# Lab Release Evidence

## Mission

Package build/test/provenance evidence before release.

## Lab Process Binding

- process: `activate.evidence_closure.v1`
- process_class: `evidence`
- required_aux:
  - `subject_ref`
  - `evidence_refs`
  - `artifact_hashes`
  - `idempotency_key`
- composable: true

When this skill runs, it should produce a record that satisfies the `evidence-closure.v1` Machine Contract.

## Procedure

1. Inspect current repo state.
2. Identify source docs and evidence.
3. Do the smallest useful work.
4. Produce a result with evidence, unknowns, and next action.
5. Do not claim semantic truth. If consequence is required, prepare a candidate Act.

## Required output

- Work summary;
- files changed or inspected;
- commands run and results;
- evidence used;
- risks/unknowns;
- candidate Act path if created.

## Forbidden

- no fake green;
- no invented wiring;
- no hidden authority;
- no secrets;
- no direct admission.
