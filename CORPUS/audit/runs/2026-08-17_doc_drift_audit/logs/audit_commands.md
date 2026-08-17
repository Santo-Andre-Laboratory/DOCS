# Command trace — 2026-08-17 weekly doc drift audit

Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ecd01c528280adea12697216a6f0aa4ee5f` (`origin/main`).
Every command below was actually run in this session. Nothing is claimed that was not run.
Secrets are never printed; the GitHub token is passed via an environment variable.

## 0. Repo state

```bash
git clone https://github.com/Santo-Andre-Laboratory/DOCS.git
git log --oneline -3            # -> 958b9ec Initial commit: Santo Andre Laboratory canonical documentation
git rev-parse HEAD              # -> 958b9ecd01c528280adea12697216a6f0aa4ee5f
git rev-parse --is-shallow-repository   # -> false
git ls-files | wc -l            # -> 313
git branch -r                   # 60 devin/* branches; origin/main is still only the initial commit
```

Prior lineages read (neither merged):

```bash
git show origin/devin/1786381403-weekly-doc-drift-audit-2026-08-10:CORPUS/audit/runs/2026-08-10_doc_drift_audit/README.md
git show origin/devin/1786381403-weekly-doc-drift-audit-2026-08-10:CORPUS/audit/runs/2026-08-10_doc_drift_audit/gen_records.py
git show origin/devin/1786921795-doc-drift-audit:runs/2026-08-16/doc-drift-audit/DDA-2026-08-16-01/output/findings.json
```

## 1. Carried findings re-read at HEAD (F1-F15)

```bash
# F1
sed -n '10p;16p;21p;62p;66p;383p' 13_DEVIN_WEB_LAB_INTEGRATION.md
sed -n '138p' 00_STRUCTURE.md
sed -n '7,8p' migrations/2026-06-21_drop_legacy_lab_log.sql
# F2
sed -n '17p' 09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md   # devin_session.v1 row, status "active"
grep -c route_to_devin 09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md   # -> 0
# F3
sed -n '1,6p;19,25p' 09_processes/lab/processes/devin-session.v1.md     # frontmatter status: active vs Deprecated body
# F4
sed -n '347,357p' 13_DEVIN_WEB_LAB_INTEGRATION.md
sed -n '50p' HANDOFF.md          # -> "The MCP server is read-only; no write tools yet."
# F5 (Ghost)
ls cli                            # -> No such file or directory
git ls-files | grep -c main.rs    # -> 0
sed -n '262,275p' 15_LAB_CLOCK.md
grep -n "main.rs|clock daemon|executor" HANDOFF.md
# F6 / F7 / F9
grep -n "CORPUS, ATLAS|Devin \(ACP\)|CLI / HTTP / MCP / ACP" CORPUS/ECOSYSTEM.md   # -> :102, :85, :84
# F8
sed -n '1,30p' 00_STRUCTURE.md    # "309 arquivos úteis. Sem lixo." + index stopping at 16_
ls test_hello.txt                 # present, tracked
# F10
sed -n '355p' 13_DEVIN_WEB_LAB_INTEGRATION.md
ls 09_processes/lab/processes/    # no projection-build.v1.md
# F11
grep -rn "Meu-Lab" --include=*.md . | grep -v _archive
# F12
grep -n "devin_session.v1|devin-session.v1" 09_processes/lab/examples/*.md
# F13
sed -n '40,55p' 09_processes/lab/processes/memory-register.v1.md
sed -n '10,30p' 09_processes/lab/REGISTER_DOCTRINE.md
sed -n '30,65p' external/LogLine-Foundation/conformance/schemas/logline.receipt.v0.schema.json
# F14
cat CORPUS/devin/schedules/*.json
sed -n '239,241p;291,295p' 13_DEVIN_WEB_LAB_INTEGRATION.md
# F15
grep -n '^#\+ 2\.' 13_DEVIN_WEB_LAB_INTEGRATION.md      # -> "### 2.5 Sessions" :47 and "## 2.5 Single Ledger" :62
```

## 2. GitHub org cross-reference (F6, F11; corroborates F5)

```bash
curl -s -H "Authorization: token $GH_PAT" \
  https://api.github.com/orgs/Santo-Andre-Laboratory/repos?per_page=100
# -> ['Santo-Andre-Laboratory/ATLAS', 'Santo-Andre-Laboratory/AUTOMATION',
#     'Santo-Andre-Laboratory/DOCS', 'Santo-Andre-Laboratory/PROJECTIONS']

for r in CORPUS Meu-Lab ATLAS AUTOMATION DOCS PROJECTIONS; do
  curl -s -o /dev/null -w "%{http_code}\n" -H "Authorization: token $GH_PAT" \
    https://api.github.com/repos/Santo-Andre-Laboratory/$r
done
# -> CORPUS 404, Meu-Lab 404, ATLAS 200, AUTOMATION 200, DOCS 200, PROJECTIONS 200
```

## 3. New checks this week

### 3a. Relative-link sweep (negative result — no finding)

A script walked every tracked `*.md` outside `_archive/` and `external/`, resolved every relative
Markdown link target against the working tree, and reported missing targets:

```
0 broken relative links
```

Recorded because a negative result is evidence: no finding was opened for broken links.

### 3b. Live Devin Web playbook registry (F16, F17)

```
devin_playbook_manage action=list            -> 16 playbooks
devin_playbook_manage action=get  x16        -> macros:
  !lab_read_first !lab_morning_brief !lab_weekly_synthesis !lab_doc_drift_audit
  !lab_custody_audit !lab_war_room !lab_run_experiment !lab_verify_run !lab_critic
  !lab_fix_red_gate !lab_release_evidence !lab_new_agent !lab_new_grammar
  !lab_ui_lineage !lab_incident_postmortem !lab_verify_and_criticize
```

No hyphenated (`!lab-…`) macro exists in the org. The documented hyphenated namespace:

```bash
grep -rn '!lab-[a-z_-]*' --include=* . | grep -v '^./_archive' | grep -v external/
# -> CORPUS/devin/schedules/weekly_doc_drift_audit.schedule.json:6  "playbook": "!lab-doc-audit"
#    CORPUS/devin/schedules/daily_morning_brief.schedule.json:6     "playbook": "!lab-morning-brief"
#    CORPUS/devin/playbooks/*.devin.md:1                            8 files, titled "# !lab-…"
#    CORPUS/docs/devin/DEVIN_WEB_ORG_SETUP.md:46-52
#    CORPUS/docs/devin/DEVIN_SKILLS_PLAYBOOKS_SCHEDULES.md:28-35
#    CORPUS/.devin/instructions.md:55-59
```

### 3c. Live Devin Web knowledge notes (F17, F22)

```
devin_knowledge_manage action=list           -> 16 notes, all Lab-era
```

Note `note-12fa235c7f534eba9e9118b23688d318` ("Lab Structure") body reads
"## Root doctrine (00-13)" and stops at `13_DEVIN_WEB_LAB_INTEGRATION.md` (F22).

```bash
grep -n "Deleted 17 legacy|Deleted 19 legacy|Created 16 Lab-era|Delete the 17 legacy|Rewrite the 19" \
  13_DEVIN_WEB_LAB_INTEGRATION.md     # -> :460 :461 :462 :463 :471 :475
sed -n '8p;43p' 13_DEVIN_WEB_LAB_INTEGRATION.md   # present-tense legacy inventory (F17)
```

Schedules could not be enumerated (permission is not held by this session, and it was not
requested — schedule creation is out of scope for a register-only audit):

```
devin_schedule_manage action=list
# -> HTTP 403 Missing required permission 'org.schedules.manage'
```

So this audit does NOT claim anything about which schedules exist in Devin Web.

### 3d. Named live surfaces (F21, Ghost)

```bash
curl -s -o /dev/null -m 15 -w "%{http_code}\n" https://passport.minilab.work   # -> 404
curl -s -o /dev/null -m 15 -w "%{http_code}\n" https://control.minilab.work    # -> 200
```

## 4. Record generation and verification

```bash
python3 gen_records.py
# -> {"findings": 22, "confirmed": 19, "ghost": 3,
#     "memory_register_records": 22, "evidence_closure_records": 19}

for f in records/*.json; do
  node ../../../../external/LogLine-Foundation/conformance/tools/verify-receipt.mjs "$f"
done
# -> 41/41 "✓ receipt OK"
```

## Not run (deliberately)

- No Supabase / ledger query (project reported INACTIVE; reactivating is an external effect
  requiring review) — see Ghost F20.
- No doc was edited. No schedule or automation was created. No branch was merged.
- No Act was admitted.
