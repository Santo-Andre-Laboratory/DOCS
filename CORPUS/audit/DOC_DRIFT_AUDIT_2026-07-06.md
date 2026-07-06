Status: audit report — material/evidence, not semantic authority
Scope: Santo André Laboratory — CORPUS (Professional AI Code Lab Pack v3)
Owner: Dan / Santo André Laboratory
Audited by: Devin session (staff chassis), invoked via `!lab-doc-audit`
Audited at: 2026-07-06
Source of truth: this is a candidate audit; admission requires a LogLine Act through the Gate
Decision: DO NOT AUTO-MERGE — for Dan review

# Weekly Documentation Drift Audit — CORPUS

This report separates **verified** state from **planned** state and lists drift
between the documentation and repo reality. Every finding cites evidence. Where
evidence is missing, a **Ghost candidate** is recorded rather than a claim of
truth. No Acts were admitted. Nothing was merged or published.

## Method / commands run

- Repo: content lives at `Santo-Andre-Laboratory/DOCS` under the `CORPUS/`
  directory (see Finding S-1). Audited that tree.
- `python3 tools/validate_professional_pack.py` → `json_files=73 yaml_files=7 OK`.
- SHA-256 of every file listed in `manifest/professional_v3_manifest.json`
  compared against disk (script run in-session).
- Enumerated files on disk vs. files declared in the manifest.
- `grep` for external-infra references, `runs/` folder, v2 scope headers,
  `TODO`/`TBD`, and the admitted hash `c0551d65`.
- Read: `AGENTS.md`, `README.md`, `ECOSYSTEM.md`, `.devin/instructions.md`,
  `.devin/setup.sh`, `.devin/REVIEW.md`, all `docs/**`, `devin/**`, `research/**`,
  `contracts/**`, `manifest/**`, `VALIDATION_REPORT_PROFESSIONAL_V3.md`.

---

## Summary of findings

| ID | Category | Severity | Finding |
|---|---|---|---|
| S-1 | Stale wiring | high | Docs call the repo `Santo-Andre-Laboratory/CORPUS`; the corpus actually lives in the `DOCS` repo under `CORPUS/`. No standalone `CORPUS` repo is reachable. |
| S-2 | Fake green / missing evidence | high | `ECOSYSTEM.md` marks the Research Profile **admitted (`c0551d65…`) [built]**, but `research/01_RESEARCH_PROFILE.act.json` still has `"status": "candidate"` and the hash `c0551d65` appears nowhere except ECOSYSTEM.md. |
| S-3 | Stale manifest | high | `manifest/professional_v3_manifest.json` (`file_count: 135`) is out of date: 36 listed files have changed hashes, and 32 files on disk are not listed (incl. `ECOSYSTEM.md`, `LAB_PACK.md`, all of `packs/`, `.devin/`). |
| S-4 | Stale report / outdated numbers | medium | `VALIDATION_REPORT_PROFESSIONAL_V3.md` claims `json_files: 56`; the validator now reports `73`. |
| S-5 | Schedule descriptor drift | medium | `devin/schedules/weekly_doc_drift_audit.schedule.json` says `"status": "draft_not_created"` and `"max_acu_budget": "TODO"`, yet this audit was triggered **by that schedule** (schedule is live). |
| S-6 | Missing evidence | medium | `ECOSYSTEM.md` `[built]`/`[partial]` tags for external infra (Supabase `logline_acts`, migration 0007, `lab-clock`, `lab-8gb/512/256`, `passport.minilab.work`) cannot be verified from the repo; no in-repo evidence. |
| S-7 | Superseded/mislabeled scope | low | 14 docs still carry `Scope: … research method package v2` and `Last reviewed: 2026-06-14` headers inside a pack README-labelled v3. |
| S-8 | Planned-as-listed paths | low | `docs/RESEARCH_BENCH_AND_FILES.md` lists a `04_research_bench/` tree (agent `.act.yaml` etc.) that does not exist; `runs/` (run-folder standard) has no instances. Framed as planned, acceptable, but flagged. |
| S-9 | Budget unset | low | Both schedule descriptors have `"max_acu_budget": "TODO"` — violates the "automation must have budget" boundary in `devin-boundary`. |

No `TODO`/secrets were found in prose docs. No auto-admit, auto-merge, or
auto-publish behavior was found in the config; schedules correctly carry the
`forbidden` list.

---

## Detail

### S-1 — "CORPUS" repo reference is stale wiring (high)

- `.devin/instructions.md:17` — "`Santo-Andre-Laboratory/CORPUS` is the
  professional AI code lab documentation…".
- `ECOSYSTEM.md:102` — "GitHub `Santo-Andre-Laboratory` (CORPUS, ATLAS) —
  source/material home. **[built]**".
