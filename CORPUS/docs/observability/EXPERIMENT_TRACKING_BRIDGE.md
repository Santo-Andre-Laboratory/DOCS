# Experiment Tracking Bridge

Status: bridge policy for MLflow/W&B-like systems.

## Purpose

Use external experiment tracking systems for material metrics and dashboards without turning them into semantic truth.

## Required mapping

| Lab field | MLflow/W&B field |
|---|---|
| experiment_id | experiment name/tag |
| run_id | run ID/name |
| agent_id | tag |
| prompt_hash | tag/param |
| corpus_hash | tag/param/artifact |
| scorecard_hash | tag/param |
| metrics | metrics |
| artifacts | artifacts |
| verifier_result | artifact/tag |
| critic_result | artifact/tag |

## Rule

The external tracker may answer: what ran, with what parameters, producing what metrics/artifacts.

It may not answer: what is institutional truth.

## First implementation

Start with local JSON run records. Add MLflow/W&B only after run folder standard is stable.
