# Doc Drift Audit — DDA-2026-08-16-01

Run folder is operational evidence. It is not the ledger.

| Field | Value |
|---|---|
| Run ID | `DDA-2026-08-16-01` |
| Repo | `Santo-Andre-Laboratory/DOCS` @ `958b9ec` |
| Observed at | `2026-08-16T23:20:00Z` |
| Requested by | playbook `!lab_doc_drift_audit` (after `!lab_read_first`) |
| Executed by | `devin_session:8203f7d2c9be4fff844e93ceb865c910` |
| Confirmed drifts | 6 |
| Ghosts (preserved uncertainty) | 3 |
| Docs modified by this run | 0 |
| Records registered in ledger | 0 (project INACTIVE) |

## Question, method, stop rule

- **Question:** which active Lab docs no longer match the current process layer, and which claims lack evidence?
- **Method:** read `00_STRUCTURE.md`, `12_TERMINOLOGY_TRANSITION.md`, `09_processes/lab/PROCESS_CATALOG.md`; then diff active docs against the process layer with repo-wide greps, a relative-link checker, a backticked-path existence checker, and read-only infrastructure probes (supabase project status, Devin playbook listing).
- **Evidence plan:** every finding cites file:line in this repo at the audited commit, or the exact tool output that failed.
- **Stop rule:** stop at registration. Findings are registered as candidates; docs are not edited in this run.
- **Next rule:** owner reviews candidates, decides direction for D2 and D5, then a follow-up run may fix docs one finding at a time.
- **Environment capture:** `logs/commands.log`; admission state in `admission/pending_refs.json`.

## What this run is not

- No doc was fixed. Findings are registered first, per playbook.
- No record here is admitted or registered in `public.logline_acts`. Every act in `candidate_acts/` is a candidate at `pending_completion`.
- No process was activated. `activate.memory_register.v1` and `activate.evidence_closure.v1` are cited as target contracts, not run.
- Ledger state was not observed: supabase project `ipfbjwhnhgbxoynqmfxz` is `INACTIVE` and SQL times out. Restoring it is an external effect and was not attempted.

## Confirmed drift

| ID | Severity | Finding | Primary evidence | Candidate act |
|---|---|---|---|---|
| D1 | high | CURRENT_RUNNABLE_PROCESSES.md lists deprecated activate.devin_session.v1 as runnable and omits activate.route_to_devin.v1 | `09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:333-345` | [`candidate_acts/observed_doc_drift_d1_stale_runnable_snapshot.candidate.act.json`](candidate_acts/observed_doc_drift_d1_stale_runnable_snapshot.candidate.act.json) |
| D2 | high | 13_DEVIN_WEB_LAB_INTEGRATION.md declares public.lab_log the single ledger while the same doc and root doctrine declare public.logline_acts | `13_DEVIN_WEB_LAB_INTEGRATION.md:10` | [`candidate_acts/observed_doc_drift_d2_lab_log_single_ledger_contradiction.candidate.act.json`](candidate_acts/observed_doc_drift_d2_lab_log_single_ledger_contradiction.candidate.act.json) |
| D3 | high | Active process-layer examples build records against deprecated activate.devin_session.v1 | `09_processes/lab/examples/devin-session.complete.md:21` | [`candidate_acts/observed_doc_drift_d3_active_examples_target_deprecated_process.candidate.act.json`](candidate_acts/observed_doc_drift_d3_active_examples_target_deprecated_process.candidate.act.json) |
| D4 | medium | 12_TERMINOLOGY_TRANSITION.md still marks route-to-devin as an open decision and scopes root doctrine to docs 00-11 | `12_TERMINOLOGY_TRANSITION.md:38` | [`candidate_acts/observed_doc_drift_d4_terminology_transition_open_decision_and_doc_range.candidate.act.json`](candidate_acts/observed_doc_drift_d4_terminology_transition_open_decision_and_doc_range.candidate.act.json) |
| D5 | medium | 00_STRUCTURE.md file-count claim and tree are stale; junk file present at repo root | `00_STRUCTURE.md:3` | [`candidate_acts/observed_doc_drift_d5_structure_file_count_and_missing_entries.candidate.act.json`](candidate_acts/observed_doc_drift_d5_structure_file_count_and_missing_entries.candidate.act.json) |
| D7 | low | 14_LAB_ACP_AGENT_PLAN.md promises 15_LAB_SCHEDULER_OPERATIONS.md, but number 15 is taken by 15_LAB_CLOCK.md and the file does not exist | `14_LAB_ACP_AGENT_PLAN.md:264` | [`candidate_acts/observed_doc_drift_d7_acp_plan_dangling_doc_number.candidate.act.json`](candidate_acts/observed_doc_drift_d7_acp_plan_dangling_doc_number.candidate.act.json) |

