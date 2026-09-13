# Lab Doc Drift Audit — 2026-09-13

Process contract targeted: `activate.memory_register.v1` (one `doc-audit` content record per drift) and
`activate.evidence_closure.v1` (one closure over the set).

**This run folder is operational evidence, not the ledger.** Nothing here is admitted truth.

## Verified state vs planned state

| | |
|---|---|
| Verified | 9 drift findings, each backed by a file:line and a command in `logs/commands.md`. 10 candidate receipts pass `verify-receipt.mjs` (canon `logline.receipt.v0`, JCS + SHA-256). |
| NOT done | Registration in `public.logline_acts`. Supabase project `ipfbjwhnhgbxoynqmfxz` reported `INACTIVE`; the MCP server is read-only; `lab` CLI is not available in this repo/box. |
| Planned | Restore project, then `lab` CLI registers `candidate_acts/*.act.json`. Evidence-closure moves from `pending_completion` to `activatable` only after an authenticated principal confirms. |

## Findings (all candidates)

| ID | Severity | Type | Where | Drift |
|---|---|---|---|---|
| DRIFT-001 | high | removed process referenced | `09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:17` | Deprecated `activate.devin_session.v1` listed "Runnable Now"; active `route_to_devin.v1` missing. "Generated" but no generator in repo. |
| DRIFT-002 | high | removed process referenced | `09_processes/lab/examples/research-experiment.route-to-devin.md:63,70`; `examples/composition-by-hash.md:262` | Gold examples still use `activate.devin_session.v1` and describe route-to-devin as future. |
| DRIFT-003 | medium | claim without evidence | `00_STRUCTURE.md:3,10-25`; `12_TERMINOLOGY_TRANSITION.md:14` | "309 arquivos, sem lixo" → 313 files incl. `test_hello.txt`; `17_LAB_FOUNDERS_GUIDE.md`, `HANDOFF.md` unmapped; "root docs 00–11" vs 00–17. |
| DRIFT-004 | medium | stale state | `13_DEVIN_WEB_LAB_INTEGRATION.md:43,301` | "19 notes, mostly ActGraph-era, needs rewrite" — 24 notes exist, 16 are the Lab-era set the doc proposes. |
| DRIFT-005 | medium | stale terminology | `01_UNIVERSAL_INBOX_V1.md`, `02_UNIVERSAL_INBOX_V2.md`, `13_…:350-351` | `lab_log` named as the ledger; it is legacy/dropped per `00_STRUCTURE.md` rule 10 and the migration. Not marked legacy. |
| DRIFT-006 | medium | invented wiring | `06_CLI_FOUNDERS_GUIDE.md:114`; `15_LAB_CLOCK.md:216-223,264`; `HANDOFF.md` | `cli/src/main.rs`, `crates/lab-clock/*`, `CORPUS/configs/launchd/*` cited; none exist here. "Proven running on lab-256": no evidence in repo. 15 is internally inconsistent about file layout. |
| DRIFT-007 | medium | invented wiring | `13_…:251-253`; `14_LAB_ACP_AGENT_PLAN.md:185,197` | Automations target `Santo-Andre-Laboratory/Meu-Lab`, which does not resolve; repo is published as `DOCS`. |
| DRIFT-008 | low | ActGraph-era term | `10_research/fronts/*/profile.md:29` (10 files); `CARD_LENS.md`; `16_…:177`; `04`, `05`; `CORPUS/.devin/rules/canon-boundary.md` | "Gate" as admission authority in active docs; terminology doc maps Gate → activation boundary. |
| DRIFT-009 | high | claim without evidence | `00_STRUCTURE.md:138`; `CURRENT_RUNNABLE_PROCESSES.md:15-19` | Single ledger project is INACTIVE; "Runnable Now" infra claims not currently true. |

Ghost (unresolved doubt): DRIFT-006/007 may be resolved by code/repos outside this repository. No evidence either way was found; not asserted as false.

## Artifacts

- `candidate_acts/memory-register.doc-audit.00N.*.act.json` — 9 content records, `status: registered`.
- `candidate_acts/evidence-closure.doc-drift-audit-001.act.json` — `status: pending_completion` (see `pending_reasons`).
- `output/findings_index.json` — id → file → severity.
- `logs/commands.md` — every command and its result.
- `tools/gen_candidates.py` — regenerates the memory-register candidates (hashes via conformance verifier).

## Not fixed on purpose

Per playbook ("Do not fix docs silently. Register the finding first."), no doctrine file was edited.

## Next action

1. Restore Supabase project `ipfbjwhnhgbxoynqmfxz`; register the 10 candidates via `lab` CLI.
2. Human review of DRIFT-001/002/009 (high) → open repair tasks per file.
3. Regenerate or hand-correct `CURRENT_RUNNABLE_PROCESSES.md`; decide the generator's home.
