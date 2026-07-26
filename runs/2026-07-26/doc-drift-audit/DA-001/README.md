# DA-001 — Doc Drift Audit

> Run folder. Operational evidence, not ledger. No document was edited by this run.

- **Run id:** `doc-drift-audit/DA-001`
- **Executed at:** 2026-07-26T23:00Z – 2026-07-26T23:20Z (UTC)
- **Route:** Devin session (`activate.route_to_devin.v1` shape), playbook `!lab_doc_drift_audit`, skills `lab-read-first` + `lab-doc-audit`
- **Subject:** `repo://Santo-Andre-Laboratory/DOCS@958b9ec`
- **Baseline doctrine:** `00_STRUCTURE.md`, `12_TERMINOLOGY_TRANSITION.md`, `09_processes/lab/PROCESS_CATALOG.md`

## Method

1. Read the baseline doctrine documents and the whole `09_processes/lab/` process layer.
2. Compared every active document against the current process layer.
3. For each candidate drift, attempted to obtain independent evidence (filesystem, git, GitHub API, Devin platform API, Supabase project API).
4. Registered each drift as a `memory-register` doc-audit candidate in `candidate_acts/`.
5. Registered one `evidence-closure` candidate over the confirmed set.

No document was rewritten. Findings are registered first, per playbook rule 6.

## Findings

| ID | Severity | Class | State | Summary |
|---|---|---|---|---|
| F01 | high | stale doc | confirmed | `CURRENT_RUNNABLE_PROCESSES.md` lists deprecated `activate.devin_session.v1` as runnable and omits `activate.route_to_devin.v1`. |
| F02 | high | contradiction | confirmed | `13_DEVIN_WEB_LAB_INTEGRATION.md` declares `public.lab_log` the single ledger in §1, §9, §10 while §2.5/§14 and `00_STRUCTURE.md` rule 10 declare `public.logline_acts`. |
| F03 | high | invented wiring | confirmed | Docs wire automations to `Santo-Andre-Laboratory/Meu-Lab`; that repository does not exist (GitHub API 404). |
| F04 | medium | stale doc | confirmed | `00_STRUCTURE.md` inventory is stale: claims 309 files and "sem lixo"; the tree has 313 tracked files, includes `test_hello.txt`, and omits `17_LAB_FOUNDERS_GUIDE.md` and `HANDOFF.md`. |
| F05 | medium | stale doc | confirmed | `12_TERMINOLOGY_TRANSITION.md` scopes current root doctrine to "Root docs (`00–11`)"; root doctrine now spans `00–17`. |
| F06 | medium | claim without evidence | partially confirmed | `13_*` §12/§13 mark playbook/schedule rebuild "✅ Done"; the platform API denies read access (HTTP 403), so those claims are unverifiable from here. The "19 notes, mostly ActGraph-era" claim is stale: 24 notes exist, 16 Lab-era + 8 auto-generated repo indices. |
| F07 | high | claim without evidence | ghost | The single ledger project `ipfbjwhnhgbxoynqmfxz` is `INACTIVE` (paused); two SQL probes timed out. Live-ledger claims and the applied state of `migrations/2026-06-21_drop_legacy_lab_log.sql` cannot be verified. |
| F08 | medium | drift | confirmed | `HANDOFF.md` reports changes to `cli/src/main.rs`; this repository contains no `cli/` tree (per `06_CLI_FOUNDERS_GUIDE.md` the CLI lives at `~/cli`, outside the repo), so the implementation claims are not verifiable here. |
| F09 | low | stale doc | confirmed | `examples/devin-session.complete.md` and `examples/devin-session.missing-evidence.md` show `status: activatable` for a deprecated process with no deprecation banner; `09_processes/lab/README.md` file table omits `MCP_TOOLS.md`. |

## Evidence

Commands run and results (all read-only):

```text
git ls-files | wc -l                      -> 313          (00_STRUCTURE.md says 309)
cat test_hello.txt                        -> "hello"      (contradicts "Sem lixo")
gh api repos/Santo-Andre-Laboratory/Meu-Lab -> HTTP 404 Not Found
gh repo list Santo-Andre-Laboratory       -> DOCS, PROJECTIONS, AUTOMATION, ATLAS
supabase get_project ipfbjwhnhgbxoynqmfxz -> status INACTIVE, region eu-west-1
supabase execute_sql  (x2)                -> "Connection terminated due to connection timeout"
devin playbook/schedule/automation list   -> HTTP 403 Missing required permission
knowledge notes list                      -> 24 notes (16 Lab-era, 8 autogen repo indices)
rg -il actgraph (excl. _archive, external) -> 00_STRUCTURE, 12_TERMINOLOGY, 13_DEVIN_WEB, 15_LAB_CLOCK, HANDOFF
```

No ActGraph-era terminology was found leaking into the process layer itself. The remaining `ActGraph` mentions are explicit historical references, which `12_TERMINOLOGY_TRANSITION.md` permits.

## Unknowns / Ghosts

- Whether the Devin Web playbooks, knowledge rebuild and schedules described in `13_*` §12 are actually present (403 on the platform API for this identity).
- Whether `public.lab_log` still exists and whether the drop migration ran (ledger project paused).
- Whether the `lab` CLI capabilities described in `HANDOFF.md`, `15_LAB_CLOCK.md`, `16_LAB_PRODUCTION_RUNBOOK.md` exist as described; the source is outside this repo.
- Knowledge note `Lab Structure` states "Root doctrine (00-13)" and is stale for the same reason as F05. Out of repo scope; not modified.

## Next action

1. Human review of `candidate_acts/`.
2. If accepted, register the candidates in `public.logline_acts` via the `lab` CLI once the ledger project is resumed.
3. Only then open a documentation repair task for F01–F05 and F09.
