# Doc Drift Audit — 2026-09-06

Process: `activate.memory_register.v1` (doc-audit requests) → `activate.evidence_closure.v1` (closure).
Auditor: Devin session `43ee7fc9c8ac4d018d38bff2d2f5b294` (route, not authority).
Repo audited: `Santo-Andre-Laboratory/DOCS` @ `958b9ec` (the only repo matching the Meu-Lab structure; no repo named `Meu-Lab` is visible to this session).

Nothing in this audit is fixed silently. Each finding is a `memory-register` request (`DA-*.receipt.json`). Confirmed findings have an `evidence-closure` record (`EC-*.receipt.json`). All receipts are `logline.receipt.v0`, hashes filled and verified with `external/LogLine-Foundation/conformance/tools/verify-receipt.mjs`.

## Ledger status (verified)

- Supabase project `ipfbjwhnhgbxoynqmfxz` reports `status: INACTIVE` (via Supabase Management API, 2026-09-06 23:xx UTC). SQL against it times out.
- Consequence: none of these receipts could be written to `public.logline_acts`. They are **candidate files**, not ledger records. AUX `ledger_write: not_performed` on every receipt. The `lab` CLI is not present on this box, and the `lab_log` drop migration status cannot be verified.

## Findings

| ID | Severity | Class | Finding | Evidence | Status |
|---|---|---|---|---|---|
| DA-01 | high | stale ledger name | Active docs name `public.lab_log` as the single ledger, contradicting `00_STRUCTURE.md` rule 10 and `06_CLI_FOUNDERS_GUIDE.md`. | `13_DEVIN_WEB_LAB_INTEGRATION.md:10,16,21,62,348-357,383`; `03_UNIVERSAL_INBOX_V3.md:7,68-69,98,144,224,231`; `04_DYNAMIC_PROJECTIONS.md:7`; `05_ATTENTION_FIELD.md:7`; `01_UNIVERSAL_INBOX_V1.md:75-223`; `02_UNIVERSAL_INBOX_V2.md:79-232`. `13` contradicts itself (§1 vs §2.5 body). | confirmed |
| DA-02 | high | removed process listed as runnable | `CURRENT_RUNNABLE_PROCESSES.md` lists `activate.devin_session.v1` as active/runnable and omits `activate.route_to_devin.v1`; `PROCESS_CATALOG.md` marks `devin_session` deprecated. | `09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:17` vs `PROCESS_CATALOG.md:65-71` | confirmed |
| DA-03 | medium | fake generation claim | `CURRENT_RUNNABLE_PROCESSES.md` says "Generated snapshot … Do not edit manually", but no generator exists in the repo; snapshot dated 2026-06-21T17:00:00Z. | `rg` for generator: none; file header lines 3-8 | confirmed |
| DA-04 | medium | ActGraph-era terms in active docs | "Gate"/"gate admits" used as current mechanism (not historical) in non-archived docs. | `10_FORMAL_FOUNDATIONS_OF_LOGLINE.md:198,468-469,1083`; `04_DYNAMIC_PROJECTIONS.md:129-170`; `05_ATTENTION_FIELD.md:152,687`; `16_LAB_PRODUCTION_RUNBOOK.md:177`; `10_research/fronts/human-ai-relay-as-actstream/CARD_LENS.md:4,22,35,41,44` | confirmed (12_TERMINOLOGY allows ActGraph only for historical refs; `15_LAB_CLOCK.md` refs are historical and NOT flagged) |
| DA-05 | medium | structure map drift | `00_STRUCTURE.md`: "309 arquivos úteis" (actual 313 incl. `external/`, 253 excl.); omits `17_LAB_FOUNDERS_GUIDE.md`, `HANDOFF.md`, `.devin/`, `test_hello.txt`; header says Belief Layer (00–08, 11) yet lists 12–16. `12_TERMINOLOGY_TRANSITION.md:14` says root docs are `00–11` (now 00–17). `test_hello.txt` ("hello") contradicts "Sem lixo". | `find` counts; `ls` root | confirmed |
| DA-06 | medium | unverifiable implementation claims | `HANDOFF.md` and `15_LAB_CLOCK.md:262-274` claim clock/executor/budget/MCP server are "Implemented in `cli/src/main.rs`". No `cli/` directory in this repo; no CLI binary on this box. Claim cannot be evidenced from the repo. | `ls cli` → not found | ghost (no evidence, not disproved) |
| DA-07 | medium | invented/unevidenced wiring | `13_DEVIN_WEB_LAB_INTEGRATION.md:346-357` presents MCP tools (`lab.check_activation`, `lab.register_anything`, …) wired to `lab_log`; `09_processes/lab/MCP_TOOLS.md` calls them a design draft; `HANDOFF.md:32-36` lists a different implemented set (`lab.read`, `lab.tail`, …). `evidence_store` is declared as infra by `evidence-closure.v1`/`research-experiment.v1` but is defined nowhere. | line refs | confirmed (contradiction); `evidence_store` = ghost |
| DA-08 | low | stale external-state claims | `13_DEVIN_WEB_LAB_INTEGRATION.md:43,301`: "19 notes currently exist, mostly ActGraph-era". Observed 2026-09-06: 24 notes, 16 Lab-era. `13:8` "17 legacy playbooks" — not verifiable (playbook API returned 403 to this session). | `list_knowledge_notes` output | partially confirmed |
| DA-09 | high | secret in repo | `.devin/config.local.json` is committed and contains a bearer token for `mcp.devin.ai`. Violates Security & Trust rule 1. Not covered by `.gitignore`. Token value intentionally not reproduced here. | `git ls-files .devin` | confirmed — recommend revoke + purge |
| DA-10 | high | ledger unavailable | Docs present `ipfbjwhnhgbxoynqmfxz` as the live single ledger; project is `INACTIVE`. Also, `migrations/README.md` marks the `lab_log` drop as Pending — unverifiable while paused. | Supabase Management API `get_project` | confirmed (state), migration = ghost |

## Not flagged (checked, acceptable)

- `15_LAB_CLOCK.md` ActGraph mentions: historical lineage, permitted by `12_TERMINOLOGY_TRANSITION.md`.
- `_archive/`, `external/`, `CORPUS/` excluded per `00_STRUCTURE.md` rules 7–9.
- `09_processes/lab/examples/devin-session.*.md`: examples of a deprecated contract, kept for audit — consistent with catalog.

## Proposed next actions (not executed)

1. Revoke the token in `.devin/config.local.json`; remove file from history; add `.devin/*.local.json` to `.gitignore`.
2. Decide: restore Supabase project, then write these receipts with `lab` CLI.
3. Regenerate or hand-fix `CURRENT_RUNNABLE_PROCESSES.md`; either commit the generator or drop the "generated" claim.
4. Sweep `lab_log` → `logline_acts` in 01–05 and 13 (or mark 01–05 as legacy with an explicit banner).
5. Update `00_STRUCTURE.md` and `12_TERMINOLOGY_TRANSITION.md:14` for docs 14–17, `HANDOFF.md`.
6. Either vendor/point to the `lab` CLI source or mark `15`/`HANDOFF` implementation status as "claimed, not evidenced in this repo".
