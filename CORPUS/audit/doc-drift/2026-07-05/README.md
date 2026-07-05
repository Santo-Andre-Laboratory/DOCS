# Run Folder — Doc Drift Audit — 2026-07-05

Operational evidence, **not** the ledger (see `CORPUS/run_folder_standard/RUN_FOLDER_STANDARD.md`).

- Program: `!lab_doc_drift_audit`
- Skills: `lab-read-first`, `lab-doc-audit`
- Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ec`
- Producer: Devin session — candidate/material, not admitted truth.

## Contents

- `DRIFT_REPORT.md` — full findings, evidence, unknowns, next action.
- `manifest.json` — evidence file hashes + admission refs (all `pending`).
- `candidate_acts/` — proposed semantic material (not admitted):
  - `memory-register.DRIFT-001..004.candidate.act.json` — one doc-audit finding each.
  - `memory-register.DRIFT-005.ghost.candidate.act.json` — Ghost (unverified claim).
  - `evidence-closure.DRIFT-001..004.candidate.act.json` — evidence for confirmed drift.

## Status

Findings are **registered as candidates**. No docs were edited; nothing was admitted to the
`logline_acts` ledger. Admission requires the `lab` CLI + an authenticated Lab authority.
