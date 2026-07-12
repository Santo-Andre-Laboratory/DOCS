# Memory Register — Doc Drift Audit 2026-07-12

who: devin-f4af028f3bbf489685eec32114840045
did: register_doc_audit
this: doc-drift-audit-2026-07-12
when: 2026-07-12T23:00:00Z
confirmed_by: devin-session
if_ok: produce_evidence_closure
if_doubt: escalate_to_dan
if_not: register_as_ghost
status: registered

process: activate.memory_register.v1

## Scope

Documentation drift audit of the Meu-Lab documentation
(`Santo-Andre-Laboratory/DOCS` repo at commit `958b9ec`, HEAD of `main`) against:

- Current process layer (`09_processes/lab/`).
- Terminology transition (`12_TERMINOLOGY_TRANSITION.md`).
- Structure doctrine (`00_STRUCTURE.md`).
- `CORPUS/ECOSYSTEM.md` status tags vs verifiable repo/infra reality.
- Cross-repo and live-surface existence checks.

## Method

1. Ran `!lab_read_first`: read `AGENTS.md`, `.devin/rules/*`, `00_STRUCTURE.md`,
   `12_TERMINOLOGY_TRANSITION.md`, `09_processes/lab/PROCESS_CATALOG.md`,
   `REGISTER_DOCTRINE.md`, the `memory-register.v1` and `evidence-closure.v1`
   contracts, and prior audit branches.
2. Scanned all active `.md` files (excluding `_archive/` and mirrored `external/`)
   for ActGraph-era terms, deprecated references, and invented wiring.
3. Verified every flagged claim with `grep`/`find`/`ls`, GitHub API (GH_PAT), and
   HTTP checks. No finding is registered without a reproducible command.
4. Compared with previous audits (2026-06-21 and 2026-06-22, both unmerged).

## Findings Summary

| #  | Category | Severity | Verifiable in-repo | Finding |
|----|----------|----------|--------------------|---------|
| D1 | Deprecated table as current ledger | high | yes | `lab_log` presented as the current/canonical ledger in active docs (`01`,`02`,`03`,`04`,`05`,`13`) while canon (`00_STRUCTURE` rule 10, `06_CLI_FOUNDERS_GUIDE`, `12_TERMINOLOGY_TRANSITION`) says single ledger = `logline_acts` and `lab_log` is deprecated + has a drop migration |
| D2 | Deprecated process listed as runnable | high | yes | `CURRENT_RUNNABLE_PROCESSES.md` lists `activate.devin_session.v1` as `active` under "Runnable Now" and omits its replacement `activate.route_to_devin.v1`; `PROCESS_CATALOG.md` marks `devin_session.v1` deprecated ("Do not activate new records") |
| D3 | Broken process-contract reference | medium | yes | `13_DEVIN_WEB_LAB_INTEGRATION.md:355` cites contract file `projection-build.v1.md`; no such file exists (process is Draft-only in the catalog) |
| D4 | Invented / unverifiable code wiring | medium | partial | Active docs cite source files and line numbers that are absent from this repo with no pinned source commit (see evidence closure) |
| D5 | Stale count + junk claim | low | yes | `00_STRUCTURE.md:3` claims "309 arquivos úteis. Sem lixo." — repo tracks 313 files and includes junk `test_hello.txt` (`hello`) |
| D6 | Stale repo inventory | high | yes (API) | `ECOSYSTEM.md:102` lists GitHub org repos as "CORPUS, ATLAS"; `CORPUS` is 404 and the org actually holds `ATLAS`, `AUTOMATION`, `DOCS`, `PROJECTIONS` |

Ghost candidates (need external verification) are tracked in `ghost-candidates.md`.

## Notable divergence from prior audits

- Prior audits (06-21 D-, 06-22 D6) flagged the name "Meu-Lab" as a stale repo name.
  This audit does **not** register that as confirmed drift: `12_TERMINOLOGY_TRANSITION.md`
  explicitly names the current era "**Meu-Lab era (current)**", so "Meu-Lab" is the
  intended conceptual name of the lab, distinct from the GitHub repo slug `DOCS`.
  Treated as a naming-convention note, not drift.
- All 06-21 and 06-22 findings remain open: `main` is still at commit `958b9ec`
  (single initial commit) and neither prior audit branch has been merged.

## Evidence source

All findings based on file-existence checks, `grep`/`find` searches, GitHub API
verification (GH_PAT), and HTTP checks against the DOCS repo at commit `958b9ec`.
Full commands and outputs recorded in `evidence-closure.doc-drift.md`.

## Risks / unknowns

- Whether the cited CLI source tree (`cli/`, `crates/lab-clock`) exists in another
  repo/machine cannot be confirmed from this session (no pinned reference in DOCS).
- Supabase-side claims (`logline_acts` contents, migration `0007`, hash `c0551d65…`)
  cannot be verified from the repo alone.
- `CORPUS` repo 404: unknown whether renamed, deleted, or permission-restricted.
- No documentation was modified. Per playbook and `no-fake-green`, findings are
  registered first; fixes are deferred to human review.
