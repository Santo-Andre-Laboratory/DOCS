# Documentation Drift Audit — 2026-08-09

**Scope:** `Santo-Andre-Laboratory/DOCS` (the repository documented as "Meu-Lab") at commit
`958b9ec`, excluding `_archive/` and `external/` except where cited as normative dependency.
**Procedure:** `!lab_read_first` then `!lab_doc_drift_audit`, `lab-doc-audit` skill.
**Baseline read:** `00_STRUCTURE.md`, `12_TERMINOLOGY_TRANSITION.md`,
`09_processes/lab/PROCESS_CATALOG.md`, plus `REGISTER_DOCTRINE.md`,
`CURRENT_RUNNABLE_PROCESSES.md`, all nine process contracts, all six examples.

This report is material, not truth. Nothing here was fixed, admitted, or written to the ledger.
Each finding is registered as an `activate.memory_register.v1` candidate; the confirmed set is
carried by one `activate.evidence_closure.v1` candidate. Hashes are in `MANIFEST.json`.

## Verdict

- 9 confirmed drifts (3 high, 3 medium, 3 low).
- 1 Ghost: ledger state is unverifiable, so every ledger claim in the corpus stays unknown.
- 0 broken relative Markdown links (checked across all non-archive, non-external `.md`).
- ActGraph-era terminology in active docs: **no drift found**. All remaining occurrences
  (`13_DEVIN_WEB_LAB_INTEGRATION.md:43,84,301`, `15_LAB_CLOCK.md:11,217,229,274`,
  `HANDOFF.md:10`, `00_STRUCTURE.md:87,137`) are historical references or provenance notes,
  which `12_TERMINOLOGY_TRANSITION.md:26` explicitly permits.

## Confirmed drift

| ID | Sev | Class | Where | What |
|---|---|---|---|---|
| DRIFT-001 | high | removed process referenced | `09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:17` | Lists deprecated `activate.devin_session.v1` as active and runnable now; omits `activate.route_to_devin.v1` entirely. |
| DRIFT-002 | medium | stale forward-looking claim | `09_processes/lab/examples/` (4 files) | Examples still target `activate.devin_session.v1` and call route-to-devin a future possibility; `route-to-devin.v1.md` already exists and is active. |
| DRIFT-003 | high | contradictory source of truth | `13`, `01`–`05` | `public.lab_log` is still declared the ledger while `00_STRUCTURE.md:138` and `06_CLI_FOUNDERS_GUIDE.md:21` declare `public.logline_acts`. `13` contradicts itself in the same file. |
| DRIFT-004 | high | invented wiring | `13:210,251-253`, `14:185,197` | Automations and the ACP bridge are wired to `Santo-Andre-Laboratory/Meu-Lab`, which returns HTTP 404. The repo is `DOCS`. |
| DRIFT-005 | high | canon shape violation | `09_processes/lab/` record shape | Documented records use a nested `when` object and nested `AUX:` map and no `id`/`hashes`/`receipt_version`; pinned `logline.receipt.v0` requires flat string slots and top-level AUX. |
| DRIFT-006 | medium | reference to nonexistent contract | `13:355` | `lab.projection_build` is bound to `projection-build.v1.md`, which does not exist (draft, no contract doc). |
| DRIFT-007 | medium | unrunnable declared wiring | `CORPUS/devin/schedules/*.json:6` | Schedules point at `!lab-doc-audit` / `!lab-morning-brief`; canonical macros are `!lab_doc_drift_audit` / `!lab_morning_brief`. Cron and timezone also disagree with `13:239-241,291`. |
| DRIFT-008 | low | stale inventory claim | `00_STRUCTURE.md:3,10-25`, `12:14` | "309 arquivos úteis. Sem lixo." — 313 files tracked, `17_LAB_FOUNDERS_GUIDE.md` and `HANDOFF.md` missing from the tree, `test_hello.txt` ("hello") tracked, layer ranges stale. |
| DRIFT-009 | low | document structure defect | `13:47`, `13:62` | Two different sections numbered 2.5, the second placed after 2.7. |

### DRIFT-001 — deprecated process advertised as runnable

`CURRENT_RUNNABLE_PROCESSES.md` is a generated snapshot dated `2026-06-21T17:00:00Z`. Its
"Runnable Now" table still lists `activate.devin_session.v1`, which `PROCESS_CATALOG.md:65-71`
places under Deprecated with "Do not activate new records against these", and
`route-to-devin.v1.md:137` describes as superseded. The replacement process
`activate.route_to_devin.v1` appears nowhere in the snapshot. An operator reading the snapshot
as intended — "what can run now" — would activate the deprecated contract.

### DRIFT-003 — two ledgers claimed at once

