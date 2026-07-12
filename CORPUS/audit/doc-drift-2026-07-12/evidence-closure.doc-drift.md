# Evidence Closure — Doc Drift Audit 2026-07-12

who: devin-f4af028f3bbf489685eec32114840045
did: close_evidence
this: evidence-closure-doc-drift-2026-07-12
when: 2026-07-12T23:00:00Z
confirmed_by: worker_result
if_ok: mark_audit_complete
if_doubt: escalate_to_dan
if_not: register_ghost
status: registered

process: activate.evidence_closure.v1
target_content_hash: (references memory-register.doc-audit.md in this folder)
subject_ref: doc-drift-audit-2026-07-12
idempotency_key: doc-drift-2026-07-12

> Evidence store not wired in this session, so this record is `registered`, not
> `activated`. It attaches reproducible evidence for each confirmed finding.
> Truth is not admitted here; only material is closed.

---

## D1 — Deprecated `lab_log` presented as current ledger [HIGH] — CONFIRMED

**Canon (current doctrine):**
- `00_STRUCTURE.md:138` (rule 10): "O ledger único é `public.logline_acts` … A tabela legada `lab_log` foi descontinuada e será removida."
- `06_CLI_FOUNDERS_GUIDE.md:21,282`: single source = `public.logline_acts`; "Legacy `public.lab_log` is deprecated."
- `12_TERMINOLOGY_TRANSITION.md`: ledger normalized to `logline_acts`.
- `migrations/2026-06-21_drop_legacy_lab_log.sql` exists (drop migration, status Pending).

**Drift (active docs still treat `lab_log` as the live ledger):**
- `03_UNIVERSAL_INBOX_V3.md:7`: "**Ledger:** Supabase project `ipfbjwhnhgbxoynqmfxz`, table `public.lab_log`."
- `04_DYNAMIC_PROJECTIONS.md:7`: "**Ledger:** Supabase `lab_log` …".
- `05_ATTENTION_FIELD.md:7`: "**Ledger:** Supabase `lab_log` …".
- `01_UNIVERSAL_INBOX_V1.md:75,87,91,107-110,223` and `02_UNIVERSAL_INBOX_V2.md:79,109-112`: `lab_log` described as the bus/ledger/spine.
- `13_DEVIN_WEB_LAB_INTEGRATION.md:10,16,21,62,348-357,383`: `lab_log` called "the canonical memory" and used as MCP-tool target + ER diagram, while line 66 of the same doc says it is deprecated — internal contradiction.

**Command:** `grep -rn "lab_log" . --include=*.md | grep -v _archive | grep -v .git`

**Verdict:** Confirmed drift. Deprecated table is documented as the live ledger in
six active docs; doc 13 contradicts itself. Canonical ledger is `logline_acts`.

---

## D2 — Deprecated process listed as runnable [HIGH] — CONFIRMED

**Drift:** `09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md` "Runnable Now" table lists:
`activate.devin_session.v1 | Start Devin Session | external_execution | devin_mcp | active`.
It does **not** list `activate.route_to_devin.v1` anywhere.

**Canon:**
- `PROCESS_CATALOG.md:65-71`: `activate.devin_session.v1` is under "Deprecated —
  Superseded by `activate.route_to_devin.v1`. … Do not activate new records."
- `PROCESS_CATALOG.md:19-21`: `activate.route_to_devin.v1` is the current Active process.
- `processes/devin-session.v1.md` front-matter and title mark it deprecated.

**Command:** `cat 09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md`

**Verdict:** Confirmed drift. The generated snapshot advertises a deprecated
process as runnable and omits its live replacement. Regenerate from the catalog.

---

## D3 — Broken process-contract reference [MEDIUM] — CONFIRMED

**Drift:** `13_DEVIN_WEB_LAB_INTEGRATION.md:355` — MCP tools table row
`lab.projection_build … Queries lab_log per projection-build.v1.md`.

**Evidence:**
- `ls 09_processes/lab/processes/` → no `projection-build.v1.md`.
- `find . -iname "*projection-build*" -not -path "./.git/*"` → empty.
- `PROCESS_CATALOG.md:59` lists `projection-build.v1` only under **Draft**
  ("exist in design but are not yet implemented"), with no linked contract file.

