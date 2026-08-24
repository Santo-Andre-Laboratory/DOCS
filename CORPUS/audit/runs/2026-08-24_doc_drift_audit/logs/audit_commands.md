# Command trace — 2026-08-24 weekly doc drift audit

Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ecd01c528280adea12697216a6f0aa4ee5f` (`origin/main`).
Every command below was actually run in this session. Nothing is claimed that was not run.
Secrets are never printed; the GitHub token is passed via an environment variable.

## 0. Repo state

```bash
git clone https://github.com/Santo-Andre-Laboratory/DOCS.git
git rev-parse HEAD                       # -> 958b9ecd01c528280adea12697216a6f0aa4ee5f
git rev-parse --is-shallow-repository    # -> false
git ls-files | wc -l                     # -> 313
git branch -r | wc -l                    # -> 68  (origin/main is still only the initial commit)
```

Read-first material and prior lineages (neither merged):

```bash
cat CORPUS/.devin/rules/*.md CORPUS/AGENTS.md
cat CORPUS/.agents/skills/lab-read-first/SKILL.md CORPUS/.agents/skills/lab-doc-audit/SKILL.md
git show origin/devin/1786986117-weekly-doc-drift-audit-2026-08-17:CORPUS/audit/runs/2026-08-17_doc_drift_audit/README.md
git show origin/devin/1786986117-weekly-doc-drift-audit-2026-08-17:CORPUS/audit/runs/2026-08-17_doc_drift_audit/gen_records.py
git show origin/devin/1787526966-doc-drift-audit-2026-08-23:runs/2026-08-23/doc-audit/DOC-AUDIT-2026-08-23/artifacts/report.md
```

## 1. Carried findings F1-F22 re-read at HEAD

Each carried finding's cited lines were re-read at `958b9ec`; all 22 reproduced. Representative:

```bash
# F1
sed -n '10p;16p;21p;62p;347,357p;383p' 13_DEVIN_WEB_LAB_INTEGRATION.md
sed -n '138p' 00_STRUCTURE.md
sed -n '7,8p' migrations/2026-06-21_drop_legacy_lab_log.sql
# F2 / F3 / F12
sed -n '17p' 09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md
sed -n '1,6p;19,25p' 09_processes/lab/processes/devin-session.v1.md
grep -rn "devin-session.v1\|devin_session.v1" 09_processes/lab/examples/
# F4
sed -n '50p' HANDOFF.md                  # -> "The MCP server is read-only; no write tools yet."
# F8 / F18 / F19
sed -n '35p' 00_STRUCTURE.md; sed -n '14p;38p' 12_TERMINOLOGY_TRANSITION.md
grep -n "^#\+ " 14_LAB_ACP_AGENT_PLAN.md | head
# F13
node external/LogLine-Foundation/conformance/tools/verify-receipt.mjs CORPUS/contracts/registered_daily_research_clock_v1.candidate.act.json
# F16
cat CORPUS/devin/schedules/weekly_doc_drift_audit.schedule.json
```

## 2. Live external evidence

```bash
# GitHub org (authenticated; token via $GH_PAT, never printed)
curl -s -H "Authorization: Bearer $GH_PAT" \
  "https://api.github.com/orgs/Santo-Andre-Laboratory/repos?per_page=100"
# -> ['ATLAS', 'AUTOMATION', 'DOCS', 'PROJECTIONS']
curl -s -o /dev/null -w "%{http_code}" -H "Authorization: Bearer $GH_PAT" \
  https://api.github.com/repos/Santo-Andre-Laboratory/CORPUS    # -> 404   (F6)
curl -s -o /dev/null -w "%{http_code}" -H "Authorization: Bearer $GH_PAT" \
  https://api.github.com/repos/Santo-Andre-Laboratory/Meu-Lab   # -> 404   (F11)
curl -s -o /dev/null -w "%{http_code}" -H "Authorization: Bearer $GH_PAT" \
  https://api.github.com/repos/Santo-Andre-Laboratory/DOCS      # -> 200

# Named surfaces (unauthenticated)
curl -s -o /dev/null -w "%{http_code}" https://passport.minilab.work/   # -> 404   (F21, Ghost)
curl -s -o /dev/null -w "%{http_code}" https://control.minilab.work/    # -> 200
```

Devin Web registries (via `devin_playbook_manage` / `devin_knowledge_manage`):

```text
playbooks   list            -> 16, every macro underscore-spelled (!lab_doc_drift_audit, …)   (F16, F17)
knowledge   list            -> Total: 16                                                     (F17, F29)
knowledge   folders         -> 0 folders; / (root) — 16 notes                                 (F29)
knowledge   list  pinned_repo=Santo-Andre-Laboratory/CORPUS -> No knowledge notes found       (F29)
knowledge   list  pinned_repo=Santo-Andre-Laboratory/DOCS   -> No knowledge notes found       (F29)
schedules   list            -> HTTP 403, permission org.schedules.manage not held  (NOT enumerated)
```

Supabase (`public.logline_acts`, project `ipfbjwhnhgbxoynqmfxz`) was **not** queried: the project is
documented inactive and reactivating it is an external effect requiring review. F20 stays a Ghost.

## 3. New findings this week

### F23 — CLI source sizes and layouts

```bash
sed -n '114p' 06_CLI_FOUNDERS_GUIDE.md      # -> ~/cli/src/main.rs (1684 lines)
sed -n '105p' 02_UNIVERSAL_INBOX_V2.md      # -> src/main.rs (1899 lines)
sed -n '162p;882p' 17_LAB_FOUNDERS_GUIDE.md # -> ~/cli/src/main.rs, ~3200 lines
sed -n '216,220p;264p' 15_LAB_CLOCK.md      # -> crates/lab-clock/…, cli/src/commands/…
sed -n '252,257p' 14_LAB_ACP_AGENT_PLAN.md  # -> src/commands/…, lab-acp/src/main.rs
git ls-files | grep -c 'main\.rs'           # -> 0
```

### F24 — no generator for CURRENT_RUNNABLE_PROCESSES.md

```bash
sed -n '1,10p' 09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md
tail -6 09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md
grep -rn "CURRENT_RUNNABLE_PROCESSES" --include=*.md .
# -> 3 prose hits only: 00_STRUCTURE.md:35, 09_processes/lab/README.md:14, 17_LAB_FOUNDERS_GUIDE.md:810
ls -a .github                               # -> No such file or directory
git ls-files | grep -Ev '^(external|_archive)/|\.md$'
# -> only tracked script outside external/_archive: CORPUS/tools/validate_professional_pack.py
#    (plus CORPUS/.devin/setup.sh); nothing emits CURRENT_RUNNABLE_PROCESSES.md
```

### F25 — Draft process `kind` disagreement

```bash
sed -n '55,63p' 09_processes/lab/PROCESS_CATALOG.md    # projection-build.v1 | kind: projection
sed -n '116,120p' 13_DEVIN_WEB_LAB_INTEGRATION.md      # activate.projection_build.v1 | rebuildable_read_model
ls 09_processes/lab/processes/                          # TEMPLATE.md + 9 v1 contracts; no Draft contract
```

### F26 — path-resolution sweep

Resolves every backticked path-shaped token in tracked `*.md` (excluding `_archive/`, `external/` and
audit run folders) against the citing file's directory, the repo root, and `CORPUS/`:

```python
import re, subprocess, pathlib, collections
files = [f for f in subprocess.run(["git","ls-files","*.md"],capture_output=True,text=True).stdout.splitlines()
         if not f.startswith(("external/","_archive/")) and "_archive/" not in f
         and not f.startswith("CORPUS/audit/runs/")]
tok = re.compile(r"`([A-Za-z0-9_][A-Za-z0-9_./-]*\.(?:md|json|yaml|yml|sql|py|rs|sh|toml)|[A-Za-z0-9_][A-Za-z0-9_./-]*/)`")
root = pathlib.Path("."); corpus_only = collections.defaultdict(list); nowhere = collections.defaultdict(list)
for f in files:
    p = pathlib.Path(f)
    for i, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        for m in tok.finditer(line):
            t = m.group(1)
            if (p.parent/t).exists() or (root/t).exists(): continue
            (corpus_only if (root/"CORPUS"/t).exists() else nowhere)[f].append((i, t))
```

