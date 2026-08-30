# DRIFT-AUDIT-001 — Lab Doc Drift Audit

Run folder is operational evidence. It is not the ledger. Nothing here is admitted truth.

- **Subject**: `Santo-Andre-Laboratory/DOCS` at revision `958b9ec`
- **Route**: Devin session `438dd9395b074b12afe5c10ab46be247` (execution route, not semantic authority)
- **Target process per finding**: `activate.memory_register.v1` (class `content`, kind `memory`, no infra)
- **Closure process**: `activate.evidence_closure.v1` (class `evidence`, requires evidence store)
- **Ledger target**: `public.logline_acts` in Supabase project `ipfbjwhnhgbxoynqmfxz`
- **Ledger state**: `unwritten` — project is `INACTIVE`, `execute_sql` times out (`logs/supabase_project_status.txt`)

## Question / method / stop rule

- Question: where does the documentation layer diverge from the current process layer (`09_processes/lab/`) and from observable repository state?
- Method: read `00_STRUCTURE.md`, `12_TERMINOLOGY_TRANSITION.md`, `09_processes/lab/PROCESS_CATALOG.md` and the two target contracts; compare active docs against them; check every claimed path and count against the working tree; probe the ledger.
- Evidence plan: file:line anchors for every finding, plus command logs in `logs/`.
- Stop rule: stop at registration. No documentation under audit was modified.

## Findings (13 candidates, all `status: pending_completion`)

| ID | Severity | Class | Subject |
|---|---|---|---|
| DRIFT-001 | high | stale_doc | `13_DEVIN_WEB_LAB_INTEGRATION.md` declares `public.lab_log` as the single ledger |
| DRIFT-002 | high | stale_doc | `CURRENT_RUNNABLE_PROCESSES.md` lists deprecated `activate.devin_session.v1` as runnable |
| DRIFT-003 | medium | stale_doc | active examples describe the `route-to-devin` rename as still future |
| DRIFT-004 | medium | stale_doc | doc claims 19 mostly ActGraph-era knowledge notes; listing shows the Lab-era set |
| DRIFT-005 | high | invented_wiring | `15_LAB_CLOCK.md` / `HANDOFF.md` cite `crates/`, `cli/src/main.rs`, `CORPUS/configs/launchd` — none exist |
| DRIFT-006 | medium | claim_without_evidence | contradictory CLI line counts, "proven running on lab-256" with no artifact |
| DRIFT-007 | medium | stale_doc | `00_STRUCTURE.md` claims 309 files and omits several root entries; 313 tracked |
| DRIFT-008 | low | stale_doc | `12_TERMINOLOGY_TRANSITION.md` points doctrine at root docs 00–11, not `09_processes/lab/` |
| DRIFT-009 | low | claim_without_evidence | catalog lists draft processes with no contract files |
| DRIFT-010 | high | actgraph_term_in_active_doc | always-on rule files assert Gate as current admission authority |
| DRIFT-011 | medium | stale_doc | `when` slot shape conflict: structured modes in contracts vs flat string in canon schema |
| DRIFT-012 | critical | security | `.devin/config.local.json` with a live-looking bearer token is tracked in git |
| GHOST-001 | high | ghost | clock/executor/runbook operational claims are unverifiable from this repository |

`GHOST-001` preserves uncertainty rather than asserting the claims are false.

## Layout

```text
candidate_acts/   13 memory-register candidates (logline.receipt.v0, jcs-rfc8785 + sha256)
admission/        evidence-closure candidate covering the 12 evidence-backed findings
logs/             path checks, file inventory, knowledge listing, ledger probe, tracked-config check
trace/            local execution trace (not ledger)
gen_candidates.py / gen_closure.py   deterministic regenerators
```

## Verification actually run

```bash
node external/LogLine-Foundation/conformance/tools/verify-receipt.mjs <file>
# 13/13 candidate acts: receipt OK
# evidence-closure candidate: receipt OK
```

Hashes are self-consistent under JCS RFC 8785 + SHA-256. That is all the verifier proves.

## Unresolved

- No ledger write happened. Registration is pending until project `ipfbjwhnhgbxoynqmfxz` is resumed.
- No Lab evidence store is provisioned, so the closure stays `pending_completion` with `if_doubt: request_missing_artifacts`.
- Runtime claims (clock daemon, executor, `lab-256`) cannot be confirmed or refuted from this repository.
- Secrets are redacted in all logs; the credential value appears in no artifact here.