## Ghosts — preserved uncertainty (unknown is not false)

| ID | Severity | Finding | Why it stays a Ghost | Candidate act |
|---|---|---|---|---|
| D6 | high | 15_LAB_CLOCK.md and HANDOFF.md claim clock/executor implementation in cli/src/main.rs, which is absent from this repo and has no repo pointer | implementation may exist outside this repo; unknown is not false | [`candidate_acts/observed_doc_drift_d6_clock_implementation_claim_unverifiable.candidate.act.json`](candidate_acts/observed_doc_drift_d6_clock_implementation_claim_unverifiable.candidate.act.json) |
| D8 | medium | 13_DEVIN_WEB_LAB_INTEGRATION.md states Devin Web inventory counts (17 legacy playbooks, 19 mostly ActGraph-era knowledge notes) with no evidence reference | counts may have been accurate when written; current inventory is only partially observable from this session | [`candidate_acts/observed_doc_drift_d8_devin_web_inventory_claims_unverified.candidate.act.json`](candidate_acts/observed_doc_drift_d8_devin_web_inventory_claims_unverified.candidate.act.json) |
| D9 | high | Ledger claims cannot be verified: Supabase project ipfbjwhnhgbxoynqmfxz is INACTIVE, so lab_log drop state and logline_acts contents are unknown | database state is not observable while the project is paused; unknown is not false | [`candidate_acts/observed_doc_drift_d9_ledger_unreachable_migration_state_unknown.candidate.act.json`](candidate_acts/observed_doc_drift_d9_ledger_unreachable_migration_state_unknown.candidate.act.json) |

## Findings in detail

### D1 — CURRENT_RUNNABLE_PROCESSES.md lists deprecated activate.devin_session.v1 as runnable and omits activate.route_to_devin.v1

- **State:** confirmed · **Severity:** high · **Drift class:** `doc_references_deprecated_process`
- **Docs affected:** `09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:333-345`
- **Contradicted by:**
  - 09_processes/lab/PROCESS_CATALOG.md:275-277 (route-to-devin.v1 active)
  - 09_processes/lab/PROCESS_CATALOG.md:321-327 (devin_session.v1 deprecated, do not activate)
- **Evidence:**
  - CURRENT_RUNNABLE_PROCESSES.md:344 lists `activate.devin_session.v1` under 'Runnable Now' with status active
  - grep of the same file finds no occurrence of `activate.route_to_devin.v1`
  - snapshot header claims 'Generated at: 2026-06-21T17:00:00Z'; no regeneration tooling is present in this repo
- **Requested action (not taken here):** regenerate or annotate the snapshot from PROCESS_CATALOG.md + readiness checks; do not hand-edit
- **Candidate act:** [`candidate_acts/observed_doc_drift_d1_stale_runnable_snapshot.candidate.act.json`](candidate_acts/observed_doc_drift_d1_stale_runnable_snapshot.candidate.act.json) — `sha256:79074fd514f1ac47e3e65078434a44376b51c8dc57bd87aeb9f885ce238d359b`

### D2 — 13_DEVIN_WEB_LAB_INTEGRATION.md declares public.lab_log the single ledger while the same doc and root doctrine declare public.logline_acts

- **State:** confirmed · **Severity:** high · **Drift class:** `internal_contradiction_and_stale_term`
- **Docs affected:** `13_DEVIN_WEB_LAB_INTEGRATION.md:10`, `13_DEVIN_WEB_LAB_INTEGRATION.md:16`, `13_DEVIN_WEB_LAB_INTEGRATION.md:21`, `13_DEVIN_WEB_LAB_INTEGRATION.md:62`, `13_DEVIN_WEB_LAB_INTEGRATION.md:348-357`, `13_DEVIN_WEB_LAB_INTEGRATION.md:382-383`
- **Contradicted by:**
  - 13_DEVIN_WEB_LAB_INTEGRATION.md:66 and :487 (logline_acts is the ledger; lab_log deprecated)
  - 00_STRUCTURE.md:138 rule 10 (logline_acts is the single ledger)
  - 06_CLI_FOUNDERS_GUIDE.md:21,282,288-298 (CLI writes exclusively to logline_acts)
