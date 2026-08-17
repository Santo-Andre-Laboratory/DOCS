# Doc Drift Audit — 2026-08-17 (weekly)

Run folder = **operational evidence, not the ledger**. No record here is admitted.
Skill: `lab-doc-audit`. Read-first: `lab-read-first`. Playbook: `!lab_doc_drift_audit`.
Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ec`. **No auto-merge. No docs were changed.**

## Mission

Detect stale paths, invented wiring, claims without evidence, outdated commands, superseded
documents, and **status tags that disagree with reality** — comparing active docs against the
process layer (`09_processes/lab/`), the pinned canon (`external/LogLine-Foundation/`), the working
tree, the actual `Santo-Andre-Laboratory` GitHub org, and (new this week) the **live Devin Web
playbook and knowledge registries**. Findings are **registered, not fixed**.

## Where the corpus lives

The standalone `Santo-Andre-Laboratory/CORPUS` repo still returns HTTP 404; the corpus lives inside
**`Santo-Andre-Laboratory/DOCS`** as a top-level `CORPUS/` directory. The audit runs against DOCS.
See F6.

## Work summary

- Read the rules (`CORPUS/.devin/rules/`), `CORPUS/AGENTS.md`, both skills, and both prior
  lineages: `CORPUS/audit/runs/2026-08-10_doc_drift_audit` (F1-F15, this lineage) and the parallel
  daily run `runs/2026-08-16/doc-drift-audit/DDA-2026-08-16-01` (D1-D9). Neither is merged.
- `origin/main` is still only `958b9ec`, so every prior line reference still resolves; **no carried
  finding could be retired**. Each of F1-F15 was re-read at HEAD anyway — all 15 still hold, with
  F5 still a Ghost.
- Re-ran the authenticated GitHub org cross-reference for every `ECOSYSTEM.md` status tag.
- **New evidence sources this week:** the live Devin Web playbook registry (16 playbooks, macros
  read individually), the live knowledge-note registry (16 notes), a repo-wide relative-link sweep,
  and HTTP probes of the surfaces `ECOSYSTEM.md` names as live. Two of these produced findings that
  no in-repo comparison could have produced (F16, F22), and one closed a Ghost the daily lineage had
  left open (F17 vs D8).
- 22 findings: 19 confirmed (one `memory-register` + one `evidence-closure` each), 3 Ghosts (F5,
  F20, F21 — `memory-register` only). All 41 records pass the pinned reference verifier.

## Findings

| # | Severity | Type | Confirmed | Status | Records |
|---|----------|------|-----------|--------|---------|
| F1 | high | stale doc / contradiction | yes | carried, open | MR + EC |
| F2 | high | removed process as runnable | yes | carried, open | MR + EC |
| F3 | medium | metadata vs body contradiction | yes | carried, open | MR + EC |
| F4 | high | invented wiring / fake green | yes | carried, open | MR + EC |
| F5 | low | claim without in-repo evidence | no (**Ghost**) | carried, open | MR only |
| F6 | medium | stale status tag / repo-reality drift | yes | carried, open | MR + EC |
| F7 | medium | stale status tag / planned-as-verified | yes | carried, open | MR + EC |
| F8 | low | stale index / unverified inventory | yes | carried, open | MR + EC |
| F9 | medium | stale status tag / fake green | yes | carried, open | MR + EC |
| F10 | low | stale path / missing evidence | yes | carried, open | MR + EC |
| F11 | high | stale path / invented wiring | yes | carried, open | MR + EC |
| F12 | medium | superseded document | yes | carried, open | MR + EC |
| F13 | high | contradiction with pinned canon | yes | carried, open | MR + EC |
| F14 | medium | outdated command / unrunnable wiring | yes | carried, open | MR + EC |
| F15 | low | document structure defect | yes | carried, open | MR + EC |
| F16 | high | stale wiring / superseded namespace | yes | **new** | MR + EC |
| F17 | medium | stale inventory / internal contradiction | yes | **new** | MR + EC |
| F18 | medium | stale doc / superseded status | yes | **new** | MR + EC |
| F19 | low | stale path / doc-number collision | yes | **new** | MR + EC |
| F20 | high | missing evidence | no (**Ghost**) | **new** | MR only |
| F21 | medium | claim without evidence | no (**Ghost**) | **new** | MR only |
| F22 | low | stale doc surface (Devin Web knowledge) | yes | **new** | MR + EC |

Carried findings F1-F15 are described in
`CORPUS/audit/runs/2026-08-10_doc_drift_audit/README.md`; their full text lives in this run's
records. Only the new ones are expanded below.

### F16 — the CORPUS layer documents a playbook macro namespace that does not exist (new, high)
`CORPUS/devin/playbooks/` holds 8 files titled `# !lab-doc-audit`, `# !lab-morning-brief`,
`# !lab-weekly-research-synthesis`, …; the same hyphenated macros are listed as the org's playbooks
in `CORPUS/docs/devin/DEVIN_WEB_ORG_SETUP.md:46-52`,
`CORPUS/docs/devin/DEVIN_SKILLS_PLAYBOOKS_SCHEDULES.md:28-35` and `CORPUS/.devin/instructions.md:55-59`,
and are the `playbook` field of both schedule JSONs. Enumerating the live org returns **16 playbooks,
all with underscore macros** (`!lab_doc_drift_audit`, `!lab_morning_brief`, …) — **no `!lab-…` macro
exists**. Doc 13 (`:291-295`) uses the underscore names, i.e. matches reality. This generalises F14:
the schedule JSONs do not merely disagree with doc 13, their macro cannot resolve at all. Scope is
the *namespace*; playbook bodies were not compared.

