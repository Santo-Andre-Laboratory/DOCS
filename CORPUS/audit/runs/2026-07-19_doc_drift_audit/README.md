# Doc Drift Audit — 2026-07-19

Run folder = **operational evidence, not the ledger**. No record here is admitted.
Skill: `lab-doc-audit`. Read-first: `lab-read-first`. Playbook: `!lab-doc-audit`.
Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ec`.

## Mission

Detect stale docs, ActGraph-era terms in active docs, references to removed/deprecated
processes, claims without evidence, and invented wiring — by comparing active docs against the
current process layer (`09_processes/lab/`) and canonical rules (`00_STRUCTURE.md`,
`12_TERMINOLOGY_TRANSITION.md`). **Findings are registered, not fixed.** No docs were changed.

## Work summary

- Read the read-first context + process contracts (see `logs/audit_commands.md`).
- Searched for ActGraph terms, `lab_log`, and deprecated-process references.
- Scoped out `_archive/` and explicitly-legacy docs (allowed to keep old terminology per
  `12_TERMINOLOGY_TRANSITION.md`).
- Registered one `memory-register` doc-audit request per finding, and one `evidence-closure`
  record per **confirmed** finding. The single non-confirmed finding is preserved as a **Ghost**.

## Findings

| # | Severity | Type | Confirmed | Records |
|---|----------|------|-----------|---------|
| F1 | high | stale doc / contradiction | yes | memory-register + evidence-closure |
| F2 | high | stale snapshot / removed-process-as-active | yes | memory-register + evidence-closure |
| F3 | medium | metadata vs body contradiction | yes | memory-register + evidence-closure |
| F4 | high | invented wiring / fake green | yes | memory-register + evidence-closure |
| F5 | low | claim without in-repo evidence | no (Ghost) | memory-register only |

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
`activate.route_to_devin.v1`. `PROCESS_CATALOG.md` marks devin-session Deprecated and
route-to-devin Active. The snapshot (frozen 2026-06-21) is stale; it must be **regenerated**, not
hand-edited (the file forbids manual edits).

### F3 — `devin-session.v1.md` frontmatter `status: active` vs Deprecated body
`processes/devin-session.v1.md:4` says `status: active`, but S19-25 and the catalog say Deprecated.
Likely upstream cause of F2 (a generator reading frontmatter would classify it runnable).

### F4 — Invented MCP write/effect wiring
`13_DEVIN_WEB_LAB_INTEGRATION.md:347-357` presents write/effect MCP tools as fact
(`lab.register_anything` "Inserts row", `lab.github_check` "calls GitHub API", etc.). But
`MCP_TOOLS.md:3,64-68` is a "design draft, not a running specification," and `HANDOFF.md:29-37,50`
says the real `lab mcp --read-only` exposes 5 read tools with "no write tools yet." Invented wiring.

### F5 — Unverifiable source-code line citations (Ghost)
Docs cite exact code lines (`src/main.rs:255`, `main.rs:1673/...`, `crates/lab-clock/src/time.rs`)
that do not exist in this repo (no `src/` or `crates/`). The CLI source lives in a separate repo not
available this session, so these may be accurate there. **Preserved as a Ghost — uncertainty, not
falsehood. No evidence in this repo. Not closed.**

## Evidence used

In-repo file:line contradictions (see per-record `evidence_refs` / `counter_evidence_refs`) and the
command trace in `logs/audit_commands.md`. Nothing external was fabricated.

## Risks / unknowns

- F5 requires the `lab` CLI repo to confirm or refute; not accessible here.
- Line numbers pinned to commit `958b9ec`; re-verify if the repo moves.

## Next action (NOT taken here — register first, per playbook)

- Route the confirmed findings (F1-F4) for doc-correction work under review (e.g. a
  `route-to-devin` envelope citing these content hashes). Do not fix docs silently.
- Resolve F5 by checking the CLI repo; close the Ghost only with real evidence.

## Content addressing

`content_hash = sha256(JCS(record without content_hash/id))`, JCS = `json.dumps(sort_keys=True,
separators=(',',':'), ensure_ascii=False)` UTF-8. Regenerate with `python3 gen_records.py`.
See `manifest.json` for the hash of every record. These are run-folder hashes, **not** admitted
ledger IDs.