- Evidence of reality:
  - This content is served from the `DOCS` repo (`git remote`:
    `…/proxy/github.com/Santo-Andre-Laboratory/DOCS.git`), inside `CORPUS/`.
  - Org repo listing (GitHub API, PAT `danvoulez`): `ATLAS`, `AUTOMATION`,
    `DOCS`, `PROJECTIONS` — **no `CORPUS`**.
  - `git clone …/CORPUS.git` → `repository 'CORPUS' not found`; API
    `GET /repos/Santo-Andre-Laboratory/CORPUS` → `404`.
  - Contradicting signal: the Devin git integration index *does* list a
    `CORPUS` repo (last updated 2026-06-16), while `DOCS` was initialized
    2026-06-21. Consistent with a **rename CORPUS → DOCS** leaving stale
    references, but not proven.
- Recommendation: confirm the canonical repo name with Dan; update
  `ECOSYSTEM.md` and `.devin/instructions.md` to the real repo, or restore a
  `CORPUS` repo. → Ghost G-1.

### S-2 — Research Profile "admitted" claim not evidenced (high)

- `ECOSYSTEM.md:90` — "Research Profile + 10 fronts + 4 lanes — admitted
  (`c0551d65…`). **[built]**".
- `research/01_RESEARCH_PROFILE.act.json` — `"status": "candidate"`; its own
  `if_doubt`: "do not accept dependent experiments until profile hash is filled
  from admitted Act". Filename lacks the `.candidate` marker used elsewhere,
  which itself implies admission.
- `grep c0551d65` → only match is `ECOSYSTEM.md` itself; no admitted Act, no
  ledger pointer, no receipt in the repo.
- This is exactly the "no fake green / separate verified from planned" rule.
  Either (a) the profile is admitted and the admitted Act/hash must be committed
  as evidence, or (b) the tag must drop to `[partial]`/candidate. → Ghost G-2.
- Related: `ECOSYSTEM.md:92` "EXP-001 admitted but inert" — repo only holds
  `EXP-001.candidate.act.json` (`who: chief_of_staff, did: issued`), no
  admission evidence. → Ghost G-3.

### S-3 — Manifest is stale (high)

- `manifest/professional_v3_manifest.json`: `file_count: 135`, lists 135 files.
- Disk (excluding `.git`): **167** files.
- Hash check vs. disk: **99 match, 36 mismatch, 0 missing**. Mismatches include
  `AGENTS.md`, `DECISION_MEMO.md`, `SOURCE_REGISTRY.md`,
  `docs/devin/DEVIN_WEB_ORG_SETUP.md`, `research/01_RESEARCH_PROFILE.act.json`,
  `EXP-001.candidate.act.json`, `run_folder_standard/RUN_FOLDER_STANDARD.md`,
  and the manifest's own entry (self-reference).
- **32 files on disk are absent from the manifest**, including whole subsystems:
  `ECOSYSTEM.md`, `LAB_PACK.md`, all of `packs/santo-andre-lab/` (pack.act.json +
  conformance vectors), all of `.devin/` (rules, instructions, setup.sh),
  `.gitignore`, and the `human-ai-relay` `CARD_LENS.md` / card-lens candidate.
- The manifest is a projection; per Law 5 it is rebuildable and not authority,
  but as published evidence it is materially wrong. Recommend regenerating it
  (or marking it stale) — no auto-regenerate performed here.

### S-4 — Validation report numbers outdated (medium)

- `VALIDATION_REPORT_PROFESSIONAL_V3.md`: `json_files: 56`, `yaml_files: 7`,
  `generated_at: 2026-06-14`.
- Current validator run: `json_files=73`, `yaml_files=7`, `OK`.
- `yaml` matches; `json` count grew by 17. Report should be regenerated or
  timestamp-scoped so it is not read as current.

### S-5 — Schedule descriptor contradicts live schedule (medium)

- `devin/schedules/weekly_doc_drift_audit.schedule.json`: `"status":
  "draft_not_created"`, `"requires_manual_success_first": true`,
  `"max_acu_budget": "TODO"`.
- Reality: this session was triggered by `source: schedule`,
  `event: schedule:recurring` for the weekly doc-drift audit — i.e. the schedule
  exists and fired. The descriptor is stale.
- Note: the running agent could not confirm live schedule state via API
  (`org.schedules.manage` permission denied), so the descriptor was not edited.
  Recommend updating `status` to reflect creation and setting a real budget.

### S-6 — External-infra status tags unverifiable from repo (medium)