### F17 — doc 13's legacy inventory contradicts its own rebuild log (new, medium)
`13_DEVIN_WEB_LAB_INTEGRATION.md:8` states "Devin Web has 17 legacy playbooks that will be deleted
and rebuilt" and `:43` "19 notes currently exist, mostly ActGraph-era", while `:460-465` logs both
deletions plus the creation of 16 Lab-era playbooks and 16 Lab-era notes (2026-06-21) and `:471-475`
ticks them ✅ Done. The live org has **exactly 16 playbooks and 16 knowledge notes, all Lab-era**.
Note the direction: the rebuild claims are **true**; the drift is the stale pre-rebuild inventory
left in the present tense. The 2026-08-16 daily lineage registered this as Ghost **D8** ("no evidence
reference"); the live enumeration **closes that doubt**, so it is confirmed here.

### F18 — the terminology map still calls route-to-devin an open decision (new, medium)
`12_TERMINOLOGY_TRANSITION.md:38` maps "Devin Session" to "**route-to-devin** (open decision)" though
`PROCESS_CATALOG.md:15-20` has it Active with a written contract; `:14` scopes the transition to
"Root docs (`00-11`)" though 12-17 exist. Same family as F2/F3/F12. Independently re-verified from
the daily lineage's D4 — whose third reference (`12_TERMINOLOGY_TRANSITION.md:179`) does **not
exist** (the file has 118 lines) and is dropped rather than carried.

### F19 — the ACP plan promises a document number that is already taken (new, low)
`14_LAB_ACP_AGENT_PLAN.md:264` lists `15_LAB_SCHEDULER_OPERATIONS.md` as a file to create, but slot
15 is `15_LAB_CLOCK.md`. The 2026-08-10 run noted this and deliberately did not register it (planned
state, correctly labelled); it is registered now because the *collision*, not the plan, is the
defect. Matches D7.

### F20 — every ledger claim is unverified (new, **Ghost**, high)
No Supabase query was made this session. The parallel lineage reports project `ipfbjwhnhgbxoynqmfxz`
**INACTIVE**; reactivating a paused production database is an external effect requiring review, so it
was deliberately not attempted. Consequence: F1/F4 are proven as **document-level** contradictions
only — whether `lab_log` still exists, whether `migrations/2026-06-21_drop_legacy_lab_log.sql` ran,
and whether the founding chain / `c0551d65…` are admitted are **unknown, not false**. Registered as a
Ghost so the gap is visible rather than implied after three weekly runs. Matches D9.

### F21 — a surface tagged live is not reachable (new, **Ghost**, medium)
`CORPUS/ECOSYSTEM.md:75` tags the passport surface `[partial]` with "record-an-act + live feed live on
`passport.minilab.work`". `GET https://passport.minilab.work/` → **HTTP 404**, while
`GET https://control.minilab.work/` → **200** from the same network (that host is the one
`06_CLI_FOUNDERS_GUIDE.md:248,267` names). A 404 on `/` does not disprove a live feature on another
path or behind auth, and this audit holds no credential for that host — hence a Ghost, not confirmed
drift. Closing it needs the exact URL or an owner receipt.

### F22 — a live knowledge note carries the same stale index as 00_STRUCTURE.md (new, low)
Devin Web knowledge note `note-12fa235c7f534eba9e9118b23688d318` ("Lab Structure"), which presents
itself as "the map of the Meu-Lab repository. Read it first.", is headed "Root doctrine (00-13)" and
stops at `13_DEVIN_WEB_LAB_INTEGRATION.md`; docs 14-17 are absent, exactly as in `00_STRUCTURE.md`
(F8). First finding in this lineage about a doc surface **outside the repo** — fixing the repo does
not fix it. Register-only: this audit does not edit knowledge notes.

## Negative results (recorded, no finding)

- **Relative links:** every Markdown link in every tracked `*.md` outside `_archive/` and `external/`
  resolves — **0 broken relative links**. No finding opened.
- **Playbook/knowledge counts:** doc 13's rebuild log (16 playbooks, 16 notes created 2026-06-21) is
  **corroborated** by the live registries. That claim is verified, not drift.
- **Devin Web schedules:** could not be enumerated (`devin_schedule_manage` → HTTP 403, permission
  `org.schedules.manage` not held). This audit therefore asserts **nothing** about which schedules
  exist; F14/F16 are scoped to the repo's JSON files and the macro registry only.

## Evidence used

In-repo file:line contradictions (F1-F4, F7-F10, F12-F15, F17-F19), the pinned schema and reference
verifier vendored under `external/LogLine-Foundation/` (F13), the authenticated GitHub org listing
(F6, F11; corroborating F5), the live Devin Web playbook and knowledge registries (F16, F17, F22),
unauthenticated HTTP probes (F21), and working-tree listings (F5, F8, F10, F18, F19). Full command
trace in `logs/audit_commands.md`. Nothing external was fabricated; no command is claimed that was
not run.

## Risks / unknowns

- **F5** still needs the `lab` CLI repo (no `cli/`, `src/` or `crates/` path is tracked here and no
  repo pointer is given); not reachable from this org token.
- **F20** is the largest unknown: the ledger was never read. Everything this lineage says about
  `lab_log`/`logline_acts` is about documents, not about data.
- **F21** residual unknown: the live feed may exist on a path this audit did not guess.
- **F6/F11** residual unknown: whether CORPUS/Meu-Lab were deleted, renamed, or merely hidden from
  this token. Absence is meaningful (the token sees the private peers) but is not a deletion receipt.
- **F7/F9** residual unknown: an ACP agent or write-capable MCP build may exist outside this repo.
- **F16** residual unknown: which namespace is canonical. The audit reports that one of the two does
  not resolve; it does not decide that the repo is wrong and Devin Web right.
- **Three audit lineages now exist**: `CORPUS/audit/runs/<date>_doc_drift_audit/` (this one),
  `CORPUS/audit/<date>_doc_drift_audit/` (2026-08-09) and, since 2026-08-16, `runs/<date>/…/DDA-…/`
  at the repo root — three locations and three ID schemes (`Fn`, `DRIFT-nnn`, `Dn`). Content is
  reconciled in one direction again this week (F17-F19 from D8/D4/D7, each independently
  re-verified); picking one location and one ID scheme remains an **owner decision**. Also noted: the
  daily lineage cites two line numbers that do not exist (`12_TERMINOLOGY_TRANSITION.md:179`,
  `HANDOFF.md:382-424` in a 118-line and a 64-line file), so its refs should be re-checked before
  reuse.
- Line numbers are pinned to `958b9ec`; re-verify if the repo moves.

## Next action (NOT taken here — register first, per playbook; NO auto-merge)

- Route the confirmed findings for doc-correction **under review** (e.g. a `route-to-devin` envelope
  citing these content hashes). Do not fix docs silently.
- **F16 first** (highest leverage of the new ones): decide the macro namespace, then fix the losing
  side in one pass — `CORPUS/devin/playbooks/*`, `CORPUS/docs/devin/*`, `CORPUS/.devin/instructions.md`,
  both `CORPUS/devin/schedules/*.json` — and set a real `max_acu_budget` (currently `"TODO"`, which
  `devin-boundary.md` forbids) before either schedule is created.
- F17/F22/F8/F18: one edit pass retiring pre-rebuild inventories and the 00-11/00-13 doc ranges; F22
  lives in Devin Web knowledge, so it needs a knowledge-note update, not a commit.
- F20: an owner-approved ledger read is the only thing that can close it. Until then, all `lab_log`
  findings stay doc-level.
- F13 remains the highest-leverage structural fix: express completion modes as AUX over a flat `when`
  slot, and add the vendored verifier to CI over `CORPUS/contracts/*.json` and audit run folders.
- F5/F21: close only with real evidence (CLI repo; exact URL or owner receipt).
- Nothing here is admitted; nothing was fixed; **do not merge this branch automatically.**

## Content addressing

`logline.receipt.v0`: `tuple_hash = sha256(JCS(nine slots))`,
`content_hash = id = sha256(JCS(record without id/hashes))`, JCS = RFC 8785. Regenerate with
`python3 gen_records.py`; verify with
`node external/LogLine-Foundation/conformance/tools/verify-receipt.mjs <file>`.
See `manifest.json` for every hash. These are run-folder hashes, **not** admitted ledger IDs.
Hashes are not comparable with runs before 2026-08-10 (record-shape change, itself F13).
