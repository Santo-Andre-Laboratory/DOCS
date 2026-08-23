# DOC-AUDIT-2026-08-23 — Lab Doc Drift Audit

Run folder per `CORPUS/run_folder_standard/RUN_FOLDER_STANDARD.md`. This is operational evidence, not the ledger. `candidate_acts/` holds proposed material, not admitted truth.

- Program: `doc-audit`
- Task id: `DOC-AUDIT-2026-08-23`
- Target process contracts: `activate.memory_register.v1` (one candidate per finding), `activate.evidence_closure.v1` (run closure)
- Subject: `Santo-Andre-Laboratory/DOCS` @ `958b9ec` — the repo its own docs call `Meu-Lab`
- Ledger: `public.logline_acts` @ Supabase `ipfbjwhnhgbxoynqmfxz` — **unreachable this run**

## Question

Where do the docs in this repo contradict the current process layer, carry ActGraph-era terms as live doctrine, reference removed processes, claim wiring that does not exist, or assert state without evidence?

## Hypothesis

Drift concentrates where the process layer was renormalized (`route_to_devin` superseding `devin_session`, `lab_log` superseding into `logline_acts`) and at the boundary between what the Devin Web integration design *proposes* and what exists.

## Method

Read Tier 0/1 doctrine, then compare active docs (`_archive/` excluded per `00_STRUCTURE.md` rule 9) against contract frontmatter, `PROCESS_CATALOG.md` and `CURRENT_RUNNABLE_PROCESSES.md`; four mechanical sweeps (path resolution, process status agreement, date/staleness indicators, numeric self-claims); existence checks for every referenced repo, path and process id; targeted `grep -n` confirmation of each cited line. Read-only throughout.

## Evidence plan vs. what was obtained

| Planned | Obtained |
|---|---|
| `file:line` for every finding | yes — every finding cites confirmed lines |
| existence checks for referenced paths/repos/ids | yes |
| ledger state + registration of findings | **no** — project `INACTIVE`, all queries timed out, `lab` CLI absent |
| Devin Web playbook/automation inventory | **no** — HTTP 403, missing `org.devins.use` |

## Result

9 findings: 2 high (`D-01` process-layer deprecation not honored, `D-02` wrong single ledger declared), 4 medium (`D-03` unbacked generation pipeline, `D-04` automations wired to a nonexistent repo, `D-05` stale knowledge-base state, `D-06` absent CLI source layer with three incompatible sizes), 3 low (`D-07` stale structure map, `D-08` inconsistent draft-process identity, `D-09` unrebased vendored paths). Full write-up: `artifacts/report.md`.

## Contents

| Path | What it is |
|---|---|
| `artifacts/report.md` | the audit write-up, one section per finding, every claim cited |
| `candidate_acts/` | 9 `memory-register` doc-audit candidates + 1 `evidence-closure` candidate, `hashes.json` |
| `output/score.json` | scorecard |
| `output/invariant_report.json` | verifier output — 13 invariants, 3 violated, 1 not met |
| `output/critic.json` | critic output — unsupported claims, invented wiring, fake green, Ghosts, and a critique of this run |
| `output/final_state.json`, `output/replay_hash.txt` | end state and replay digest |
| `logs/run.log`, `logs/evidence/` | commands, outcomes, and the raw sweep output |
| `trace/trace.logline.jsonl` | local trace, not ledger |
| `admission/` | admitted (empty), rejected (empty), pending (10) |

## Claim ladder

- **Confirmed** (repo-internal contradiction or existence check): D-01, D-02, D-03, D-04, D-06, D-07, D-08, D-09.
- **Confirmed against a live external surface**, not a repo artifact: D-05 (knowledge listing read this session).
- **Ghost / preserved uncertainty**: whether `Santo-Andre-Laboratory/CORPUS` exists privately; which CLI line count is current; the implementation state of the proposed playbooks/automations/schedules; whether an evidence store is available.

## Stop / next rule

Stop at registration: findings are registered before any fix (audit playbook rule 6). Registration could not complete, so the run stops with 10 candidates pending and **no doc modified**. Next: restore project `ipfbjwhnhgbxoynqmfxz` and install `lab`, register the candidates, then open one doc-fix PR per finding — D-01, D-02, D-03 first, since those are the ones that mislead an evaluator or operator at doctrine level.

## Decision path

Fixing the docs during the audit was rejected (rule 6). Writing the candidates into `logline_acts` through the Supabase MCP server was rejected: it would bypass the `lab` CLI, which `00_STRUCTURE.md` rule 10 makes the only ledger I/O path, and create a second write path. Asserting the unverifiable Devin Web state in either direction was rejected in favor of Ghosts.

## Environment capture

Devin session `36ee189780694a188401c86351ce01eb`; checkout `/home/ubuntu/repos/DOCS` @ `958b9ec`, clean before this run; ledger unreachable (`INACTIVE`); `lab` CLI not installed; Devin playbook API 403. Commands and outputs: `logs/run.log`.

## Deviations from the run folder standard

- No `sandbox_provision.act.json`: no sandbox was provisioned; the audit ran directly in the session workspace. Not fabricated.
- `input/fixture_acts.json` is empty — a read-only doc audit consumes no fixture Acts; `input/source_refs.json` carries the pointers instead.
- `trace/trace.logline.jsonl` is local trace only, never ledger.
- `output/replay_hash.txt` covers the deterministic mechanical sweeps; the two external-surface reads (ledger, knowledge listing) are not replayable from this folder.
