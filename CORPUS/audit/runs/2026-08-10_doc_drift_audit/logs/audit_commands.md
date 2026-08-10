# Command trace — 2026-08-10 doc drift audit

Every command below was actually run in this session. Output is quoted as returned (elided where
long, marked `…`). Nothing here is claimed that was not observed.

## Repo state

```bash
$ git clone https://github.com/Santo-Andre-Laboratory/DOCS.git
$ git -C DOCS log --oneline -1
958b9ec Initial commit: Santo Andre Laboratory canonical documentation
$ git -C DOCS ls-files | wc -l
313
```

`origin/main` still carries only the initial commit `958b9ec`, unchanged since the 2026-07-20 run —
so every line reference from prior runs still resolves. Each carried finding was re-read anyway.

Prior audit branches inspected (not merged, as expected):
`origin/devin/1785776686-weekly-doc-drift-audit-2026-08-03` (this lineage, F1-F10) and
`origin/devin/1786316993-doc-drift-audit` (parallel lineage, 2026-08-09, DRIFT-001…009 + GHOST-001).

## GitHub org cross-reference (F6, F11; corroborates F5)

```bash
$ curl -s -H "Authorization: token $GH_PAT" \
    https://api.github.com/orgs/Santo-Andre-Laboratory/repos?per_page=100 | grep '"full_name"'
    "full_name": "Santo-Andre-Laboratory/ATLAS",
    "full_name": "Santo-Andre-Laboratory/AUTOMATION",
    "full_name": "Santo-Andre-Laboratory/DOCS",
    "full_name": "Santo-Andre-Laboratory/PROJECTIONS",

$ curl -s -o /dev/null -w "%{http_code}\n" -H "Authorization: token $GH_PAT" \
    https://api.github.com/repos/Santo-Andre-Laboratory/CORPUS
404

$ curl -s -o /dev/null -w "%{http_code}\n" -H "Authorization: token $GH_PAT" \
    https://api.github.com/repos/Santo-Andre-Laboratory/Meu-Lab
404
```

The token is an org member (it sees the private peers), so absence is meaningful — but it is not a
deletion receipt. See "Risks / unknowns" in README.md.

## Carried findings, re-read at HEAD

```bash
$ sed -n '8,25p;60,66p;345,360p' 13_DEVIN_WEB_LAB_INTEGRATION.md     # F1, F4, F10
$ sed -n '7p' 03_UNIVERSAL_INBOX_V3.md 04_DYNAMIC_PROJECTIONS.md 05_ATTENTION_FIELD.md
**Ledger:** Supabase project `ipfbjwhnhgbxoynqmfxz`, table `public.lab_log`.
**Ledger:** Supabase `lab_log`, rows JCS-RFC8785-canonicalized + sha256 (`store_object`, `src/main.rs:255`).
**Ledger:** Supabase `lab_log`, admitted rows JCS-RFC8785-canonicalized + sha256.
$ sed -n '138p' 00_STRUCTURE.md                                       # counter-evidence: logline_acts
$ sed -n '10,25p' 09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md      # F2: devin_session listed active
$ sed -n '1,8p' 09_processes/lab/processes/devin-session.v1.md        # F3: status: active
$ sed -n '50,75p' 09_processes/lab/PROCESS_CATALOG.md                 # Draft + Deprecated sections
$ sed -n '1,10p;80,105p' CORPUS/ECOSYSTEM.md                          # F6, F7, F9 status tags
$ sed -n '25,60p' HANDOFF.md                                          # F4/F9 counter-evidence
$ grep -n "17_LAB_FOUNDERS_GUIDE\|HANDOFF" 00_STRUCTURE.md            # F8: no hits
$ sed -n '3p' 00_STRUCTURE.md
309 arquivos úteis. Sem `.DS_Store`. Sem lixo.
$ ls 09_processes/lab/processes                                       # F10: no projection-build.v1.md
```

F5 (Ghost) citations re-checked and still unresolvable in this repo:

