# Doc Drift Audit — 2026-07-20 (weekly)

Run folder = **operational evidence, not the ledger**. No record here is admitted.
Skill: `lab-doc-audit`. Read-first: `lab-read-first`. Playbook: `!lab-doc-audit`.
Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ec`.

## Mission

Detect stale docs, ActGraph-era terms in active docs, references to removed/deprecated processes,
claims without evidence, invented wiring, and **ECOSYSTEM.md status tags that disagree with repo
reality** — by comparing active docs against the current process layer (`09_processes/lab/`),
canonical rules (`00_STRUCTURE.md`, `12_TERMINOLOGY_TRANSITION.md`), and the actual
`Santo-Andre-Laboratory` GitHub org. **Findings are registered, not fixed.** No docs were changed.
**No auto-merge.**

## Where the corpus lives now (resolves last week's blocked audit)

The standalone `Santo-Andre-Laboratory/CORPUS` repo is gone (GET returns HTTP 404). The corpus was
consolidated into **`Santo-Andre-Laboratory/DOCS`**, which carries a top-level `CORPUS/` directory
(LAB_PACK.md, ECOSYSTEM.md, the `.devin/rules`, the `.agents/skills`, the playbooks). This resolves
the 2026-07-13 blocked-audit Ghost `GHOST-2026-07-13-01` ("CORPUS not accessible") — it was a
reorganization, not a lost repo. The audit therefore runs against DOCS. See F6.

## Work summary

- Read the read-first context + rules + process contracts (see `logs/audit_commands.md`).
- Re-verified last week's F1-F5 against the current HEAD (main unchanged since 2026-07-19; still
  only the initial commit `958b9ec`).
- Cross-referenced `ECOSYSTEM.md` status tags against the authenticated GitHub org repo listing.
- Registered one `memory-register` doc-audit request per finding, and one `evidence-closure`
  record per **confirmed** finding. The single non-confirmed finding (F5) is preserved as a **Ghost**.

## Findings

| # | Severity | Type | Confirmed | Status vs last week | Records |
|---|----------|------|-----------|---------------------|---------|
| F1 | high | stale doc / contradiction | yes | carried over, still open | memory-register + evidence-closure |
| F2 | high | stale snapshot / removed-process-as-active | yes | carried over, still open | memory-register + evidence-closure |
| F3 | medium | metadata vs body contradiction | yes | carried over, still open | memory-register + evidence-closure |
| F4 | high | invented wiring / fake green | yes | carried over, still open | memory-register + evidence-closure |
| F5 | low | claim without in-repo evidence | no (Ghost) | carried over, still open | memory-register only |
| F6 | medium | stale status tag / repo-reality drift | yes | **new** | memory-register + evidence-closure |

### F1 — Deprecated `public.lab_log` still presented as the canonical single ledger
Canonical (`00_STRUCTURE.md:138`, `06_CLI_FOUNDERS_GUIDE.md:21,282,288-298`, migration
`2026-06-21_drop_legacy_lab_log.sql`): single ledger is `public.logline_acts`; `lab_log` is
deprecated and will be dropped. Active docs still assert `lab_log` **is** the single
ledger/source of truth: `13_DEVIN_WEB_LAB_INTEGRATION.md:10,16,21,62,347-357,383`,
`01_UNIVERSAL_INBOX_V1.md:75,87,91`, `02_UNIVERSAL_INBOX_V2.md:79,109-112`,
`03_UNIVERSAL_INBOX_V3.md:7`, `04_DYNAMIC_PROJECTIONS.md:7`, `05_ATTENTION_FIELD.md:7`.
Doc 13 is internally contradictory (S66 admits deprecation).

### F2 — `CURRENT_RUNNABLE_PROCESSES.md` lists deprecated `devin_session` as runnable
`CURRENT_RUNNABLE_PROCESSES.md:17` lists `activate.devin_session.v1` as active and omits
`activate.route_to_devin.v1` (confirmed "NOT MENTIONED"). `PROCESS_CATALOG.md` marks devin-session
Deprecated ("Kept for audit only") and route-to-devin Active. The snapshot (frozen 2026-06-21) is
stale; it must be **regenerated**, not hand-edited (the file forbids manual edits).

### F3 — `devin-session.v1.md` frontmatter `status: active` vs Deprecated body
`processes/devin-session.v1.md:4` says `status: active`, but S19-25 and the catalog say Deprecated.
Likely upstream cause of F2 (a generator reading frontmatter would classify it runnable).

### F4 — Invented MCP write/effect wiring
`13_DEVIN_WEB_LAB_INTEGRATION.md:347-357` presents write/effect MCP tools as fact
(`lab.register_anything` "Inserts row", `lab.github_check` "calls GitHub API", etc.). But
`MCP_TOOLS.md:3,64-68` is a "design draft, not a running specification," and `HANDOFF.md:29-37,50`
says the real `lab mcp --read-only` exposes 5 read tools with "no write tools yet." Invented wiring.

### F5 — Unverifiable source-code line citations (Ghost)
Docs cite exact code lines (`src/main.rs:255`, `crates/lab-clock/src/time.rs`, etc.) that do not
exist in this repo (no `src/` or `crates/`). The CLI source lives in a separate repo not available
this session, so these may be accurate there. **Preserved as a Ghost — uncertainty, not falsehood.
No evidence in this repo. Not closed.**

### F6 — ECOSYSTEM.md GitHub source-home status tag is stale (new)
`ECOSYSTEM.md:102` tags the source/material home `[built]` as `Santo-Andre-Laboratory` **(CORPUS,
ATLAS)**. The authenticated org listing on 2026-07-20 returns **ATLAS, AUTOMATION, DOCS,
PROJECTIONS**, and `GET /repos/Santo-Andre-Laboratory/CORPUS` returns **404**. So the doc names a
repo that is no longer reachable and omits three that exist — including **DOCS**, the repo it now
lives in. Counter-evidence is **external** (GitHub API, captured in `logs/audit_commands.md`), not
an in-repo file:line contradiction; classification reflects that. ECOSYSTEM.md self-labels
"Material, not authority — a map," so this is a map/status drift, not a canon violation.

## Evidence used

In-repo file:line contradictions (F1-F4; see per-record `evidence_refs` / `counter_evidence_refs`),
the authenticated GitHub org listing (F6), and the command trace in `logs/audit_commands.md`.
Nothing external was fabricated.

## Risks / unknowns

- **F5** requires the `lab` CLI repo to confirm or refute; not accessible here.
- **F6** residual unknown: whether the CORPUS repo was deleted, renamed (redirect) into DOCS, or
  merely made inaccessible to this token. The token is an org member that sees the three private
  peers, so absence is meaningful, but this is not a formal deletion receipt.
- Line numbers pinned to commit `958b9ec`; re-verify if the repo moves.

## Next action (NOT taken here — register first, per playbook; NO auto-merge)

- Route the confirmed findings (F1-F4, F6) for doc-correction work under review (e.g. a
  `route-to-devin` envelope citing these content hashes). Do not fix docs silently.
- For F6, also consider updating ECOSYSTEM.md's repo list to `ATLAS, AUTOMATION, DOCS, PROJECTIONS`
  once the CORPUS→DOCS consolidation is confirmed by an owner.
- Resolve F5 by checking the CLI repo; close the Ghost only with real evidence.

## Content addressing

`content_hash = sha256(JCS(record without content_hash/id))`, JCS = `json.dumps(sort_keys=True,
separators=(',',':'), ensure_ascii=False)` UTF-8. Regenerate with `python3 gen_records.py`.
See `manifest.json` for the hash of every record. These are run-folder hashes, **not** admitted
ledger IDs.