`ECOSYSTEM.md` self-declares as "Material, not authority", which is honest. But
its `[built]` tags for the following have **no in-repo evidence** and could not
be verified in this session (repo-only audit):
Supabase `logline_acts` ledger (`:33`), the Bell / Realtime migration 0007
(`:38`), `lab-clock` (`:41`), Auth binding / passkeys (`:56`,`:59`),
`passport.minilab.work` surface (`:75`), capital `lab-8gb` / `lab-512` /
`lab-256` (`:100-101`), Supabase custody (`:103`).
These are candidates for an evidence-closure pass (screenshots, migration files,
or ledger queries) rather than repo-only tags. → Ghost G-4.

### S-7 — v2 scope headers inside v3 pack (low)

14 files under `audit/` and `docs/` carry `Scope: … package v2` and
`Last reviewed: 2026-06-14`. The `README.md` frames the pack as v3 and says
superseded material is not carried forward. Either re-review/re-scope these to
v3 or mark them explicitly as retained-v2 addenda. Files: `audit/*` (3),
`docs/AGENT_ACADEMY_AND_CONTRACTS.md`, `docs/CLOCK_RULER_DISPATCH.md`,
`docs/CONTAINER_PARK_AND_TERMINAL_CAPTURE.md`, `docs/DAILY_WEEKLY_MONTHLY_CYCLES.md`,
`docs/OCIOSITY_CONTROL.md`, `docs/PROJECTIONS_HEATMAP_REBUILD.md`,
`docs/RESEARCH_BENCH_AND_FILES.md`, `docs/RESEARCH_METHOD_AND_AUTONOMY.md`,
`docs/RUN_FOLDER_AND_TRACE_BOUNDARY.md`, `docs/VALID_CHAIN_AND_BUILD_ORDER.md`,
`docs/VERIFICATION_CRITIQUE_BRIEF_DECISION.md`.

### S-8 — Planned trees listed as files (low)

- `docs/RESEARCH_BENCH_AND_FILES.md` lists a `04_research_bench/` tree with
  agent `.act.yaml` files; none exist in the repo. It is framed as scope, not a
  built claim — acceptable, but keep it clearly "planned".
- `run_folder_standard/RUN_FOLDER_STANDARD.md` defines `runs/YYYY-MM-DD/…`; there
  are **no run instances** in the repo. Expected (evidence lives off-repo), noted
  for completeness.

### S-9 — Automation budget unset (low)

Both `devin/schedules/*.schedule.json` carry `"max_acu_budget": "TODO"`. The
`devin-boundary` rule requires "budget, scope, owner, and kill switch". Owner and
forbidden list are present; budget is a placeholder. Set a real budget before
relying on the schedules.

---

## Ghost candidates (preserved uncertainty — not admitted)

These are unknowns, not falsehoods. Each should become a `memory-register`
Ghost or an `evidence-closure` record; none is admitted here.

- **G-1** — Canonical repo identity. Is the corpus's home `DOCS` (current),
  a renamed `CORPUS`, or a to-be-restored `CORPUS`? Evidence is contradictory
  (git integration lists `CORPUS`; API/clone say it does not exist). Resolve →
  then fix S-1 references.
- **G-2** — Research Profile admission. Is `santo-andre.research-profile.v1`
  actually admitted with content hash `c0551d65…`? No admitted Act/receipt in
  repo; artifact is `status: candidate`. Needs the admitted Act or a tag
  downgrade.
- **G-3** — EXP-001 admission. Is `experiment.exp-001.pre-ghost-detector`
  admitted (ECOSYSTEM says "admitted but inert")? Repo shows candidate only.
- **G-4** — External infrastructure `[built]` claims (Supabase ledger, Bell /
  migration 0007, lab-clock, capital hosts, passport surface). No repo-side
  evidence; needs an evidence-closure pass or tag downgrade.

## Risks / unknowns

- This audit is **repo-only**. It cannot see the Supabase ledger, live
  schedules, or hosted surfaces; all `[built]` claims about those are therefore
  Ghosts (G-4), not refuted.
- `org.schedules.manage` permission was denied, so S-5 rests on the triggering
  event only; the schedule descriptor file was **not** edited.
- Nothing in this run was admitted, merged, or published. This report is
  candidate material for Dan's decision.

## Suggested next actions (for Dan, not executed)

1. Decide repo identity (G-1) and update `ECOSYSTEM.md:102`, `.devin/instructions.md:17`.
2. Attach admission evidence for the Research Profile / EXP-001 or downgrade the
   `[built]`/admitted tags (S-2, G-2, G-3).
3. Regenerate `manifest/professional_v3_manifest.json` and
   `VALIDATION_REPORT_PROFESSIONAL_V3.md` (S-3, S-4).
4. Update the weekly-audit schedule descriptor + set ACU budgets (S-5, S-9).
5. Re-scope or explicitly retain the v2-header docs (S-7).
