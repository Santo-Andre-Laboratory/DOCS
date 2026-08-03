# Doc Drift Audit — 2026-08-03 (weekly)

Run folder = **operational evidence, not the ledger**. No record here is admitted.
Skill: `lab-doc-audit`. Read-first: `lab-read-first`. Playbook: `!lab-doc-audit`.
Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ec`.

## Mission

Detect stale paths, invented wiring, claims without evidence, outdated commands, superseded
documents, and **status tags that disagree with reality** — by comparing active docs against the
current process layer (`09_processes/lab/`), canonical rules (`00_STRUCTURE.md`,
`12_TERMINOLOGY_TRANSITION.md`), the working tree itself, and the actual
`Santo-Andre-Laboratory` GitHub org. **Findings are registered, not fixed.** No docs were changed.
**No auto-merge.**

## Where the corpus lives

The standalone `Santo-Andre-Laboratory/CORPUS` repo still returns HTTP 404; the corpus lives inside
**`Santo-Andre-Laboratory/DOCS`** as a top-level `CORPUS/` directory. The audit therefore runs
against DOCS. See F6.

## Work summary

- Re-read rules + `CORPUS/AGENTS.md` + skills + last week's run folder
  (`CORPUS/audit/runs/2026-07-27_doc_drift_audit`, branch not merged — expected).
- `origin/main` is still only the initial commit `958b9ec`, unchanged since the 2026-07-27 run, so
  all prior line references still resolve; each F1-F8 was re-read at HEAD regardless. **No prior
  finding could be retired** — the repo did not move.
- Re-ran the GitHub org cross-reference (F6) and re-checked every `ECOSYSTEM.md` status tag; the
  door row `ECOSYSTEM.md:84` is split out this week as its own finding (**F9**, MCP half).
- Ran a repo-wide scan for backticked file paths that do not resolve in the working tree; it
  produced exactly one drift outside "Files to create" plan sections (**F10**).
- Registered one `memory-register` doc-audit record per finding, plus one `evidence-closure` record
  per **confirmed** finding. The one non-confirmed finding (F5) stays a **Ghost**.

## Findings

| # | Severity | Type | Confirmed | Status vs last week | Records |
|---|----------|------|-----------|---------------------|---------|
| F1 | high | stale doc / contradiction | yes | carried over, still open | memory-register + evidence-closure |
| F2 | high | stale snapshot / removed-process-as-active | yes | carried over, still open | memory-register + evidence-closure |
| F3 | medium | metadata vs body contradiction | yes | carried over, still open | memory-register + evidence-closure |
| F4 | high | invented wiring / fake green | yes | carried over, still open | memory-register + evidence-closure |
| F5 | low | claim without in-repo evidence | no (**Ghost**) | carried over, still open | memory-register only |
| F6 | medium | stale status tag / repo-reality drift | yes | carried over, still open | memory-register + evidence-closure |
| F7 | medium | stale status tag / planned-as-verified | yes | carried over, still open | memory-register + evidence-closure |
| F8 | low | stale index / unverified inventory | yes | carried over, still open | memory-register + evidence-closure |
| F9 | medium | stale status tag / fake green | yes | **new** | memory-register + evidence-closure |
| F10 | low | stale path / missing evidence | yes | **new** | memory-register + evidence-closure |

### F1 — Deprecated `public.lab_log` still presented as the canonical single ledger
Canon (`00_STRUCTURE.md:138`, `06_CLI_FOUNDERS_GUIDE.md:21,282,288-298`, migration
`2026-06-21_drop_legacy_lab_log.sql`): the single ledger is `public.logline_acts`; `lab_log` is
deprecated and will be dropped. Active docs still assert `lab_log` **is** the single ledger:
`13_DEVIN_WEB_LAB_INTEGRATION.md:10,16,21,62,347-357,383`, `01_UNIVERSAL_INBOX_V1.md:75,87,91`,
`02_UNIVERSAL_INBOX_V2.md:79,109-112`, `03_UNIVERSAL_INBOX_V3.md:7`,
`04_DYNAMIC_PROJECTIONS.md:7`, `05_ATTENTION_FIELD.md:7`. Doc 13 is internally contradictory
(S66 admits the deprecation). Note `CORPUS/ECOSYSTEM.md:33` already tags the ledger `[built]
(Supabase logline_acts)` — the map is right where doc 13 is wrong.

### F2 — `CURRENT_RUNNABLE_PROCESSES.md` lists deprecated `devin_session` as runnable
`CURRENT_RUNNABLE_PROCESSES.md:17` lists `activate.devin_session.v1` as active and omits
`activate.route_to_devin.v1` entirely. `PROCESS_CATALOG.md` marks devin-session Deprecated ("kept
for audit only") and route-to-devin Active. The snapshot is frozen at 2026-06-21T17:00:00Z and
self-forbids manual edits — it must be **regenerated**.

### F3 — `devin-session.v1.md` frontmatter `status: active` vs Deprecated body
`processes/devin-session.v1.md:4` says `status: active` while S19-25 and the catalog say Deprecated.
Likely the upstream cause of F2 (a generator reading frontmatter would classify it runnable).

### F4 — Invented MCP write/effect wiring
`13_DEVIN_WEB_LAB_INTEGRATION.md:347-357` presents write/effect MCP tools as fact
(`lab.register_anything` "Inserts row", `lab.github_check` "calls GitHub API", …), but
`MCP_TOOLS.md:3,64-68` is a "design draft, not a running specification" and `HANDOFF.md:29-37,50`
says the real `lab mcp --read-only` exposes 5 read tools with "no write tools yet".

### F5 — Unverifiable source-code line citations (Ghost)
Docs cite exact code lines (`src/main.rs:255`, `crates/lab-clock/src/time.rs`, …) that cannot exist
here (no `src/` or `crates/` in this repo). The CLI source is in a repo not reachable this session
(the org exposes only ATLAS, AUTOMATION, DOCS, PROJECTIONS). **Preserved as a Ghost — uncertainty,
not falsehood. Not closed.**

### F6 — `ECOSYSTEM.md` GitHub source-home status tag is stale
`ECOSYSTEM.md:102` tags the source/material home `[built]` as `Santo-Andre-Laboratory` **(CORPUS,
ATLAS)**. The authenticated org listing on 2026-08-03 again returns **ATLAS, AUTOMATION, DOCS,
PROJECTIONS**, and `GET /repos/Santo-Andre-Laboratory/CORPUS` again returns **404**. The doc names
an unreachable repo and omits three that exist — including **DOCS**, the repo it lives in.
Counter-evidence is **external** (GitHub API, captured in `logs/audit_commands.md`).

### F7 — `ECOSYSTEM.md:85` tags `Devin (ACP)` as `[built]` / "installed and proven"
`[built]` is defined at `ECOSYSTEM.md:7` as "runs today", but every other doc puts the Lab's ACP
agent in the future: `14_LAB_ACP_AGENT_PLAN.md:249-264` lists `lab-acp/src/main.rs` under **"Files
to create"**, `:289` still asks "ACP agent: build now or defer?", `15_LAB_CLOCK.md:248-250` is
"Phase 4: ACP agent", and `HANDOFF.md:57` says "Eventually build `lab-acp`". The config paths that
plan names (`CORPUS/configs/acp/registry.json`, `launchd/`, `lab-scheduler.env.template`) still do
not exist — `CORPUS/configs/` holds only `agent-plugin/`. Planned state presented as verified state.

### F8 — `00_STRUCTURE.md` index is stale / inventory claim unverified
The index tree (`:10-26`, `:90-124`) never mentions `17_LAB_FOUNDERS_GUIDE.md` or `HANDOFF.md`,
both of which exist at the repo root and are used as canon/counter-evidence elsewhere. `:3` claims
"309 arquivos úteis. Sem `.DS_Store`. Sem lixo." while `git ls-files` still reports **313** tracked
files, including `test_hello.txt` (content: `hello`).

### F9 — `ECOSYSTEM.md:84` tags the whole `CLI / HTTP / MCP / ACP` door row `[built]` (new)
The row claims all four adapters "converge on the one gate" and **run today**. Two are not
evidenced: ACP (F7) and the MCP **write** path — `HANDOFF.md:50` states plainly "The MCP server is
read-only; no write tools yet", `HANDOFF.md:29-37` enumerates the five read tools that actually
exist (`lab.read`, `lab.tail`, `lab.clock_now`, `lab.budget`, `lab.queue`), and
`09_processes/lab/MCP_TOOLS.md:3` calls itself "a design draft, not a running specification" with
open questions unresolved at `:64-68`. A door that cannot carry candidates *in* is not the door the
row advertises. Split out from F7 because it has independent counter-evidence and a different
remediation (honest tag: `[partial]`). The **HTTP** door is *not* part of this finding — this repo
carries no evidence either way, and absence of assessment is not a finding.
F9 is the status tag that blesses the invented table in F4.

### F10 — Doc 13's MCP table cites a contract file that does not exist (new)
`13_DEVIN_WEB_LAB_INTEGRATION.md:355` wires `lab.projection_build` "per `projection-build.v1.md`",
but `09_processes/lab/processes/` contains no such file (10 contracts: TEMPLATE, devin-session,
evidence-closure, github-check, memory-register, notification, research-experiment, route-to-devin,
schedule-target, worker-run) and `PROCESS_CATALOG.md:55-60` classifies `projection-build.v1` as
**Draft** — "exists in design but not yet implemented or activated". A repo-wide dangling-path scan
found no other unresolved backticked path outside "Files to create" plan sections. Distinct from F4:
this survives any fix that only corrects the `lab_log` sink.

## Evidence used

In-repo file:line contradictions (F1-F4, F7-F10), the authenticated GitHub org listing (F6, and
corroborating F5), the working-tree file/dangling-path listings (F8, F10), and the command trace in
`logs/audit_commands.md`. Nothing external was fabricated. No command was claimed unless run.

## Risks / unknowns

- **F5** still requires the `lab` CLI repo to confirm or refute; not reachable here.
- **F6** residual unknown: whether CORPUS was deleted, renamed into DOCS, or merely hidden from this
  token. Absence is meaningful (org member sees the private peers) but is not a deletion receipt.
- **F7/F9** residual unknown: an ACP agent or a write-capable MCP build may exist outside this repo
  (lab-8gb, private CLI repo). Both findings are scoped to "no in-repo evidence for a `[built]`
  tag"; an owner can close either with an external receipt.
- **Process observation, not a finding:** branch `devin/1785711977-doc-drift-audit` (2026-08-02)
  registered a parallel doc-drift audit under `09_processes/lab/audits/2026-08-02_doc_drift/`
  instead of this lineage's `CORPUS/audit/runs/<date>_doc_drift_audit/`. Neither branch is merged,
  so nothing on `main` is affected and no doc claim drifted — but two audit locations with different
  finding IDs is a run-folder-standard question for an owner, not something this audit resolves.
- `14_LAB_ACP_AGENT_PLAN.md:264` plans a runbook named `15_LAB_SCHEDULER_OPERATIONS.md` while slot
  `15_` is already taken by `15_LAB_CLOCK.md`. Not registered: it is planned state, correctly
  labelled as such. Noted so a future doc creation does not collide.
- Line numbers are pinned to `958b9ec`; re-verify if the repo moves.

## Next action (NOT taken here — register first, per playbook; NO auto-merge)

- Route the confirmed findings (F1-F4, F6-F10) for doc-correction work **under review** (e.g. a
  `route-to-devin` envelope citing these content hashes). Do not fix docs silently.
- F2 specifically needs the snapshot **regenerated** from `PROCESS_CATALOG.md` after F3 is fixed.
- F6/F7/F9 need an owner decision: correct the repo list to `ATLAS, AUTOMATION, DOCS, PROJECTIONS`,
  and downgrade the ACP / door tags to `[partial]`/`[missing]` or attach an external receipt.
- F8: regenerate the structural index; route removal of `test_hello.txt` for review.
- F10: drop the row or mark it Draft until a `projection-build.v1` contract exists.
- F5: check the CLI repo; close the Ghost only with real evidence.
- Nothing here is admitted; nothing was fixed; **do not merge this branch automatically**.

## Content addressing

`content_hash = sha256(JCS(record without content_hash/id))`, JCS = `json.dumps(sort_keys=True,
separators=(',',':'), ensure_ascii=False)` UTF-8. Regenerate with `python3 gen_records.py`.
See `manifest.json` for the hash of every record. These are run-folder hashes, **not** admitted
ledger IDs.
