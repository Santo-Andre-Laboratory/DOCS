# Memory Register — Doc Drift Audit 2026-06-22

who: devin-3debbf74d8274354ab4fb607751edabf
did: register_doc_audit
this: doc-drift-audit-2026-06-22
when: 2026-06-22T17:00:00Z
confirmed_by: devin-session
if_ok: produce_evidence_closure
if_doubt: escalate_to_dan
if_not: register_as_ghost
status: registered

process: activate.memory_register.v1

## Scope

Weekly documentation drift audit of all Meu-Lab documentation
(Santo-Andre-Laboratory/DOCS repo at commit `958b9ec`) against:
- Current process layer (`09_processes/lab/`)
- Terminology transition (`12_TERMINOLOGY_TRANSITION.md`)
- ECOSYSTEM.md status tags vs repo reality
- Cross-repo existence verification

## Method

1. Read `00_STRUCTURE.md`, `12_TERMINOLOGY_TRANSITION.md`, `CORPUS/ECOSYSTEM.md`.
2. Scan all `.md` files (excluding `_archive/`) for stale paths, deprecated references, invented wiring.
3. Cross-reference ECOSYSTEM.md `[built]`/`[partial]`/`[missing]` tags against verifiable repo state.
4. Verify referenced repos, paths, commands, and process contracts exist.
5. Compare with previous audit (2026-06-21, branch `devin/1782083243-doc-drift-audit`, unmerged).

## Findings Summary

| #  | Category | Severity | Finding |
|----|----------|----------|---------|
| D1 | Stale repo reference | high | ECOSYSTEM.md lists "GitHub (CORPUS, ATLAS)" as `[built]` but CORPUS repo is 404; actual org has DOCS, PROJECTIONS, AUTOMATION, lab-bootstrap |
| D2 | Deprecated process listed as active | high | CURRENT_RUNNABLE_PROCESSES.md lists `activate.devin_session.v1` as "Runnable Now" but PROCESS_CATALOG marks it deprecated/superseded by `route_to_devin.v1` |
| D3 | Deprecated table in active doc | high | `13_DEVIN_WEB_LAB_INTEGRATION.md` has 15+ references to `lab_log` as current ledger; canonical ledger is `logline_acts` per `00_STRUCTURE.md` rule 10 |
| D4 | Missing process contract file | medium | `projection-build.v1` referenced 12+ times across active docs but no `projection-build.v1.md` exists in `09_processes/lab/processes/` |
| D5 | Missing process contract file | medium | `external_effect_airlock.v1` referenced in PROCESS_CATALOG as draft but no corresponding file exists |
| D6 | Stale repo/path name | medium | 10+ active docs use "Meu-Lab" as repo name; GitHub repo is `Santo-Andre-Laboratory/DOCS` |
| D7 | Stale local path | medium | `cli/src/main.rs` referenced in HANDOFF.md, 17_LAB_FOUNDERS_GUIDE, 06_CLI_FOUNDERS_GUIDE but CLI source not in this repo |
| D8 | Unverifiable claim | medium | ECOSYSTEM.md claims "Research Profile admitted (c0551d65...)" `[built]` but hash not found in any repo file; no local evidence |
| D9 | Unverifiable claim | medium | ECOSYSTEM.md claims `lab-agent` body exists `[partial]` but no evidence in any accessible repo |
| D10 | Outdated claim | low | ECOSYSTEM.md "13 Acts founding chain admitted `[built]`" — repo has 25 act.json files in `10_research/`, count mismatch |
| D11 | Stale terminology in active docs | low | ECOSYSTEM.md uses "Gate", "Bell" as current concepts; `12_TERMINOLOGY_TRANSITION.md` maps these to "activation boundary" and "wake/signal layer" |
| D12 | Superseded doc still references old patterns | low | `09_processes/lab/examples/composition-by-hash.md` contains absolute macOS paths (`/Users/ubl-ops/Meu-Lab/...`) |

## Comparison with previous audit (2026-06-21)

Previous audit branch `devin/1782083243-doc-drift-audit` was NOT merged.
Findings D2 and D3 were identified in the previous audit and remain open.
Findings D1, D4-D12 are new or expanded from this week's scan.

## Evidence source

All findings based on file existence checks, `grep`/`find` searches, and GitHub
API verification against the DOCS repo at commit `958b9ec` (HEAD of `main`).
Cross-repo verification via GitHub API with GH_PAT token.

## Risks/unknowns

- CORPUS repo 404 status: unclear if renamed, deleted, or permissions changed. Cannot verify from this session.
- Claims about Supabase (`logline_acts` table, migration 0007, passkeys) cannot be verified from this repo alone.
- `lab-agent` body existence cannot be verified without access to the runtime environment.
- Hash `c0551d65...` may exist in Supabase ledger but is not evidenced in any repo file.