Verified state (`06_CLI_FOUNDERS_GUIDE.md:282-298`): the CLI writes exclusively to
`public.logline_acts`; `public.lab_log` is deprecated, pending drop, with no data migration.
Drifted state: `13_DEVIN_WEB_LAB_INTEGRATION.md:10,16,21` and its MCP tool table
(`348-357`) still bind every Lab operation to `lab_log`, and `03:7`, `04:7`, `05:7` declare
`lab_log` as *the* ledger in their header blocks. `13:62-66` states the opposite inside the same
document. Whether either table currently exists is unknown — see GHOST-001.

### DRIFT-005 — documented record shape fails the pinned canon

`logline.receipt.v0.schema.json:33-41` types all nine slots as strings and treats any other
top-level field as AUX (`:56-62`); `CORPUS/.devin/rules/canon-boundary.md` restates this ("no
tenth slot", "rich structure goes in AUX fields, not inside slots as objects"). The process
layer instead documents `when: {registered_at: ...}` (`memory-register.v1.md:45-51`,
`memory-register.raw.md:9-26`) and a nested `AUX:` map (`REGISTER_DOCTRINE.md:14-27`). A record
authored literally from those docs is not a conformant receipt. The candidates in this folder
therefore use the canon shape and keep the contract's completion modes as top-level AUX fields
(`registered_at`, `observed_at`, `completed_at`); each one passes the pinned reference verifier.

## Ghost — preserved doubt

**GHOST-001 (blocking): ledger state unverifiable.** Supabase project `ipfbjwhnhgbxoynqmfxz`
("santoandre.database") reports `status: INACTIVE`; `execute_sql` and `list_tables` both failed
with `Connection terminated due to connection timeout`. Therefore the following are **unknown,
not false**:

- whether `public.logline_acts` exists and holds the corpus described in `06`;
- whether `public.lab_log` still exists;
- whether `migrations/2026-06-21_drop_legacy_lab_log.sql` has run (`migrations/README.md:27`
  says "Pending").

Consequence: no record from this audit was written to the ledger. The candidates here are on
disk only, and the `evidence_closure` candidate is `pending_completion` because its required
`evidence_store` infrastructure is unavailable — not because evidence is missing. The project
was deliberately **not** restored: reactivating a paused production database is an external
effect requiring review.

## Not drift (checked, no finding)

- Relative Markdown links: 0 broken across all audited docs.
- ActGraph terminology: all live occurrences are permitted historical references.
- Counts asserted in `13:9` (9 process contracts, 8 CORPUS skills) and `00_STRUCTURE.md:98,102`
  (8 skills, 13 candidate contracts): all match the tree.
- `10_research/fronts/`: 10 fronts as claimed.

## Suggested remediation — proposal only, not applied

Ordered by blast radius. Each item needs a Lab decision; none was performed.

1. DRIFT-001: regenerate `CURRENT_RUNNABLE_PROCESSES.md` from the catalog, or mark it stale
   until the generator exists. There is no generator in the repo, so the "generated snapshot"
   claim is itself unbacked.
2. DRIFT-003: pick one ledger sentence and propagate it; add an explicit "verified vs planned"
   header to `01`–`05` since they are dated designs, not current state.
3. DRIFT-004: replace `Santo-Andre-Laboratory/Meu-Lab` with `Santo-Andre-Laboratory/DOCS`
   everywhere, then re-check any automation already created from those tables.
4. DRIFT-005: change the contracts to express completion modes as AUX fields over a flat `when`
   slot, and add the canon verifier to CI over `CORPUS/contracts/*.json` — those candidates also
   lack `id`/`hashes`/`receipt_version`.
5. DRIFT-006/007: either write the draft contracts or mark the bindings as planned; normalize
   macros to `!\w+` and reconcile cron/timezone.
6. DRIFT-008/009: refresh the inventory, delete `test_hello.txt`, fix section numbering.

## Reproduce

```bash
git -C DOCS rev-parse HEAD                      # 958b9ec…
gh api repos/Santo-Andre-Laboratory/Meu-Lab      # HTTP 404
git ls-files | wc -l                             # 313
python3 CORPUS/audit/2026-08-09_doc_drift_audit/generate_records.py
for f in CORPUS/audit/2026-08-09_doc_drift_audit/*.candidate.act.json; do
  node external/LogLine-Foundation/conformance/tools/verify-receipt.mjs "$f"
done
```

## Files

| File | Role |
|---|---|
| `drift-00*.memory-register.candidate.act.json` | one doc-audit request per confirmed drift |
| `ghost-001.memory-register.candidate.act.json` | preserved doubt, ledger unverifiable |
| `evidence-closure.candidate.act.json` | evidence closure over the confirmed set, `pending_completion` |
| `MANIFEST.json` | derived index: tuple/content hashes, verdicts, ledger-write status |
| `generate_records.py` | deterministic generator; re-run reproduces identical hashes |