```bash
$ grep -rn "src/main.rs:\|crates/" --include=*.md . | grep -v ./_archive | grep -v ./external
./03_UNIVERSAL_INBOX_V3.md:67  … (`store_object`, `src/main.rs:255`.)
./04_DYNAMIC_PROJECTIONS.md:7  … (`store_object`, `src/main.rs:255`)
./15_LAB_CLOCK.md:216-218      crates/lab-clock/src/{lib,time,ruler}.rs
./02_UNIVERSAL_INBOX_V2.md:93  … (`load_creds()` → exit 2, `src/main.rs:140`)
./02_UNIVERSAL_INBOX_V2.md:280 `lab` door/ledger/toolbox/leash — `src/main.rs:1673/184/1828/1608`
```

No `src/` or `crates/` directory exists in this repo, and the CLI repo is not among the four the
org exposes. Unknown, not false → stays a Ghost.

## New findings this week

```bash
$ grep -rn "Meu-Lab" --include=*.md --include=*.json . | grep -v ./_archive | grep -v ./external   # F11
./13_DEVIN_WEB_LAB_INTEGRATION.md:210,251,252,253  … on `Santo-Andre-Laboratory/Meu-Lab`
./14_LAB_ACP_AGENT_PLAN.md:185,197                 … "repo": "Santo-Andre-Laboratory/Meu-Lab"
./16_LAB_PRODUCTION_RUNBOOK.md:41                  The `Meu-Lab` repo holds … the `lab` CLI source.
(plus era-name and ~/Meu-Lab local-path hits, which are NOT drift)

$ grep -rn "devin_session\|devin-session" 09_processes/lab/examples/                                # F12
examples/devin-session.complete.md:11,21,39,53
examples/devin-session.missing-evidence.md:11,21,50
examples/research-experiment.route-to-devin.md:58,63,70,127
examples/composition-by-hash.md:138,262

$ sed -n '40,62p' 09_processes/lab/processes/memory-register.v1.md                                  # F13
  when:
    required_modes:
      - registered_at
$ sed -n '14,27p' 09_processes/lab/REGISTER_DOCTRINE.md      # AUX listed as a tenth stable slot
$ sed -n '25,65p' external/LogLine-Foundation/conformance/schemas/logline.receipt.v0.schema.json
  "who"…"status": { "type": "string", "x-logline-slot": N }   # all nine typed as strings
  "result"/"evidence"/"transport": { "not": {} }              # forbidden at receipt level

$ head -20 CORPUS/devin/schedules/*.json                                                            # F14
weekly_doc_drift_audit.schedule.json: cron "0 10 * * 1", tz Europe/Lisbon, playbook "!lab-doc-audit",
                                      max_acu_budget "TODO", status "draft_not_created"
daily_morning_brief.schedule.json:    cron "30 8 * * *",  tz Europe/Lisbon, playbook "!lab-morning-brief"
$ sed -n '235,245p;288,295p' 13_DEVIN_WEB_LAB_INTEGRATION.md
| Weekly | Sunday 23:00 UTC | … `!lab_doc_drift_audit` request …
| Weekly Doc Drift Audit | `0 23 * * 0` | … | `!lab_doc_drift_audit` | Drift report + evidence-closure. |
| Daily Morning Brief    | `0 9 * * *`  | … | `!lab_morning_brief`   | Brief.md + decisions. |

$ grep -n "2\.5\|2\.6\|2\.7" 13_DEVIN_WEB_LAB_INTEGRATION.md                                        # F15
47:### 2.5 Sessions
51:### 2.6 Integrations
55:### 2.7 MCP Server
62:## 2.5 Single Ledger — Supabase `lab_log`
```

## Record generation + conformance

```bash
$ python3 gen_records.py
{"findings": 15, "confirmed": 14, "ghost": 1,
 "memory_register_records": 15, "evidence_closure_records": 14}

$ for f in records/*.act.json; do \
    node ../../../../external/LogLine-Foundation/conformance/tools/verify-receipt.mjs "$f"; done
✓ receipt OK        # ×29, no failures
```

## Not run (and therefore not claimed)

- No Supabase query. The ledger's live state was **not** inspected this session; every ledger claim
  in the corpus remains unverified here (the 2026-08-09 parallel lineage records this as its
  GHOST-001 after finding the project `INACTIVE`). Reactivating a paused production database is an
  external effect requiring review, and this audit is register-only.
- No doc was edited. No record was admitted. No branch was merged.
