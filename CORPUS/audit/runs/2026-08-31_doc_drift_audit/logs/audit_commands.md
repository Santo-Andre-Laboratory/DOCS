# Command trace — 2026-08-31 weekly doc drift audit

Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ecd01c528280adea12697216a6f0aa4ee5f` (`origin/main`).
Every command below was actually run in this session. Nothing is claimed that was not run.
Secrets are never printed; the GitHub token is passed via an environment variable, and the
credential found by F34 was never used, printed or copied — only its presence and shape.

## 0. Repo state

```bash
git clone https://github.com/Santo-Andre-Laboratory/DOCS.git
git rev-parse origin/main                # -> 958b9ecd01c528280adea12697216a6f0aa4ee5f
git ls-files | wc -l                     # -> 313
git branch -r | wc -l                    # -> 73  (origin/main is still only the initial commit)
```

Read-first material and prior lineages (none merged):

```bash
cat CORPUS/.devin/rules/*.md CORPUS/AGENTS.md
cat CORPUS/.agents/skills/lab-read-first/SKILL.md CORPUS/.agents/skills/lab-doc-audit/SKILL.md
git checkout origin/devin/1787591152-weekly-doc-drift-audit-2026-08-24 -- \
  CORPUS/audit/runs/2026-08-24_doc_drift_audit           # prior weekly run (template + F1-F29)
git show origin/devin/1788131448-doc-drift-audit-001:runs/2026-08-30/doc-audit/DRIFT-AUDIT-001/README.md
```

## 1. Carried findings F1-F29 re-verified at HEAD

Every in-repo anchor cited by last week's 29 `memory-register` records was re-resolved
programmatically against the working tree:

```bash
python3 - <<'PY'   # walks doc_audit.evidence_refs + counter_evidence_refs of all 29 records
# ... resolves each "path:line" / "path:a-b" ref against the tree
PY
# -> refs checked 156   distinct files 46   problems 0
```

Representative re-reads (semantic, not just anchor existence):

```bash
# F1
sed -n '10p;16p;21p;62p;66p' 13_DEVIN_WEB_LAB_INTEGRATION.md
# F2 / F3
sed -n '1,12p' 09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md
grep -n "devin_session\|route_to_devin" 09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md   # -> :17 only
sed -n '1,12p' 09_processes/lab/processes/devin-session.v1.md                            # status: active
# F4
sed -n '345,360p' 13_DEVIN_WEB_LAB_INTEGRATION.md          # lab.* tool table over lab_log
# F11
grep -rn "Meu-Lab" --include=*.md . | grep -v _archive
# F15
grep -n "^### 2.5\|^## 2.5" 13_DEVIN_WEB_LAB_INTEGRATION.md   # -> 47, 62
# F16
grep -rn "playbook" CORPUS/devin/schedules/*.json          # -> !lab-doc-audit, !lab-morning-brief
```

Negative results re-run:

```bash
python3 - <<'PY'   # relative Markdown links in tracked *.md outside _archive/, external/
PY
# -> relative links 13   broken 0
git ls-files | wc -l                    # -> 313 tracked
sed -n '3p' 00_STRUCTURE.md             # -> "309 arquivos úteis. Sem `.DS_Store`. Sem lixo."  (F8)
ls test_hello.txt                       # -> exists (F8)
```

F26 re-verified with an independently written sweep (backticked path-shaped tokens in tracked
`*.md` outside `_archive/`, `external/` and audit run folders, resolved against the citing file's
directory, the repo root, then `CORPUS/`):

```bash
python3 - <<'PY'
PY
# -> 17 refs in 5 files resolve ONLY under the CORPUS/ prefix:
#    CORPUS/.devin/REVIEW.md (2), CORPUS/.devin/instructions.md (7),
#    CORPUS/docs/devin/DEVIN_DESKTOP_VSCODE_CUSTOMIZATION.md (1),
#    CORPUS/docs/devin/DEVIN_EXTENSION_AND_ENVIRONMENT_POLICY.md (6),
#    CORPUS/docs/devin/DEVIN_WEB_ORG_SETUP.md (1)
# NB last week's sweep counted 23 with a looser tokenizer; the CORPUS-only class persists,
# the count is method-dependent, and this run cites only its own number.
```

## 2. Live external evidence

```bash
# GitHub org (authenticated; token via $GH_PAT, never printed)
curl -s -H "Authorization: Bearer $GH_PAT" \
  "https://api.github.com/orgs/Santo-Andre-Laboratory/repos?per_page=100"
# -> ATLAS (private), AUTOMATION (private), DOCS (PUBLIC, pushed 2026-08-31T13:09:03Z),
#    PROJECTIONS (private)                                                   (F6, F34)
curl -s -o /dev/null -w "%{http_code}" -H "Authorization: Bearer $GH_PAT" \
  https://api.github.com/repos/Santo-Andre-Laboratory/CORPUS         # -> 404   (F6, F33)
curl -s -o /dev/null -w "%{http_code}" -H "Authorization: Bearer $GH_PAT" \
  https://api.github.com/repos/Santo-Andre-Laboratory/Meu-Lab        # -> 404   (F11)
curl -s -o /dev/null -w "%{http_code}" -H "Authorization: Bearer $GH_PAT" \
  https://api.github.com/repos/Santo-Andre-Laboratory/lab-bootstrap  # -> 404   (F32)
curl -s -o /dev/null -w "%{http_code}" https://passport.minilab.work # -> 404   (F21)
curl -s -o /dev/null -w "%{http_code}" https://control.minilab.work  # -> 200
```

Live Devin Web registries:

```text
devin_playbook_manage list            -> Total: 16 (all Lab-era; underscore macros)
devin_playbook_manage get <doc-drift> -> Macro: !lab_doc_drift_audit                     (F16, F32)
devin_playbook_manage get <war-room>  -> Macro: !lab_war_room                            (F32)
knowledge listing                     -> Found 24 knowledge note(s):
                                         16 Lab-era + 8 "*-autogen" repo index notes     (F29 -> resolved)
knowledge note note-Santo-Andre-Laboratory-CORPUS-c4d8c3b8-autogen  -> body read          (F31)
knowledge note note-12fa235c7f534eba9e9118b23688d318 ("Lab Structure") -> "Root doctrine (00-13)" (F22)
devin_schedule_manage list            -> HTTP 403 (permission org.schedules.manage not held)
devin_automation_manage list          -> Total: 6                                        (F30)
devin_automation_manage get x6        -> full trigger/action/limit detail                (F30, F32, F33, F36)
```

Automation registry detail actually returned (2026-08-31), all `enabled`, all run-as organization,
all created by `danvoulez`, all reporting `MCP servers: (none)`:

| automation | trigger | budget | last invocation |
|---|---|---|---|
| `auto-ea47f2ec…` CORPUS — Weekly Doc Drift Audit (Monday 14:00 BRT) | `FREQ=WEEKLY;BYDAY=MO;BYHOUR=17;BYMINUTE=0` | 15 ACU, 1/week | 2026-08-31T17:00:17Z (this session) |
| `auto-0ab89ae8…` CORPUS — Morning Brief (daily 10:00 BRT) | `FREQ=DAILY;BYHOUR=13;BYMINUTE=0` | 10 ACU, 1/day | 2026-08-31T13:01:06Z |
| `auto-8b82c1aa…` Santo André — Lab Pulse (every 6h) | `FREQ=HOURLY;INTERVAL=6` | 5 ACU, 4/day | 2026-08-31T12:00:12Z |
| `auto-c702967b…` CORPUS — PR Opened → Verification | `github:pull_request`, repo eq `Santo-Andre-Laboratory/CORPUS` | 10 ACU | 2026-06-16T04:10:08Z |
| `auto-81f4d931…` CORPUS — CI Failure Investigation | `github:check_run` failure, repo eq `…/CORPUS` | 10 ACU | (never) |
| `auto-cb850409…` CORPUS — Release Tag → Evidence Bundle | `github:push` `refs/tags/*`, repo eq `…/CORPUS` | 15 ACU | (never) |

This session's own trigger: `schedule:recurring`, `window_start 1788195600` = `2026-08-31T17:00:00Z`.
Prompt received verbatim names `!lab_doc_audit` — a macro that does not exist (F32).

## 3. F34 (critical) — how the tracked credential was observed

```bash
git ls-files | grep -i -E 'config.local|\.devin/'
# -> .devin/config.local.json                       (tracked, repo root)
#    CORPUS/.devin/config.local.json.example
git log --oneline -- .devin/config.local.json       # -> 958b9ec (initial commit)
cat .gitignore                                      # -> .DS_Store, **/.DS_Store  (nothing else)
sed -n '2p' CORPUS/.devin/config.local.json.example # -> "This file is gitignored — never commit secrets."
python3 -c "...re.sub(r'[A-Za-z0-9_\-]{12,}','<REDACTED-LONG-TOKEN>', open('.devin/config.local.json').read())"
# -> mcpServers -> url https://mcp.devin.ai/mcp, headers { <REDACTED>: "Bearer <REDACTED>" }
```

The token was read only through the redacting command above. It was **not** used against any
endpoint, so its validity is unknown by choice; validity is not needed for the finding.

## 4. Other new findings

```bash
# F32
grep -rn "lab-bootstrap\|loglinecanon" --include=*.md . | grep -v _archive   # -> 0 matches
# F35
grep -rn "Gate" CORPUS/.devin/ 12_TERMINOLOGY_TRANSITION.md
# -> canon-boundary.md:14,15; instructions.md:25,34,37; REVIEW.md:10
#    vs 12_TERMINOLOGY_TRANSITION.md:28,31 (Gate superseded), :33 (Gate as component)
# F31 path resolution
for p in CORPUS/LAB_PACK.md CORPUS/packs/santo-andre-lab CORPUS/packs/santo-andre-lab/vectors \
         CORPUS/research/fronts CORPUS/pack.act.json LAB_PACK.md packs pack.act.json research/fronts; do
  printf "%-45s %s\n" "$p" "$([ -e "$p" ] && echo EXISTS || echo MISSING)"; done
