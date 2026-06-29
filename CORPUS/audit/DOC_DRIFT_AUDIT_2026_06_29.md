# Documentation Drift Audit — 2026-06-29

> **Status:** candidate (not admitted).
> **Auditor:** Devin (automated weekly audit).
> **Scope:** Santo-Andre-Laboratory/DOCS repo (formerly CORPUS).
> **Method:** file-tree scan, path resolution, cross-reference of ECOSYSTEM.md tags, process catalog comparison, table-name verification.
> **Evidence:** all findings verified against repo state at HEAD of `main`.

---

## Summary

| Category | Findings |
|----------|----------|
| Stale path references | 58 (non-archive, non-external) |
| Deprecated table name (`lab_log`) in active docs | 52 references across 9 files |
| ECOSYSTEM.md tag drift | 2 stale, 3 confirmed missing, 8 unverifiable |
| CURRENT_RUNNABLE_PROCESSES.md drift | 2 issues (deprecated process listed as active; new process missing) |
| Invented wiring (planned paths that never existed) | 6 files/dirs |
| Superseded documents referenced without caveat | 3 |
| Orphan/leftover files | 1 (`test_hello.txt`) |
| 00_STRUCTURE.md file count drift | claims 309, actual 313 (+4) |
| Research mirror mismatch | 1 file differs between `10_research/` and `CORPUS/research/` |
| Ghost candidates produced | 5 |

---

## 1. Stale Path References (non-archive, non-external)

References in active docs to files that do not exist in this repo.

### 1.1 Code paths (reference CLI/crate code not in this repo)

These docs reference source files that live in a separate CLI/runtime repo, not in DOCS:

| File | Line | Referenced Path |
|------|------|-----------------|
| `02_UNIVERSAL_INBOX_V2.md` | 105 | `src/main.rs` |
| `02_UNIVERSAL_INBOX_V2.md` | 143 | `tools/parsers/mod.rs`, `gemma4_strict.rs` |
| `02_UNIVERSAL_INBOX_V2.md` | 276-277 | `tools/parsers/gemma4_strict.rs`, `mistralrs-server-core/src/openai.rs`, `anthropic.rs` |
| `03_UNIVERSAL_INBOX_V3.md` | 223 | `src/main.rs` |
| `14_LAB_ACP_AGENT_PLAN.md` | 252-257 | `src/commands/scheduler.rs`, `bridge.rs`, `evaluate.rs`, `activate.rs`, `lab-acp/src/main.rs` |
| `15_LAB_CLOCK.md` | 216-220, 264 | `crates/lab-clock/src/lib.rs`, `time.rs`, `ruler.rs`, `cli/src/commands/clock.rs`, `executor.rs`, `cli/src/main.rs` |
| `HANDOFF.md` | 45 | `cli/src/main.rs` |

**Assessment:** These are cross-repo references to the `lab` CLI. The CLI code does not live in the DOCS repo. No evidence these files exist anywhere accessible from this repo. Verified state = unknown.

### 1.2 Process/doctrine paths (relative links that don't resolve)

| File | Line | Referenced Path | Exists At |
|------|------|-----------------|-----------|
| `13_DEVIN_WEB_LAB_INTEGRATION.md` | 310 | `REGISTER_DOCTRINE.md` | `09_processes/lab/REGISTER_DOCTRINE.md` |
| `13_DEVIN_WEB_LAB_INTEGRATION.md` | 317-319 | `CONTENT_ADDRESSABLE_COMPOSITION.md`, `ACTIVATION_STATES.md`, `FIELD_COMPLETION_RULES.md` | `09_processes/lab/` |
| `13_DEVIN_WEB_LAB_INTEGRATION.md` | 352-357 | `memory-register.v1.md`, `evidence-closure.v1.md`, `schedule-target.v1.md`, `projection-build.v1.md`, `github-check.v1.md`, `notification.v1.md` | `09_processes/lab/processes/` (except `projection-build.v1.md` which does not exist) |
| `13_DEVIN_WEB_LAB_INTEGRATION.md` | 409 | `research-experiment.v1.md` | `09_processes/lab/processes/` |
| `13_DEVIN_WEB_LAB_INTEGRATION.md` | 138-139 | `daily_morning_brief.schedule.json`, `weekly_doc_drift_audit.schedule.json` | `CORPUS/devin/schedules/` |
| `17_LAB_FOUNDERS_GUIDE.md` | 717 | `route-to-devin.v1.md` | `09_processes/lab/processes/` |
| `17_LAB_FOUNDERS_GUIDE.md` | 809-810 | `PROCESS_CATALOG.md`, `CURRENT_RUNNABLE_PROCESSES.md` | `09_processes/lab/` |
| `00_STRUCTURE.md` | 133 | `CONTENT_ADDRESSABLE_COMPOSITION.md` | `09_processes/lab/` |

**Assessment:** These files exist but the references use bare filenames without directory paths. Links are broken for any tool that resolves relative to the referencing file.

### 1.3 Planned but never-created files