```text
CORPUS-prefix-only: 23 in 6 files
  CORPUS/.devin/REVIEW.md            8, 30, 36, 37, 38, 39
  CORPUS/.devin/instructions.md      9, 11, 25, 76, 77, 78, 79, 80, 81, 82, 83
  CORPUS/.devin/rules/lab-law.md     10
  CORPUS/docs/devin/DEVIN_DESKTOP_VSCODE_CUSTOMIZATION.md      51
  CORPUS/docs/devin/DEVIN_EXTENSION_AND_ENVIRONMENT_POLICY.md  22, 24, 28
  CORPUS/docs/devin/DEVIN_WEB_ORG_SETUP.md                     44
resolve-nowhere:    55 in 11 files   (largely CLI-repo paths already covered by F5/F23)
```

### F27 — observed schedule firings vs tracked schedule

```bash
# this session's trigger: schedule:recurring, window_start 1787590800 = 2026-08-24T17:00:00Z (Monday)
for b in $(git branch -r | grep weekly-doc-drift-audit); do echo -n "$b "; git log -1 --format=%cI "$b"; done
# -> 2026-08-17T17:09:24Z  2026-08-10T17:07:21Z  2026-08-03T17:04:46Z
#    2026-07-27T17:04:45Z  2026-07-20T17:06:57Z  2026-06-29T17:08:33Z
cat CORPUS/devin/schedules/weekly_doc_drift_audit.schedule.json
# -> status draft_not_created | cron "0 10 * * 1" Europe/Lisbon | playbook "!lab-doc-audit" | max_acu_budget "TODO"
sed -n '241p;293p' 13_DEVIN_WEB_LAB_INTEGRATION.md
# -> "Weekly | Sunday 23:00 UTC | …" ; "| Weekly Doc Drift Audit | `0 23 * * 0` | …"
```

