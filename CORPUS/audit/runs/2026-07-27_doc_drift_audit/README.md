# Doc Drift Audit — 2026-07-27 (weekly)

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

- Re-read rules + `AGENTS.md` + skills + last week's run folder
  (`CORPUS/audit/runs/2026-07-20_doc_drift_audit`, branch not merged — expected).
- `origin/main` is still only the initial commit `958b9ec`, unchanged since the 2026-07-20 run, so
  all prior line references still resolve; each F1-F6 was re-read at HEAD regardless.
- Cross-referenced **all** `ECOSYSTEM.md` status tags against repo reality (GitHub org API + working
  tree), which produced one new confirmed finding (F7) beyond last week's F6.
- Cross-checked `00_STRUCTURE.md` as an index against the actual tracked files (F8).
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
| F7 | medium | stale status tag / planned-as-verified | yes | **new** | memory-register + evidence-closure |
| F8 | low | stale index / unverified inventory | yes | **new** | memory-register + evidence-closure |

Nothing was fixed or closed as remediated this week; no prior finding could be retired because the
repo did not move.

### F1 — Deprecated `public.lab_log` still presented as the canonical single ledger
Canon (`00_STRUCTURE.md:138`, `06_CLI_FOUNDERS_GUIDE.md:21,282,288-298`, migration
`2026-06-21_drop_legacy_lab_log.sql`): the single ledger is `public.logline_acts`; `lab_log` is
deprecated and will be dropped. Active docs still assert `lab_log` **is** the single
ledger: `13_DEVIN_WEB_LAB_INTEGRATION.md:10,16,21,62,347-357,383`,
`01_UNIVERSAL_INBOX_V1.md:75,87,91`, `02_UNIVERSAL_INBOX_V2.md:79,109-112`,
`03_UNIVERSAL_INBOX_V3.md:7`, `04_DYNAMIC_PROJECTIONS.md:7`, `05_ATTENTION_FIELD.md:7`.
Doc 13 is internally contradictory (S66 admits the deprecation).

### F2 — `CURRENT_RUNNABLE_PROCESSES.md` lists deprecated `devin_session` as runnable
`CURRENT_RUNNABLE_PROCESSES.md:17` lists `activate.devin_session.v1` as active and omits
`activate.route_to_devin.v1` entirely. `PROCESS_CATALOG.md` marks devin-session Deprecated ("kept
for audit only") and route-to-devin Active. The snapshot is frozen at 2026-06-21 and self-forbids
manual edits — it must be **regenerated**.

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
ATLAS)**. The authenticated org listing on 2026-07-27 returns **ATLAS, AUTOMATION, DOCS,
PROJECTIONS**, and `GET /repos/Santo-Andre-Laboratory/CORPUS` returns **404**. The doc names an
unreachable repo and omits three that exist — including **DOCS**, the repo it lives in.
Counter-evidence is **external** (GitHub API, captured in `logs/audit_commands.md`).

### F7 — `ECOSYSTEM.md:85` tags `Devin (ACP)` as `[built]` / "installed and proven" (new)
`[built]` is defined at `ECOSYSTEM.md:7` as "runs today". But every other doc puts the Lab's ACP
agent in the future: `14_LAB_ACP_AGENT_PLAN.md:249-264` lists `lab-acp/src/main.rs` under **"Files
to create"**, `:289` still asks "ACP agent: build now or defer to Phase 3?", `15_LAB_CLOCK.md:248-250`
is "Phase 4: ACP agent — Build `lab-acp`", `:278` says a limitation "will be fixed when the ACP
agent is built", and `HANDOFF.md:57` says "Eventually build `lab-acp`". The config paths that plan
names (`CORPUS/configs/acp/registry.json`, `launchd/`, `lab-scheduler.env.template`) do not exist —
`CORPUS/configs/` holds only `agent-plugin/`. This is planned state presented as verified state.
Acknowledged ambiguity: "Devin (ACP)" might mean "Devin Desktop (which supports ACP) is installed"
rather than "the Lab ACP agent is built"; either reading advertises capability the repo does not
evidence, so it is registered as a status-tag drift, not as a lie.

### F8 — `00_STRUCTURE.md` index is stale / inventory claim unverified (new)
The index tree (`:10-26`, `:90-124`) never mentions `17_LAB_FOUNDERS_GUIDE.md` or `HANDOFF.md`,
both of which exist at the repo root and are used as canon/counter-evidence elsewhere (F4 cites
HANDOFF.md). `:3` claims "309 arquivos úteis. Sem `.DS_Store`. Sem lixo." while `git ls-files`
reports **313** tracked files, including `test_hello.txt` (content: `hello`, present since the
initial commit). Low severity — an index lagging behind causes no wrong wiring — but it hides two
documents the rest of the corpus depends on. The count gap may reflect a different counting rule
("úteis" vs tracked); the omissions do not.

## Evidence used

In-repo file:line contradictions (F1-F4, F7, F8), the authenticated GitHub org listing (F6, and
corroborating F5), the working-tree file listing (F8), and the command trace in
`logs/audit_commands.md`. Nothing external was fabricated. No command was claimed unless run.

## Risks / unknowns

- **F5** still requires the `lab` CLI repo to confirm or refute; not reachable here.
- **F6** residual unknown: whether CORPUS was deleted, renamed into DOCS, or merely hidden from this
  token. Absence is meaningful (org member sees the private peers) but is not a deletion receipt.
- **F7** residual unknown: whether an ACP agent exists outside this repo (e.g. on lab-8gb or in a
  private CLI repo). The finding is scoped to "no in-repo evidence for a `[built]` tag"; an owner
  could close it with an external receipt.
- Line numbers are pinned to `958b9ec`; re-verify if the repo moves.

## Next action (NOT taken here — register first, per playbook; NO auto-merge)

- Route the confirmed findings (F1-F4, F6-F8) for doc-correction work **under review** (e.g. a
  `route-to-devin` envelope citing these content hashes). Do not fix docs silently.
- F2 specifically needs the snapshot **regenerated** from `PROCESS_CATALOG.md` after F3 is fixed.
- F6/F7 need an owner decision: correct the repo list to `ATLAS, AUTOMATION, DOCS, PROJECTIONS`, and
  downgrade the ACP tag to `[partial]`/`[missing]` or attach an external receipt.
- F8: regenerate the structural index; route removal of `test_hello.txt` for review.
- F5: check the CLI repo; close the Ghost only with real evidence.

## Content addressing

`content_hash = sha256(JCS(record without content_hash/id))`, JCS = `json.dumps(sort_keys=True,
separators=(',',':'), ensure_ascii=False)` UTF-8. Regenerate with `python3 gen_records.py`.
See `manifest.json` for the hash of every record. These are run-folder hashes, **not** admitted
ledger IDs.
