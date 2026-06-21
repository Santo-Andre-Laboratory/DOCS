# Memory Register — Doc Drift Audit 2026-06-21

who: devin-ca8ad2d3b46e407080fbc9425757c2ac
did: register_doc_audit
this: doc-drift-audit-2026-06-21
when: 2026-06-21T23:00:00Z
confirmed_by: devin-session
if_ok: produce_evidence_closure
if_doubt: escalate_to_dan
if_not: register_as_ghost
status: registered

process: activate.memory_register.v1

## Scope

Full scan of all Meu-Lab documentation (Santo-Andre-Laboratory/DOCS) against
current process layer (`09_processes/lab/`) and terminology transition
(`12_TERMINOLOGY_TRANSITION.md`).

## Method

1. Read `00_STRUCTURE.md`, `12_TERMINOLOGY_TRANSITION.md`, `09_processes/lab/PROCESS_CATALOG.md`.
2. Grep all `.md` files (excluding `_archive/`) for ActGraph-era terms.
3. Grep for deprecated process references (`devin_session.v1`).
4. Grep for deprecated table references (`lab_log`).
5. Grep for "Gate" used as current concept rather than historical reference.
6. Grep for "Bell" / "Antenna" used as current concept.
7. Check for claims without evidence.
8. Check for invented wiring.

## Findings Summary

| # | Category | Severity | Count |
|---|----------|----------|-------|
| D1 | ActGraph-era term in active doc | medium | 4 files |
| D2 | Deprecated `devin_session.v1` listed as active/runnable | high | 1 file |
| D3 | Deprecated `lab_log` table referenced as current ledger | high | 5 files |
| D4 | "Gate" used as current concept in CORPUS active docs | medium | 14+ files |
| D5 | "Bell" used as current concept in CORPUS active doc | low | 1 file |
| D6 | Example uses deprecated process in AUX | medium | 2 files |
| D7 | `lab_log` section heading contradicts its own deprecation note | high | 1 file |
| D8 | Research front profiles use "Gate" (deprecated term) | low | 10 files |
| D9 | Claims without evidence (status tags in ECOSYSTEM.md) | medium | 1 file |

## Evidence source

All findings are based on `rg` (ripgrep) search results against the repo at
commit `958b9ec` (HEAD of `main`).
