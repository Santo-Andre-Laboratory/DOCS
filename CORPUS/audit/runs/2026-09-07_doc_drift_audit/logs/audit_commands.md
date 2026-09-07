# Command trace — 2026-09-07 weekly doc drift audit

Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ecd01c528280adea12697216a6f0aa4ee5f` (`origin/main`).
Every command below was actually run in this session. Nothing is claimed that was not run.
Secrets are never printed; the credential found by F34 was never used, printed or copied — only its
presence and shape were checked, with the same redacting command as last week.

## 0. Repo state

```bash
git clone https://github.com/Santo-Andre-Laboratory/DOCS.git
git rev-parse origin/main                # -> 958b9ecd01c528280adea12697216a6f0aa4ee5f (unchanged)
git ls-files | wc -l                     # -> 313
git branch -r | wc -l                    # -> 77 (none merged; +4 since 2026-08-31)
```

Read-first material and prior lineages:

```bash
cat CORPUS/.devin/rules/*.md CORPUS/AGENTS.md
cat CORPUS/.agents/skills/lab-read-first/SKILL.md CORPUS/.agents/skills/lab-doc-audit/SKILL.md
git checkout origin/devin/1788196327-weekly-doc-drift-audit-2026-08-31 -- \
  CORPUS/audit/runs/2026-08-31_doc_drift_audit           # prior weekly run (template + F1-F36)
git show origin/devin/1788735963-doc-drift-audit:09_processes/lab/audits/2026-09-06_doc_drift/README.md
```

## 1. Carried findings F1-F36 re-verified at HEAD

```bash
python3 - <<'PY'   # walks doc_audit.evidence_refs + counter_evidence_refs of all 36 prior records
# ... resolves each "path:line" / "path:a-b" ref against the tree
PY
# -> refs checked 176   distinct files 52   problems 0
#    (one prose-bearing ref to the 2026-08-24 README:143-153 is not a path and was inspected by hand)
```

Representative semantic re-reads (each finding re-read, not just anchor-existence):

```bash
sed -n '10p;16p;21p;62p;66p' 13_DEVIN_WEB_LAB_INTEGRATION.md            # F1 lab_log claims
sed -n '17,18p' 09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md          # F2 devin_session listed
head -12 09_processes/lab/processes/devin-session.v1.md                 # F3 status: active
sed -n '109,114p;210p;347,357p;251,253p;47p;62p' 13_DEVIN_WEB_LAB_INTEGRATION.md  # F4 F11 F15 F36
sed -n '28p;31p;33p' 12_TERMINOLOGY_TRANSITION.md                       # F18 F35
grep -n "Pending" migrations/README.md                                  # lab_log drop still Pending
grep -n "Devin (ACP)\|MCP\|passport" ECOSYSTEM.md                       # F6 F7 F9 F21 tags
# link sweep: 13 relative Markdown links outside _archive/ external/ -> 0 broken
# F26 sweep: 17 CORPUS-only path refs in 5 files (same as 2026-08-31)
```

F34 — presence and shape only (token never displayed):

```bash
git ls-files .devin/config.local.json                                   # -> tracked
python3 -c "import json;d=json.load(open('.devin/config.local.json'));print(list(d))"
python3 -c "import json;d=json.load(open('.devin/config.local.json'));s=d['mcpServers'];print([(k,list(v),list(v.get('headers',{}))) for k,v in s.items()])"
cat .gitignore                                                          # -> .DS_Store patterns only
sed -n 1,4p CORPUS/.devin/config.local.json.example                     # "is gitignored — never commit secrets"
```

## 2. External / live evidence (re-run, not copied from last week)

```bash
gh api orgs/Santo-Andre-Laboratory/repos --jq '.[].name'               # ATLAS AUTOMATION DOCS PROJECTIONS
gh api repos/Santo-Andre-Laboratory/DOCS --jq .private                  # false (public)
gh api repos/Santo-Andre-Laboratory/CORPUS      # HTTP 404
gh api repos/Santo-Andre-Laboratory/Meu-Lab     # HTTP 404
gh api repos/Santo-Andre-Laboratory/lab-bootstrap  # HTTP 404
curl -sI https://passport.minilab.work/ | head -1  # HTTP/2 404
curl -sI https://control.minilab.work/  | head -1  # HTTP/2 200
```

Devin Web registries (builtin tools, this session):

```text
devin_playbook_manage list        -> 16 playbooks; macros are underscore-namespaced; `!lab_doc_drift_audit`
                                     exists, `!lab_doc_audit` / `!lab-doc-audit` do not
devin_knowledge_manage list       -> 16 notes in this session's view (autogen notes not listed, yet
                                     the CORPUS autogen note body was injected by the hint mechanism)
devin_automation_manage list      -> 6 enabled automations, all run-as org, no MCP servers, all
                                     "Updated at" <= 2026-06-16; weekly audit last invocation
                                     2026-09-07T17:00:20Z (this session), morning brief 2026-09-07T13:00:59Z,
                                     Lab Pulse 2026-09-07T12:00:10Z (succeeded); 3 GitHub automations
                                     still filter repository.full_name eq Santo-Andre-Laboratory/CORPUS
devin_schedule_manage list        -> HTTP 403 Missing required permission 'org.schedules.manage'
devin_session_search (Lab Pulse)  -> HTTP 403 Missing required permission 'org.sessions.view'
```

Supabase was **not** queried (documented inactive; reactivation is an external effect needing review).

## 3. New drift hunt

```bash
# F37
grep -rn "evidence_store" --include=*.md --include=*.json . | grep -v "_archive/\|CORPUS/audit/"
#   -> 13 hits: evidence-closure.v1.md:9-12, research-experiment.v1.md:11,14, TEMPLATE.md:10,12,
#      PROCESS_CATALOG.md:24, CURRENT_RUNNABLE_PROCESSES.md:18, 13:109,114, 17:267,272 — 0 definitions
sed -n '9p;17p;27,40p' 09_processes/lab/PROCESS_CATALOG.md              # tier rule; worker_run infra-dependent
grep -n "wakes\|requires_infra" -A1 09_processes/lab/processes/worker-run.v1.md
# F38
grep -rniw "gate" --include=*.md . | grep -v "_archive/\|external/\|CORPUS/audit/\|12_TERMINOLOGY\|15_LAB_CLOCK"
sed -n '129,172p' 04_DYNAMIC_PROJECTIONS.md; sed -n '152p;687p' 05_ATTENTION_FIELD.md
sed -n '177p' 16_LAB_PRODUCTION_RUNBOOK.md; sed -n '198p;468,469p;1083p' 10_FORMAL_FOUNDATIONS_OF_LOGLINE.md
for f in 10_research/fronts/*/profile.md; do sed -n 29p "$f"; done       # 10/10 "without Dan/Gate"
grep -n "gate" 10_research/fronts/human-ai-relay-as-actstream/CARD_LENS.md 08_MONGO_AS_INVISIBLE_PROJECTION.md
sed -n 84p 13_DEVIN_WEB_LAB_INTEGRATION.md                              # historical use, not flagged
```

## 4. Records

```bash
cd CORPUS/audit/runs/2026-09-07_doc_drift_audit && python3 gen_records.py
# -> findings 38, confirmed 34, ghost 4, memory_register 38, evidence_closure 34
export PATH=$HOME/.nvm/versions/node/v24.19.0/bin:$PATH
for f in CORPUS/audit/runs/2026-09-07_doc_drift_audit/records/*.json; do
  node external/LogLine-Foundation/conformance/tools/verify-receipt.mjs "$f" >/dev/null || echo "FAIL $f"
done                                                                    # -> 72/72 pass, 0 FAIL
```

No docs were changed. No record is admitted. No merge.