| Referenced Path | Referenced In | Status |
|-----------------|---------------|--------|
| `projection-build.v1.md` | `13_DEVIN_WEB_LAB_INTEGRATION.md:355`, `09_processes/lab/PROCESS_CATALOG.md:59` | Draft process — no file exists |
| `external-effect-airlock.v1.md` | `09_processes/lab/PROCESS_CATALOG.md:62` | Draft process — no file exists |
| `15_LAB_SCHEDULER_OPERATIONS.md` | `14_LAB_ACP_AGENT_PLAN.md:264` | Planned doc, never created |
| `CORPUS/configs/acp/registry.json` | `14_LAB_ACP_AGENT_PLAN.md:261` | Planned config, never created |
| `CORPUS/configs/lab-clock.env.template` | `15_LAB_CLOCK.md:221` | Planned config, never created |
| `CORPUS/configs/launchd/com.minilab.lab-clock.plist` | `15_LAB_CLOCK.md:222` | Planned config, never created |

### 1.4 CORPUS/.devin/ relative path issues

These references in `CORPUS/.devin/instructions.md` and `CORPUS/.devin/REVIEW.md` use paths relative to CORPUS root but resolve relative to the `.devin/` subdirectory:

- `AGENTS.md`, `ECOSYSTEM.md`, `LAB_PACK.md`
- `docs/RESEARCH_METHOD_AND_AUTONOMY.md`, `docs/VERIFICATION_CRITIQUE_BRIEF_DECISION.md`
- `docs/DAILY_WEEKLY_MONTHLY_CYCLES.md`, `docs/devin/DEVIN_PLATFORM_STRATEGY.md`
- `docs/security/SECURITY_AND_TRUST_POLICY.md`, `docs/quality/LAB_QUALITY_MANUAL.md`
- `run_folder_standard/RUN_FOLDER_STANDARD.md`

**Assessment:** All these files exist under `CORPUS/` but the relative paths from `.devin/` don't resolve. Not broken in Devin (which reads them as context), but broken for any markdown link resolver.

---

## 2. Deprecated Table Name (`lab_log`)

The canonical ledger table was renamed from `lab_log` to `logline_acts` (per `00_STRUCTURE.md` rule 10 and `migrations/2026-06-21_drop_legacy_lab_log.sql`). 52 references to the deprecated name remain in 9 active (non-archive) files:

| File | `lab_log` refs | `logline_acts` refs |
|------|---------------|---------------------|
| `13_DEVIN_WEB_LAB_INTEGRATION.md` | 19 | 5 |
| `01_UNIVERSAL_INBOX_V1.md` | 8 | 0 |
| `03_UNIVERSAL_INBOX_V3.md` | 7 | 0 |
| `06_CLI_FOUNDERS_GUIDE.md` | 5 | 0 |
| `02_UNIVERSAL_INBOX_V2.md` | 5 | 0 |
| `00_STRUCTURE.md` | 3 | 0 |
| `migrations/README.md` | 3 | 0 |
| `04_DYNAMIC_PROJECTIONS.md` | 1 | 0 |
| `05_ATTENTION_FIELD.md` | 1 | 0 |

**Assessment:** `13_DEVIN_WEB_LAB_INTEGRATION.md` is the most affected — its entire MCP tool table and architecture diagram reference the deprecated table. The early Inbox docs (01, 02, 03) predate the rename and were never updated.

---

## 3. ECOSYSTEM.md Tag Cross-Reference

### 3.1 Stale tags

| Item | Tag | Issue |
|------|-----|-------|
| GitHub `Santo-Andre-Laboratory` (CORPUS, ATLAS) | `[built]` | Repo CORPUS was renamed to DOCS. Also, PROJECTIONS and AUTOMATION repos exist but are not listed. |
| The Clock / Ruler | `[built]` (`lab-clock`) | Code not in this repo. HANDOFF.md says it's in `cli/src/main.rs`. Cannot verify built status from DOCS repo alone. |

### 3.2 Confirmed still missing

| Item | Tag |
|------|-----|
| The Dealer / router ("biper") | `[missing]` |
| The visa-floor at the gate | `[missing]` |
| The Notifier | `[missing]` |
| GitHub / Google adapters | `[missing]` |

### 3.3 Unverifiable from this repo

| Item | Tag | Reason |
|------|-----|--------|
| The Bell (Realtime, migration 0007) | `[built]` | Migration and Supabase Realtime not in this repo |
| Passport / Visa / Auth binding | `[built]` | Supabase config not in this repo |
| Presence (passkeys) | `[partial]` | SPA wiring status unknown |
| Agent runtime (`lab-agent`) | `[partial]` | Binary not in this repo |
| Presence home / Card Table | `[partial]` | passport.minilab.work status unverifiable |
| control / places | `[partial]` | Claims Clerk + :8080 absent — cannot verify |
| Capital (lab-8gb) / Workforce (lab-512) | `[built]` | Server status unverifiable |
| Supabase | `[built]` | Cannot verify from repo |

---

## 4. CURRENT_RUNNABLE_PROCESSES.md Drift