**Verdict:** Confirmed drift. Doc 13 cites a contract file that does not exist and
also targets the deprecated `lab_log` table (compounds D1).

---

## D4 — Invented / unverifiable code wiring [MEDIUM] — CONFIRMED (in-repo), GHOST (external)

**Drift:** Active docs cite source files and exact line numbers absent from this repo:
- `HANDOFF.md` "Files touched: `cli/src/main.rs`" (clock/executor/budget/MCP claimed implemented).
- `15_LAB_CLOCK.md:214-219` lists `crates/lab-clock/src/lib.rs`, `.../time.rs`, `.../ruler.rs`, `cli/src/commands/clock.rs`, `.../executor.rs`.
- `02_UNIVERSAL_INBOX_V2.md:109-112` cites `main.rs:1673`, `main.rs:184–336`, `main.rs:1656`.
- `04_DYNAMIC_PROJECTIONS.md:7` cites `src/main.rs:255`.
- `06_CLI_FOUNDERS_GUIDE.md` / `17_LAB_FOUNDERS_GUIDE.md` cite `~/cli/src/main.rs`.

**Evidence:**
- `ls -d cli crates` → both "No such file or directory".
- `find . -name "*.rs" -not -path "./.git/*"` → empty (no Rust source in repo).
- No pinned commit / submodule / URL to the CLI source repo in DOCS.

**Verdict:** Confirmed that the cited source does not exist in this repo and is not
pinned. Whether it exists on `lab-8gb` or another repo is unknown → GHOST-006.
Per `no-fake-green` these citations are "invented wiring" until a source is pinned.

---

## D5 — Stale file count + junk-file claim [LOW] — CONFIRMED

**Drift:** `00_STRUCTURE.md:3` — "309 arquivos úteis. Sem `.DS_Store`. Sem lixo."

**Evidence:**
- `git ls-files | wc -l` → 313 (not 309).
- `cat test_hello.txt` → `hello`; the file is tracked (`git ls-files | grep test_hello` → `test_hello.txt`).

**Verdict:** Confirmed drift. Count is stale and a junk file `test_hello.txt`
contradicts "Sem lixo" (no junk).

---

## D6 — Stale repo inventory in ECOSYSTEM.md [HIGH] — CONFIRMED (via API)

**Drift:** `ECOSYSTEM.md:102` — "GitHub `Santo-Andre-Laboratory` (CORPUS, ATLAS) — source/material home. **[built]**".

**Evidence (GH_PAT):**
- `gh api repos/Santo-Andre-Laboratory/CORPUS` → `HTTP 404 Not Found`.
- `gh api orgs/Santo-Andre-Laboratory/repos` → `ATLAS`, `AUTOMATION`, `DOCS`, `PROJECTIONS`.
- CORPUS now lives as the `DOCS/CORPUS/` subdirectory, not a standalone repo.

**Verdict:** Confirmed drift. The named repo `CORPUS` is inaccessible and the repo
list omits `AUTOMATION`, `DOCS`, `PROJECTIONS`. See GHOST-001 for the "why".

---

## Ghosts produced

See `ghost-candidates.md`: hash `c0551d65…` admission, `minilab.work` surfaces (both
HTTP 502), `lab-agent` body, migration `0007`, "13 Acts" count, external CLI source tree.

## Recommended actions (for human review — NOT applied here)

1. Regenerate `CURRENT_RUNNABLE_PROCESSES.md`: drop `devin_session.v1`, add `route_to_devin.v1` (D2).
2. Rewrite `13_DEVIN_WEB_LAB_INTEGRATION.md`: replace `lab_log` with `logline_acts`, fix the `projection-build.v1.md` reference, or mark the doc superseded (D1, D3).
3. Fix ledger lines in `03`/`04`/`05` (and `01`/`02` inbox drafts) to `logline_acts` or add a "historical draft" banner (D1).
4. Pin the CLI source repo/commit in `HANDOFF.md`, `15_LAB_CLOCK.md`, and CLI guides, or mark those files as design-only (D4).
5. Update `00_STRUCTURE.md` count and remove `test_hello.txt` (D5).
6. Update `ECOSYSTEM.md:102` repo inventory to `ATLAS, AUTOMATION, DOCS, PROJECTIONS` (D6).
7. Decide the fate of the two unmerged prior audit branches (2026-06-21, 2026-06-22).