- **Evidence:**
  - line 10: 'The single ledger lives in Supabase project ipfbjwhnhgbxoynqmfxz, table public.lab_log'
  - line 21: 'Rule: Before any Lab process is activated, consult lab_log'
  - MCP tool table at lines 348-357 routes every write/read through lab_log
- **Requested action (not taken here):** decide the doc's normative statement (logline_acts) and rewrite the lab_log-normative sections; keep historical note
- **Candidate act:** [`candidate_acts/observed_doc_drift_d2_lab_log_single_ledger_contradiction.candidate.act.json`](candidate_acts/observed_doc_drift_d2_lab_log_single_ledger_contradiction.candidate.act.json) — `sha256:28dc52e4504c8aaaa45706566ad38436399bed6305c0be893f649770cef9dca7`

### D3 — Active process-layer examples build records against deprecated activate.devin_session.v1

- **State:** confirmed · **Severity:** high · **Drift class:** `doc_references_deprecated_process`
- **Docs affected:** `09_processes/lab/examples/devin-session.complete.md:21`, `09_processes/lab/examples/devin-session.missing-evidence.md:21`, `09_processes/lab/examples/research-experiment.route-to-devin.md:63,70,127`, `09_processes/lab/examples/composition-by-hash.md:138,262`
- **Contradicted by:**
  - 09_processes/lab/PROCESS_CATALOG.md:321-327 ('Do not activate new records against these')
  - 12_TERMINOLOGY_TRANSITION.md:228 (legacy terminology belongs in _archive/ or marked legacy)
- **Evidence:**
  - research-experiment.route-to-devin.md:63 sets `process: activate.devin_session.v1` inside the envelope named route-to-devin
  - research-experiment.route-to-devin.md:70 asserts 'For now, devin-session.v1 remains content for backward compatibility'
  - research-experiment.route-to-devin.md:127 labels devin-session.v1.md as the route-to-devin envelope contract
  - composition-by-hash.md:262 presents route-to-devin.v1 as a possible future rename, though the contract already exists at processes/route-to-devin.v1.md
  - neither devin-session example carries a legacy/deprecated marker; both live in the active process layer, not _archive/
- **Requested action (not taken here):** mark the two devin-session examples legacy (or archive them) and repoint the route-to-devin and composition examples at activate.route_to_devin.v1
- **Candidate act:** [`candidate_acts/observed_doc_drift_d3_active_examples_target_deprecated_process.candidate.act.json`](candidate_acts/observed_doc_drift_d3_active_examples_target_deprecated_process.candidate.act.json) — `sha256:73f9144f45cf4f53e424b35aabeefb84019b9c384b9893c18f5ab09eb72fc1cf`

### D4 — 12_TERMINOLOGY_TRANSITION.md still marks route-to-devin as an open decision and scopes root doctrine to docs 00-11

- **State:** confirmed · **Severity:** medium · **Drift class:** `stale_transition_state`
- **Docs affected:** `12_TERMINOLOGY_TRANSITION.md:38`, `12_TERMINOLOGY_TRANSITION.md:14`, `12_TERMINOLOGY_TRANSITION.md:179`
- **Contradicted by:**
  - 09_processes/lab/PROCESS_CATALOG.md:275-277 (route-to-devin.v1 is active, devin-session.v1 deprecated)
  - repo root contains doctrine docs 12 through 17 (13, 14, 15, 16, 17 exist)
- **Evidence:**
  - line 38 term map: 'Devin Session | route-to-devin (open decision)'
  - line 14 scopes current root doctrine to 'Root docs (00-11)'
  - 17_LAB_FOUNDERS_GUIDE.md exists and is dated 2026-06-21 but falls outside the declared 00-11 doctrine range
- **Requested action (not taken here):** close the route-to-devin decision in the term map and widen the doctrine range to the docs that exist
- **Candidate act:** [`candidate_acts/observed_doc_drift_d4_terminology_transition_open_decision_and_doc_range.candidate.act.json`](candidate_acts/observed_doc_drift_d4_terminology_transition_open_decision_and_doc_range.candidate.act.json) — `sha256:563e006253e266842990ec086e465be8bcd2a47ece4ea24aa583bb3dd28fe36f`

