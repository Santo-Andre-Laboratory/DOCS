# AGENTS.md - Santo Andre Laboratory

## First rule

Do not treat documentation, reports, UI, Devin output, model output or run folders as semantic truth. Only admitted LogLine Acts create durable institutional consequence.

## Before coding

1. Read this file.
2. Inspect git status.
3. Read the relevant docs under `docs/`.
4. Identify whether the task is documentation, experiment, code, audit, release or incident.
5. If ambiguous, produce a plan and risk note before edits.

## Required commands

Run only commands that exist in the repo. Do not claim commands passed unless they were actually run.

Preferred checks when available:

```bash
cargo check --workspace
cargo test --workspace
cargo clippy --workspace --all-targets
npm run check
npm run build
python -m pytest
make conformance
```

## Lab-specific behavior

- For research work, create/update experiment card and run folder material.
- For claims, include evidence and unknowns.
- For missing evidence, produce a Ghost candidate or explicitly say no evidence.
- For docs, separate verified state from planned state.
- For code, include rollback and verification.
- For external publication, use the international registration docs.

## Forbidden

- no fake green;
- no invented wiring;
- no hidden source of truth;
- no direct semantic consequence outside Lab;
- no secrets in docs or prompts;
- no auto-merge/publish/admit;
- no extending permissions without explicit review.
