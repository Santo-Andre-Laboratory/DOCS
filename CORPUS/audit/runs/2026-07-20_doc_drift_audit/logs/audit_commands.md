# Audit command trace — 2026-07-20 weekly doc drift audit

Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ec` (main; only the initial commit).
All commands run read-only. No docs were changed. Nothing admitted.

## Context / read-first

- Loaded rules: `CORPUS/.devin/rules/{lab-law,no-fake-green,devin-boundary,canon-boundary,security}.md`, `CORPUS/AGENTS.md`.
- Skills: `lab-read-first`, `lab-doc-audit`. Playbook: `!lab-doc-audit`.
- Prior run reviewed: `CORPUS/audit/runs/2026-07-19_doc_drift_audit/` (F1-F5).

## Repo reality — GitHub org listing (evidence for F6)

```
$ curl -s -H "Authorization: token $GH_PAT" \
    "https://api.github.com/orgs/Santo-Andre-Laboratory/repos?per_page=100&type=all" | grep full_name/archived
  Santo-Andre-Laboratory/ATLAS        archived=false
  Santo-Andre-Laboratory/AUTOMATION   archived=false
  Santo-Andre-Laboratory/DOCS         archived=false
  Santo-Andre-Laboratory/PROJECTIONS  archived=false

$ curl -s -o /dev/null -w "%{http_code}" -H "Authorization: token $GH_PAT" \
    https://api.github.com/repos/Santo-Andre-Laboratory/CORPUS
  404
```

Token identity: org member (`danvoulez`) who can see the three private peers, so absence of a
CORPUS repo in the listing is meaningful. This DOCS repo carries a top-level `CORPUS/` directory —
the former CORPUS corpus was consolidated here. This also resolves last week's blocked-audit Ghost
`GHOST-2026-07-13-01` ("CORPUS repository not accessible").

## F1 — lab_log still presented as canonical single ledger

```
$ grep -rn "lab_log" 13_DEVIN_WEB_LAB_INTEGRATION.md 01_UNIVERSAL_INBOX_V1.md 06_CLI_FOUNDERS_GUIDE.md 00_STRUCTURE.md
  13_..._INTEGRATION.md:10  single ledger ... table public.lab_log ... canonical memory
  13_..._INTEGRATION.md:16  Supabase lab_log table remains the single source of Lab memory
  13_..._INTEGRATION.md:21  consult lab_log ... write back to lab_log
  13_..._INTEGRATION.md:66  (counter) lab_log is now deprecated and will be removed
  06_CLI_FOUNDERS_GUIDE.md:21,282,288-298  single ledger = public.logline_acts; lab_log deprecated
  00_STRUCTURE.md:138  ledger único é public.logline_acts ... lab_log foi descontinuada
$ sed -n '1,12p' migrations/2026-06-21_drop_legacy_lab_log.sql   # IRREVERSIBLE drop of public.lab_log
```

## F2 — CURRENT_RUNNABLE lists deprecated devin_session, omits route_to_devin

```
$ sed -n '3,17p' 09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md
  "Generated snapshot, not source of truth." / "Generated at: 2026-06-21T17:00:00Z"
  :17 | activate.devin_session.v1 | ... | active |
$ grep -n "route_to_devin" 09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md
  NOT MENTIONED
$ grep -n "route_to_devin\|devin_session\|Deprecated" 09_processes/lab/PROCESS_CATALOG.md
  :20 activate.route_to_devin.v1 (Active)
  :70 activate.devin_session.v1  :71 Superseded by activate.route_to_devin.v1. Kept for audit only.
```

## F3 — devin-session.v1.md frontmatter status: active

```
$ sed -n '1,8p' 09_processes/lab/processes/devin-session.v1.md
  status: active            # contradicts Deprecated body S19-25 + catalog
```

## F4 — invented MCP write/effect wiring

```
$ sed -n '347,357p' 13_DEVIN_WEB_LAB_INTEGRATION.md   # tool table asserts write wiring as fact
$ sed -n '1,5p;64,68p' 09_processes/lab/MCP_TOOLS.md  # "design draft, not a running specification" + open questions
$ sed -n '29,50p' HANDOFF.md                          # real `lab mcp --read-only` = 5 read tools, "no write tools yet"
```

## F5 — unverifiable source-line citations (Ghost, carried over)

```
$ ls src crates 2>/dev/null    # neither exists in DOCS@958b9ec
  (none)
```
Docs cite `src/main.rs:255`, `crates/lab-clock/src/time.rs`, etc. — the `lab` CLI source is in a
separate repo not available this session. Preserved as a Ghost (uncertainty, not falsehood).

## Regenerate records

```
$ python3 gen_records.py   # writes records/*.act.json + manifest.json (content-addressed)
```