### D5 — 00_STRUCTURE.md file-count claim and tree are stale; junk file present at repo root

- **State:** confirmed · **Severity:** medium · **Drift class:** `claim_without_evidence`
- **Docs affected:** `00_STRUCTURE.md:3`, `00_STRUCTURE.md:10-25`
- **Contradicted by:**
  - git ls-files | wc -l == 313
  - test_hello.txt exists at repo root with content 'hello'
- **Evidence:**
  - line 3 claims '309 arquivos uteis. Sem .DS_Store. Sem lixo.' while `git ls-files | wc -l` reports 313 tracked files
  - the Belief Layer block is labelled '(00-08, 11)' but enumerates 12 through 16
  - 17_LAB_FOUNDERS_GUIDE.md, HANDOFF.md and test_hello.txt are tracked but absent from the tree
- **Requested action (not taken here):** regenerate the tree and count from git, or drop the count claim; decide whether test_hello.txt is junk to remove
- **Candidate act:** [`candidate_acts/observed_doc_drift_d5_structure_file_count_and_missing_entries.candidate.act.json`](candidate_acts/observed_doc_drift_d5_structure_file_count_and_missing_entries.candidate.act.json) — `sha256:f785a7360e29c6dd960e8fb45b5ad2aad316cee05b8fb2e58287379b6f471012`

### D6 — 15_LAB_CLOCK.md and HANDOFF.md claim clock/executor implementation in cli/src/main.rs, which is absent from this repo and has no repo pointer

- **State:** ghost · **Severity:** high · **Drift class:** `claim_without_evidence`
- **Docs affected:** `15_LAB_CLOCK.md:262-275`, `15_LAB_CLOCK.md:216-222`, `HANDOFF.md:382-424`
- **Contradicted by:**
  - no .rs file is tracked in this repo (git ls-files finds none)
  - CORPUS/configs contains only agent-plugin/; the referenced lab-clock.env.template and launchd plists do not exist
- **Evidence:**
  - 15_LAB_CLOCK.md:264 'Implemented in the lab CLI (cli/src/main.rs)' with a list of shipped subcommands
  - 15_LAB_CLOCK.md:216-220 names a different layout (crates/lab-clock/src/{lib,time,ruler}.rs, cli/src/commands/{clock,executor}.rs)
  - no repository, commit, or hash is cited for either layout, so the claim cannot be verified or refuted from this repo
- **Requested action (not taken here):** cite the implementing repo and commit hash for the shipped subcommands, or restate the section as planned; keep as Ghost until cited
- **Candidate act:** [`candidate_acts/observed_doc_drift_d6_clock_implementation_claim_unverifiable.candidate.act.json`](candidate_acts/observed_doc_drift_d6_clock_implementation_claim_unverifiable.candidate.act.json) — `sha256:ce3006afa3ba0e99821c8f4582834a32a5d0ffdaac36826227fff8ea3be30123`

### D7 — 14_LAB_ACP_AGENT_PLAN.md promises 15_LAB_SCHEDULER_OPERATIONS.md, but number 15 is taken by 15_LAB_CLOCK.md and the file does not exist

- **State:** confirmed · **Severity:** low · **Drift class:** `invented_wiring`
- **Docs affected:** `14_LAB_ACP_AGENT_PLAN.md:264`
- **Contradicted by:**
  - 15_LAB_CLOCK.md occupies doc number 15
  - no 15_LAB_SCHEDULER_OPERATIONS.md is tracked
- **Evidence:**
  - 14_LAB_ACP_AGENT_PLAN.md:264 lists '15_LAB_SCHEDULER_OPERATIONS.md (runbook)' under 'Files to create'
  - root listing shows 15_LAB_CLOCK.md at that number; the runbook is 16_LAB_PRODUCTION_RUNBOOK.md
- **Requested action (not taken here):** renumber the promised runbook or point the plan at 16_LAB_PRODUCTION_RUNBOOK.md
- **Candidate act:** [`candidate_acts/observed_doc_drift_d7_acp_plan_dangling_doc_number.candidate.act.json`](candidate_acts/observed_doc_drift_d7_acp_plan_dangling_doc_number.candidate.act.json) — `sha256:ec89ce9215360049daad6a69e14615f79ac116c688d84f5eec3544cc6d32fccf`