This file was generated on 2026-06-21T17:00:00Z and has not been updated since.

| Issue | Detail |
|-------|--------|
| `activate.devin_session.v1` listed as **active** | PROCESS_CATALOG.md marks it **Deprecated** (superseded by `route_to_devin.v1`) |
| `activate.route_to_devin.v1` not listed at all | PROCESS_CATALOG.md marks it **Active** |

**Assessment:** The snapshot is stale. It predates the deprecation of `devin_session.v1` and the activation of `route_to_devin.v1`.

---

## 5. Superseded Documents

| Document | Status | Notes |
|----------|--------|-------|
| `01_UNIVERSAL_INBOX_V1.md` | Superseded by V3 | Still listed in `00_STRUCTURE.md` Belief Layer without supersession note. All `lab_log` references. |
| `02_UNIVERSAL_INBOX_V2.md` | Superseded by V3 | Still listed in `00_STRUCTURE.md` Belief Layer without supersession note. References non-existent Rust source files. |
| `09_processes/lab/processes/devin-session.v1.md` | Deprecated | File contains deprecation notice. 16 references across examples and other docs still use the deprecated process ID without noting supersession. |

---

## 6. 00_STRUCTURE.md Drift

| Issue | Detail |
|-------|--------|
| File count | Claims "309 arquivos úteis", actual count is 313 (+4) |
| Missing entry | `17_LAB_FOUNDERS_GUIDE.md` exists but is not listed in the structure tree |
| Missing entry | `CORPUS/CODEX_HANDOFF_PROMPT.md` exists but is not listed |
| Missing entry | `CORPUS/CODEX_INSTALL_PROFESSIONAL_LAB_V3.md` exists but is not listed |
| Orphan file | `test_hello.txt` (5 bytes, content: "hello") — test artifact in repo root |

---

## 7. Research Mirror Mismatch

`CORPUS/research/` is documented as a mirror of `10_research/`. One file differs:

```
10_research/fronts/pre-ghost-immune-recognition/EXP-001.candidate.act.json
vs
CORPUS/research/fronts/pre-ghost-immune-recognition/EXP-001.candidate.act.json
```

The CORPUS version has additional fields (`lab_process`, `lab_process_class`, `composable`) not present in the 10_research version. One copy should be designated authoritative and the other synced.

---

## 8. Invented Wiring

References to code, services, or configurations that are described as existing but cannot be verified:

| Claim | Source | Evidence |
|-------|--------|----------|
| `lab-acp` ACP agent binary | `14_LAB_ACP_AGENT_PLAN.md`, `15_LAB_CLOCK.md` | No code in any accessible repo. Described as planned/future. |
| `lab-agent` body | `ECOSYSTEM.md:67` | Tagged `[partial]` but no binary or source in this repo. |
| `projection-build.v1` process | `PROCESS_CATALOG.md`, `13_DEVIN_WEB_LAB_INTEGRATION.md`, `16_LAB_PRODUCTION_RUNBOOK.md` | Draft status in catalog, but referenced as if activatable in runbook schedule commands. |
| `lab schedule --at` CLI command | `16_LAB_PRODUCTION_RUNBOOK.md:159` | Command shown in runbook but HANDOFF.md lists it as "next steps suggested" — not yet implemented. |
| `CORPUS/configs/acp/registry.json` | `14_LAB_ACP_AGENT_PLAN.md:261` | Planned config directory, never created. |
| `15_LAB_SCHEDULER_OPERATIONS.md` | `14_LAB_ACP_AGENT_PLAN.md:264` | Planned doc, never created. |

---

## Ghost Candidates

The following items have unresolved doubt and are proposed as Ghost candidates per Lab doctrine ("for missing evidence, produce a Ghost candidate or explicitly say no evidence").

See companion file: `DOC_DRIFT_GHOSTS_2026_06_29.json`

---

## Recommendations (material, not authority)

1. **Regenerate CURRENT_RUNNABLE_PROCESSES.md** — replace `devin_session.v1` with `route_to_devin.v1`.
2. **Update ECOSYSTEM.md line 102** — change "CORPUS" to "DOCS"; add PROJECTIONS and AUTOMATION repos.
3. **Decide on `lab_log` references** — either update the 9 files to `logline_acts` or add a terminology note explaining the rename and marking old docs as historical.
4. **Update 00_STRUCTURE.md** — add `17_LAB_FOUNDERS_GUIDE.md`, `CODEX_HANDOFF_PROMPT.md`, `CODEX_INSTALL_PROFESSIONAL_LAB_V3.md`; update file count; remove or archive `test_hello.txt`.
5. **Sync research mirror** — decide which copy of `EXP-001.candidate.act.json` is authoritative and sync.
6. **Mark V1/V2 Inbox docs** — add supersession notice in `00_STRUCTURE.md` or move to `_archive/`.
7. **Fix relative links in `13_DEVIN_WEB_LAB_INTEGRATION.md`** — use full paths from repo root.
8. **Clarify cross-repo references** — add a note in docs that reference CLI source files explaining they live in a separate repo.
