---
name: lab-run-experiment
description: Run a structured Santo Andre experiment.
---

# Lab Run Experiment

## Mission

Turn an experiment card into a run folder and evidence.

## Lab Process Binding

- process: `activate.research_experiment.v1`
- process_class: `content`
- required_aux:
  - `experiment_id`
  - `hypothesis`
  - `method`
  - `inputs`
  - `acceptance_criteria`
  - `evidence_expected`
- evidence_process: `activate.evidence_closure.v1`
- composable: true

When this skill runs, it should produce a record that satisfies the `research-experiment.v1` Machine Contract.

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
