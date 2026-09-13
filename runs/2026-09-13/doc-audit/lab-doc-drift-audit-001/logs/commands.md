# Commands run — doc drift audit 2026-09-13

Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ec` (only commit). Audit executed by Devin session
`6b9a75f1dd6b4ddbab0ff03dd10fe089`.

| # | Command / tool | Result (summary) |
|---|---|---|
| 1 | `find . -type f -not -path './.git/*' \| wc -l` | `313` (00_STRUCTURE.md claims 309) |
| 2 | `rg -n -i 'actgraph\|\bgate\b\|satellite compan\|bell\|antenna' --glob '!_archive/**' --glob '!external/**' --glob '!CORPUS/**'` | Hits in 10_research/fronts/*/profile.md (10x), CARD_LENS.md, 04, 05, 15, 16, HANDOFF.md |
| 3 | `rg -n 'devin_session\|devin-session' --glob '!_archive/**' --glob '!external/**'` | CURRENT_RUNNABLE_PROCESSES.md:17 lists it active; examples/research-experiment.route-to-devin.md:63 uses `activate.devin_session.v1` |
| 4 | `ls cli crates` | both: No such file or directory |
| 5 | `ls CORPUS/configs CORPUS/configs/launchd` | configs contains only `agent-plugin`; launchd does not exist |
| 6 | `rg -n 'lab_log' --glob '!external/**' --glob '!_archive/**'` | 01_UNIVERSAL_INBOX_V1.md (7 hits), 02_UNIVERSAL_INBOX_V2.md (2), 13_DEVIN_WEB_LAB_INTEGRATION.md (2) |
| 7 | `cat test_hello.txt` | `hello` |
| 8 | `git_list_repos(filter_name="meu")` | No repositories found |
| 9 | `list_knowledge_notes` | 24 notes; 16 named `Lab *` (Lab-era) |
| 10 | `supabase.get_project(id=ipfbjwhnhgbxoynqmfxz)` | `"status":"INACTIVE"` |
| 11 | `supabase.list_tables(project_id=ipfbjwhnhgbxoynqmfxz, schemas=[public])` | `Connection terminated due to connection timeout` |
| 12 | `node external/LogLine-Foundation/conformance/tools/verify-receipt.mjs --fill <each candidate>` then `verify-receipt.mjs <each>` | 10/10 `✓ receipt OK` |

Not run: `lab` CLI (not installed on this box; no `cli/` in repo). No write was attempted against the ledger (MCP is `--read-only`; project INACTIVE).
