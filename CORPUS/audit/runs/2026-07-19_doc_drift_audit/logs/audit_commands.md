# Audit command trace — 2026-07-19 doc drift audit

Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ec`. All commands read-only.

## Context read (skill: lab-read-first, lab-doc-audit)

- `00_STRUCTURE.md` (rule 10: single ledger = `public.logline_acts`; `_archive/` = legacy)
- `12_TERMINOLOGY_TRANSITION.md` (ActGraph → Lab term map; what stays historical)
- `09_processes/lab/PROCESS_CATALOG.md` (route-to-devin = Active; devin-session = Deprecated)
- `09_processes/lab/{REGISTER_DOCTRINE,CURRENT_RUNNABLE_PROCESSES,MCP_TOOLS}.md`
- `09_processes/lab/processes/{memory-register,evidence-closure,devin-session}.v1.md`
- `HANDOFF.md`, `06_CLI_FOUNDERS_GUIDE.md`

## Searches (ripgrep)

```
rg -n 'ActGraph|actgraph'            # 6 files; active hits in 13, 15 (+ historical/_archive)
rg -n 'lab_log|lab-log'              # 53 hits; lab_log-as-canonical in 01,02,03,04,05,13
rg -n 'devin.session|devin_session'  # devin_session as active in CURRENT_RUNNABLE_PROCESSES:17
```

## Structural checks

```
find . -name main.rs ; find . -type d -name crates   # both empty: no CLI source in this repo
git rev-parse HEAD                                     # 958b9ec
```

## Interpretation basis

- `_archive/actgraph-era/*` and docs explicitly marked legacy are OUT OF SCOPE (allowed to keep
  ActGraph terminology per 12_TERMINOLOGY_TRANSITION.md §"What stays in historical documents").
- Drift = ACTIVE (non-archive) doc contradicting the current process layer / canonical rule,
  or asserting wiring/claims not evidenced in this repo.