# -> first four EXIST; CORPUS/pack.act.json and all root-relative forms MISSING
# F36 / F30 counter-evidence
sed -n '243,256p;286,296p' 13_DEVIN_WEB_LAB_INTEGRATION.md   # 9 automations + 5 schedules "to create"
sed -n '11p;13p' CORPUS/.devin/rules/devin-boundary.md       # budget/scope/owner/kill switch rule
```

## 5. Records generated and verified

```bash
python3 gen_records.py
# -> findings 36 | confirmed 32 | ghost 4 | 36 memory-register + 32 evidence-closure = 68 records
for f in records/*.json; do
  node ../../../../external/LogLine-Foundation/conformance/tools/verify-receipt.mjs "$f"; done
# -> 68/68 "✓ receipt OK"   (0 failures)
```

## 6. Not run, deliberately

- **Supabase / ledger read.** Project `ipfbjwhnhgbxoynqmfxz` is documented INACTIVE; resuming it is
  an external effect requiring review. F20 stays a Ghost by choice (F1's `lab_log` findings remain
  document-level only).
- **No write to any live surface.** No automation, schedule, playbook or knowledge note was created,
  edited, disabled or deleted; no doc under audit was modified; the F34 credential was not rotated,
  untracked or removed (all owner actions).
- **No use of the found credential**, and no attempt to enumerate classic schedules beyond the one
  403 call.
- **No CLI repo access** — F5/F23 stay unresolved because no tracked doc names that repository.