### D8 — 13_DEVIN_WEB_LAB_INTEGRATION.md states Devin Web inventory counts (17 legacy playbooks, 19 mostly ActGraph-era knowledge notes) with no evidence reference

- **State:** ghost · **Severity:** medium · **Drift class:** `claim_without_evidence`
- **Docs affected:** `13_DEVIN_WEB_LAB_INTEGRATION.md:8`, `13_DEVIN_WEB_LAB_INTEGRATION.md:40-42`
- **Contradicted by:**
  - knowledge surfaced to this session is Lab-era, not ActGraph-era (9 Lab notes observed)
- **Evidence:**
  - playbook inventory could not be listed: devin_playbook_manage(list) returned HTTP 403 'Missing required permission org.devins.use'
  - 9 Lab-era knowledge notes were surfaced to this session (Lab No Fake Green, Devin Boundary, Verification & Critique, Formal Foundations, Field Completion Rules, Content vs Envelope, Process Catalog, Activation States, Security & Trust)
  - the doc cites no snapshot date or export for its counts
- **Requested action (not taken here):** attach a dated inventory export or mark the counts as an observation dated 2026-06-21; keep as Ghost until an export exists
- **Candidate act:** [`candidate_acts/observed_doc_drift_d8_devin_web_inventory_claims_unverified.candidate.act.json`](candidate_acts/observed_doc_drift_d8_devin_web_inventory_claims_unverified.candidate.act.json) — `sha256:f0eb5f10aeac66965ce50c2314ab943166b0638f9a7e631e398e7bbf78dbf116`

### D9 — Ledger claims cannot be verified: Supabase project ipfbjwhnhgbxoynqmfxz is INACTIVE, so lab_log drop state and logline_acts contents are unknown

- **State:** ghost · **Severity:** high · **Drift class:** `unverifiable_infrastructure_claim`
- **Docs affected:** `00_STRUCTURE.md:138`, `migrations/README.md (Current migrations table, status Pending)`, `13_DEVIN_WEB_LAB_INTEGRATION.md:66`
- **Evidence:**
  - supabase MCP get_project(ipfbjwhnhgbxoynqmfxz) returns status INACTIVE
  - supabase MCP execute_sql('select 1') fails: 'Connection terminated due to connection timeout' (3 attempts)
  - migrations/README.md marks 2026-06-21_drop_legacy_lab_log.sql as Pending; no applied-migration evidence exists in repo
- **Requested action (not taken here):** no action taken: restoring the project is an external effect requiring review; re-run this audit's ledger checks after the owner restores the project
- **Candidate act:** [`candidate_acts/observed_doc_drift_d9_ledger_unreachable_migration_state_unknown.candidate.act.json`](candidate_acts/observed_doc_drift_d9_ledger_unreachable_migration_state_unknown.candidate.act.json) — `sha256:394d006eeb4dfec037a57298d5704afb6659b218e0fa6fc377545bd5f18d6e55`

## Evidence closure candidate

[`candidate_acts/attached_doc_drift_audit_evidence.candidate.act.json`](candidate_acts/attached_doc_drift_audit_evidence.candidate.act.json) — `sha256:a4901a10be9115ee834927669c637a1c87909ca720661650a29913e8527cc728`

It cites every finding hash, hashes every artifact in this folder, and stays at `pending_completion` because the evidence store (`supabase:ipfbjwhnhgbxoynqmfxz`) is unavailable.

## Hash method

`content_hash = sha256(JCS(act))`, where JCS is RFC 8785-style canonical JSON: keys sorted, no insignificant whitespace, UTF-8. No floats appear in these records. Artifact hashes are `sha256` over file bytes as committed.

## Unknowns and next action

- Ledger contents, `lab_log` drop state, and whether these candidates already exist in memory: unknown while the supabase project is paused.
- Whether the `lab` CLI clock/executor code exists: unknown from this repo (D6).
- Devin Web playbook inventory: not readable by this session (HTTP 403 `org.devins.use`) (D8).
- Next action for the owner: review the candidates, decide D2 and D5 direction, then register with `lab` once the ledger is reachable.
