# Evidence Closure — Doc Drift Audit 2026-06-22

who: devin-3debbf74d8274354ab4fb607751edabf
did: close_evidence
this: evidence-closure-doc-drift-2026-06-22
when: 2026-06-22T17:00:00Z
confirmed_by: devin-session
if_ok: mark_audit_complete
if_doubt: escalate_to_dan
if_not: register_ghost
status: registered

process: activate.evidence_closure.v1
target_content_hash: (references memory-register.doc-audit above)

---

## Evidence per finding

### D1 — ECOSYSTEM.md repo list outdated [HIGH]

**Claim:** `GitHub Santo-Andre-Laboratory (CORPUS, ATLAS) — source/material home. [built]`

**Evidence:**
- `curl -H "Authorization: token $GH_PAT" https://api.github.com/repos/Santo-Andre-Laboratory/CORPUS` → 404
- `git clone https://github.com/Santo-Andre-Laboratory/CORPUS.git` → "repository not found"
- ATLAS: exists (API returns 200, id 1268710352)
- DOCS: exists (cloned successfully, contains CORPUS/ as subdirectory)
- PROJECTIONS: exists (API returns 200, id 1276710923)
- AUTOMATION: exists (API returns 200, id 1271658625)
- lab-bootstrap: exists (listed in git_list_repos)

**Verdict:** ECOSYSTEM.md VIII is stale. CORPUS repo is inaccessible/renamed. Org has 5+ repos not listed.

---

### D2 — Deprecated process listed as active [HIGH]

**Claim:** `CURRENT_RUNNABLE_PROCESSES.md` lists `activate.devin_session.v1` under "Runnable Now" with status "active".

**Evidence:**
- `09_processes/lab/PROCESS_CATALOG.md` line 69: marks it as legacy, "Superseded by `activate.route_to_devin.v1`"
- `09_processes/lab/processes/devin-session.v1.md` line 19: "# Start Devin Session (Deprecated)"
- `09_processes/lab/processes/route-to-devin.v1.md` exists as the replacement

**Verdict:** CURRENT_RUNNABLE_PROCESSES.md contradicts PROCESS_CATALOG. Stale generated snapshot.

---

### D3 — Deprecated `lab_log` table in active doc [HIGH]

**Claim:** `13_DEVIN_WEB_LAB_INTEGRATION.md` references `lab_log` as the active ledger in 15+ locations.

**Evidence:**
- `00_STRUCTURE.md` rule 10: "O ledger unico e `public.logline_acts`... A tabela legada `lab_log` foi descontinuada"
- `migrations/2026-06-21_drop_legacy_lab_log.sql` exists (drop migration)
- Doc 13 line 10: "table `public.lab_log`. It is the canonical memory"
- Doc 13 line 66: "A legacy `public.lab_log` table existed... CLI was migrated to write exclusively to `logline_acts`. `lab_log` is now deprecated"
- Doc 13 lines 348-357: MCP tool table references `lab_log` as target

**Verdict:** Doc 13 internally contradicts itself (line 66 says deprecated, rest uses it as current). Stale integration design.

---

### D4 — Missing `projection-build.v1` process contract [MEDIUM]

**Claim:** Multiple docs reference `activate.projection_build.v1` as a process.

**Evidence:**
- `find . -name "projection-build*" -not -path "./.git/*"` → empty result
- Referenced in: 13_DEVIN_WEB (lines 93, 118, 169-173, 355), 16_LAB_PRODUCTION_RUNBOOK (lines 144, 159), 14_LAB_ACP_AGENT_PLAN (line 163), 09_processes/PROCESS_CATALOG (line 59), 15_LAB_CLOCK (line 48)
- PROCESS_CATALOG lists it as "draft" but no file exists

**Verdict:** Ghost process. Referenced 12+ times but never materialized as a process contract file.

---

### D5 — Missing `external_effect_airlock.v1` process contract [MEDIUM]

**Claim:** PROCESS_CATALOG references this as a draft process.

**Evidence:**
- `find . -name "external*airlock*" -not -path "./.git/*"` → empty result
- PROCESS_CATALOG lists: `external_effect_airlock.v1` | class: `effect` | kind: `external_effect`

**Verdict:** Ghost process. Listed in catalog but no file exists.

---

### D6 — Stale repo name "Meu-Lab" [MEDIUM]

**Evidence:**
- `00_STRUCTURE.md` line 8: tree starts with `Meu-Lab/`
- `13_DEVIN_WEB_LAB_INTEGRATION.md`: 10+ "Meu-Lab" references
- `17_LAB_FOUNDERS_GUIDE.md` lines 893-894: `~/Meu-Lab/09_processes/lab/`
- `09_processes/lab/examples/composition-by-hash.md` line 36: `/Users/ubl-ops/Meu-Lab/CORPUS/...`
- GitHub repo actual name: `Santo-Andre-Laboratory/DOCS`