### F28 — three documented daily-brief times

```bash
sed -n '239p;291p' 13_DEVIN_WEB_LAB_INTEGRATION.md          # 9:00 UTC / `0 9 * * *`
cat CORPUS/devin/schedules/daily_morning_brief.schedule.json # `30 8 * * *` Europe/Lisbon
sed -n '1,30p' CORPUS/schedules/daily_research_clock.yaml    # 11:00 reporter_agent/draft_daily_brief
sed -n '9,26p' CORPUS/docs/DAILY_WEEKLY_MONTHLY_CYCLES.md
sed -n '6p'  CORPUS/contracts/registered_daily_research_clock_v1.candidate.act.json  # cites the yaml
sed -n '262,278p' 15_LAB_CLOCK.md                           # fourth mechanism: `lab clock`
```

## 4. Negative result — relative links

```python
# every relative Markdown link in tracked *.md outside _archive/ and external/
# -> relative links checked: 13, broken: 0
```

## 5. Record generation and verification

```bash
python3 CORPUS/audit/runs/2026-08-24_doc_drift_audit/gen_records.py
# -> findings 29 | confirmed 25 | ghost 4 | memory_register 29 | evidence_closure 25

for f in CORPUS/audit/runs/2026-08-24_doc_drift_audit/records/*.json; do
  node external/LogLine-Foundation/conformance/tools/verify-receipt.mjs "$f"
done
# -> PASS=54 FAIL=0   (each prints "✓ receipt OK")
```

Nothing was admitted to the ledger. No documentation file was modified by this run. No merge.