**Verdict:** "Meu-Lab" was likely the local directory name or an earlier repo name. Active docs should reference current canonical name.

---

### D7 — Stale CLI source path [MEDIUM]

**Evidence:**
- `HANDOFF.md` lines 9, 17, 24, 29, 45: `cli/src/main.rs`
- `17_LAB_FOUNDERS_GUIDE.md` line 162: `~/cli/src/main.rs`
- `06_CLI_FOUNDERS_GUIDE.md` line 114: `~/cli/src/main.rs`
- No `cli/` directory exists in this repo

**Verdict:** CLI source lives elsewhere (likely on local machines `lab-8gb`/`lab-256`). Path references are stale from the perspective of this repo.

---

### D8 — Unverifiable research profile hash [MEDIUM]

**Claim:** ECOSYSTEM.md line 90: "Research Profile + 10 fronts + 4 lanes — admitted (`c0551d65...`). [built]"

**Evidence:**
- `grep -rn "c0551d65" . --include="*.json" --include="*.md"` → only found in ECOSYSTEM.md itself
- No act.json file in the repo contains this hash
- 25 act.json files exist in `10_research/` (3 admitted + 22 candidates)

**Verdict:** Hash may exist in Supabase ledger but is not locally evidenced. Cannot confirm "admitted" status from repo alone. Ghost candidate for verification.

---

### D9 — Unverifiable `lab-agent` body claim [MEDIUM]

**Claim:** ECOSYSTEM.md line 67: "`lab-agent` body exists; recipe->spawn wiring pending [partial]"

**Evidence:**
- `grep -rn "lab-agent\|lab_agent" . --include="*.md"` → only found in ECOSYSTEM.md
- No lab-agent code/config in DOCS, and CORPUS repo is 404
- AUTOMATION repo exists but not scanned (out of scope for this repo audit)

**Verdict:** No local evidence. Ghost candidate.

---

### D10 — Research act count mismatch [LOW]

**Claim:** ECOSYSTEM.md line 91: "Milestones / Short-term actions / Experiments — founding chain admitted (13 Acts). [built]"

**Evidence:**
- `find ./10_research -name "*.act.json" | wc -l` → 25 files
- 3 admitted (RESEARCH_PROFILE, MILESTONES, SHORT_TERM_ACTIONS)
- 22 are `.candidate.act.json` (not admitted)

**Verdict:** "13 Acts" count is unclear. Only 3 are non-candidate. The 13 might refer to ledger-only acts not reflected in repo files. Low severity but unverifiable.

---

### D11 — Stale terminology in ECOSYSTEM.md [LOW]

**Evidence:**
- ECOSYSTEM.md uses "The Gate" (7 occurrences), "The Bell" (1 occurrence) as current terms
- `12_TERMINOLOGY_TRANSITION.md`: Gate → "activation boundary", Bell → "wake/signal layer"
- ECOSYSTEM header: "Material, not authority" — acknowledged as non-canonical

**Verdict:** Acceptable as material/map (header disclaimer) but creates terminological confusion with the current doctrine. Low priority.

---

### D12 — Absolute macOS paths in examples [LOW]

**Evidence:**
- `09_processes/lab/examples/composition-by-hash.md` line 36: `/Users/ubl-ops/Meu-Lab/CORPUS/...`
- Same file lines 83, 155: similar absolute paths

**Verdict:** Minor. These are `<ref_file>` tags that only render in Devin context. Still technically stale paths.

---

## Ghost candidates produced

The following items require external verification (ledger query or infra access) to resolve:

1. **CORPUS repo status** — is it renamed, deleted, or permission-restricted?
2. **Hash c0551d65...** — does it exist in `logline_acts`?
3. **lab-agent body** — does it exist in AUTOMATION or another repo?
4. **Migration 0007 (Bell/Realtime)** — was it applied to Supabase?
5. **passport.minilab.work** — is it currently serving?
6. **control.minilab.work** — is it currently serving?

## Recommended actions

1. **Regenerate CURRENT_RUNNABLE_PROCESSES.md** — remove deprecated `devin_session.v1` from "Runnable Now".
2. **Update 13_DEVIN_WEB_LAB_INTEGRATION.md** — replace `lab_log` references with `logline_acts` or mark entire doc as superseded.
3. **Update ECOSYSTEM.md VIII** — reflect actual GitHub org repos (DOCS, ATLAS, PROJECTIONS, AUTOMATION).
4. **Create `projection-build.v1.md`** process contract file or explicitly mark all references as "planned/not-yet-written".
5. **Merge previous audit branch** `devin/1782083243-doc-drift-audit` or close if superseded by this one.
