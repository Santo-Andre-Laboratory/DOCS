# Doc Drift Audit — 2026-08-24 (weekly)

Run folder = **operational evidence, not the ledger**. No record here is admitted.
Skill: `lab-doc-audit`. Read-first: `lab-read-first`. Playbook: `!lab_doc_drift_audit`.
Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ec`. **No auto-merge. No docs were changed.**

## Mission

Detect stale paths, invented wiring, claims without evidence, outdated commands, superseded
documents, and **status tags that disagree with reality** — comparing active docs against the
process layer (`09_processes/lab/`), the pinned canon (`external/LogLine-Foundation/`), the working
tree, the actual `Santo-Andre-Laboratory` GitHub org, the live Devin Web registries, and — new this
week — **this audit's own schedule trigger**. Findings are **registered, not fixed**.

## Where the corpus lives

The standalone `Santo-Andre-Laboratory/CORPUS` repo still returns HTTP 404; the corpus lives inside
**`Santo-Andre-Laboratory/DOCS`** as a top-level `CORPUS/` directory. The audit runs against DOCS.
See F6. The request that triggered this run names `!lab_doc_audit`, which is not a live macro; the
live one is `!lab_doc_drift_audit` (F16).

## Work summary

- Read the rules (`CORPUS/.devin/rules/`), `CORPUS/AGENTS.md`, both skills, and both prior lineages:
  `CORPUS/audit/runs/2026-08-17_doc_drift_audit` (F1-F22, this lineage) and the parallel daily run
  `runs/2026-08-23/doc-audit/DOC-AUDIT-2026-08-23` (D-01…D-09). Neither is merged.
- `origin/main` is still only `958b9ec`, so every prior line reference still resolves; **no carried
  finding could be retired**. Each of F1-F22 was re-read at HEAD anyway — all 22 still hold, with
  F5, F20 and F21 still Ghosts.
- Re-ran the authenticated GitHub org cross-reference for every `ECOSYSTEM.md` status tag, the live
  Devin Web playbook registry (16 playbooks, underscore macros), the knowledge registry, the HTTP
  probes of the surfaces `ECOSYSTEM.md` calls live, and the relative-link sweep.
- **New evidence sources this week:** (a) the trigger metadata of this session plus the commit
  timestamps of six prior weekly audit branches, which together observe a **live recurring schedule**
  no tracked file describes (F27); (b) `CORPUS/schedules/*.yaml`, a temporal surface no prior run in
  this lineage had audited (F28); (c) a path-resolution sweep that separates paths resolving only
  under a `CORPUS/` prefix from paths resolving nowhere (F26).
- 29 findings: 25 confirmed (one `memory-register` + one `evidence-closure` each), 4 Ghosts (F5, F20,
  F21, F29 — `memory-register` only). All 54 records pass the pinned reference verifier.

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
| F16 | high | stale wiring / superseded namespace | yes | carried, open | MR + EC |
| F17 | medium | stale inventory / internal contradiction | yes | carried, open | MR + EC |
| F18 | medium | stale doc / superseded status | yes | carried, open | MR + EC |
| F19 | low | stale path / doc-number collision | yes | carried, open | MR + EC |
| F20 | high | missing evidence | no (**Ghost**) | carried, open | MR only |
| F21 | medium | claim without evidence | no (**Ghost**) | carried, open | MR only |
| F22 | low | stale doc surface (Devin Web knowledge) | yes | carried, open | MR + EC |
| F23 | medium | internal contradiction / claim without evidence | yes | **new** | MR + EC |
| F24 | medium | invented wiring / unrunnable instruction | yes | **new** | MR + EC |
| F25 | low | contradiction / claim without evidence | yes | **new** | MR + EC |
| F26 | low | stale path / un-rebased vendoring | yes | **new** | MR + EC |
| F27 | high | stale status / documented-vs-live drift | yes | **new** | MR + EC |
| F28 | medium | contradiction / competing temporal surfaces | yes | **new** | MR + EC |
| F29 | low | unverifiable external surface | no (**Ghost**) | **new** | MR only |

Carried findings F1-F22 are described in
`CORPUS/audit/runs/2026-08-17_doc_drift_audit/README.md` (and, for F1-F15, the 2026-08-10 run); their
full text lives in this run's records. Only the new ones are expanded below.

### F23 — the CLI source layer is described with three sizes and three layouts (new, medium)
The same single file is given three sizes: `~/cli/src/main.rs` **1684 lines**
(`06_CLI_FOUNDERS_GUIDE.md:114`), `src/main.rs` **1899 lines** (`02_UNIVERSAL_INBOX_V2.md:105`) and
`~/cli/src/main.rs` **~3200 lines** (`17_LAB_FOUNDERS_GUIDE.md:162,882`). Three layouts are also
given: one file (`06_CLI_FOUNDERS_GUIDE.md:14`, `15_LAB_CLOCK.md:264`, `HANDOFF.md:9-45`), a crate
workspace (`15_LAB_CLOCK.md:216-220`) and a further split with a separate `lab-acp` binary
(`14_LAB_ACP_AGENT_PLAN.md:252-257`). This is the **confirmed** part of Ghost F5, carved out: F5 stays
a Ghost because individual `src/main.rs:NNN` citations may be accurate in the CLI repo, but these
claims contradict **each other inside this repo**, which no external repo can reconcile. Matters
because `17_LAB_FOUNDERS_GUIDE.md:162` makes this binary the only writer to `logline_acts`.

### F24 — a "generated" snapshot orders a regeneration nothing can perform (new, medium)
`09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:3-8` declares a generated snapshot derived from
"infrastructure availability checks, configuration presence, secret availability, worker online
status, policy enablement", frozen at `2026-06-21T17:00:00Z`, and closes with "Do not edit this file
manually. Update the source process docs and regenerate." **No generator exists**: the file name
appears in 3 tracked prose lines and 0 code/config lines, there is no `.github/` directory and no CI
workflow, and the only tracked script outside `external/`/`_archive/` is
`CORPUS/tools/validate_professional_pack.py`. This is plausibly the mechanism **upstream of F2** — an
unexecutable regeneration order is how the snapshot froze and kept presenting a deprecated process as
runnable.

### F25 — the two Draft processes get different `kind` values (new, low)
`09_processes/lab/PROCESS_CATALOG.md:55-63` lists `projection-build.v1` with kind `projection`;
`13_DEVIN_WEB_LAB_INTEGRATION.md:118-119` lists the same process as `activate.projection_build.v1`
with kind `rebuildable_read_model`. Neither Draft process has a contract file in
`09_processes/lab/processes/` (TEMPLATE + nine v1 contracts) and no design document for either is
tracked, so the catalog's "exist in design" has no artifact. Low severity: Draft state is honestly
labelled — the defect is the disagreeing `kind` and the unbacked "in design".

### F26 — 23 CORPUS path references still address CORPUS/ as a repo root (new, low)
A sweep of every backticked path-shaped token in tracked `*.md` (outside `_archive/`, `external/` and
audit run folders) resolved each against the citing file's directory, the repo root, and `CORPUS/`.
**23 references in 6 files** resolve only under the `CORPUS/` prefix — including the read-first
pointers an agent actually follows: `CORPUS/.devin/rules/lab-law.md:10` (an always-on rule file, so
it loads into every session here), `CORPUS/.devin/instructions.md:9,25,76-83`,
`CORPUS/.devin/REVIEW.md:8,30,36-39`, and three `CORPUS/docs/devin/*` files. Consequence of the same
consolidation as F6: the CORPUS package kept addressing itself as a repo root. Distinct from F5/F23,
whose unresolved paths point at the absent CLI source, not at files present under another prefix.

### F27 — a live weekly schedule fires at a time no tracked file states (new, high)
This session was created by a **recurring schedule** whose window starts `2026-08-24T17:00:00Z`
(Monday). The same slot has fired on six prior Mondays at ~17:04-17:09Z, corroborated by the commit
timestamps of the resulting audit branches (2026-08-17 17:09Z, 2026-08-10 17:07Z, 2026-08-03 17:04Z,
2026-07-27 17:04Z, 2026-07-20 17:06Z, 2026-06-29 17:08Z). The tracked surfaces say otherwise:
`CORPUS/devin/schedules/weekly_doc_drift_audit.schedule.json` still reads `status:
draft_not_created` with `cron: 0 10 * * 1` Europe/Lisbon, and
`13_DEVIN_WEB_LAB_INTEGRATION.md:241,293` documents the weekly audit as **Sunday 23:00 UTC**
(`0 23 * * 0`). **No tracked surface acknowledges that this schedule exists at all**, and its draft
still carries `max_acu_budget: "TODO"` (F16) with a macro that cannot resolve. Scope limit: the
schedule registry was **not** enumerated (`devin_schedule_manage` → HTTP 403), so this asserts only
the firings observed here, not which schedules exist.

### F28 — three documented times for the daily brief, two clocks for the Lab day (new, medium)
`13_DEVIN_WEB_LAB_INTEGRATION.md:239,291` says 09:00 UTC (`0 9 * * *`);
`CORPUS/devin/schedules/daily_morning_brief.schedule.json` says `30 8 * * *` Europe/Lisbon (07:30Z);
`CORPUS/schedules/daily_research_clock.yaml:22-24` (documented in
`CORPUS/docs/DAILY_WEEKLY_MONTHLY_CYCLES.md:9-24`) puts `reporter_agent / draft_daily_brief` at 11:00
Europe/Lisbon inside an 11-slot role clock. That yaml is cited as authority by
`CORPUS/contracts/registered_daily_research_clock_v1.candidate.act.json:6`, so it is not dead
material; `15_LAB_CLOCK.md:264-275` describes a fourth mechanism (`lab clock` reading due acts from
`logline_acts`). No doc says which governs. Generalises F14 by adding a temporal surface no prior run
in this lineage audited. Paired with F27: none of the documented times is the observed one.

### F29 — GHOST: yesterday's 8 auto-generated repo index notes are not in this session's registry view (new, low)
The 2026-08-23 daily lineage recorded **24** knowledge notes — 16 Lab-era plus 8 auto-generated repo
index notes, one of them an index of `Santo-Andre-Laboratory/CORPUS` (a repo that 404s, F6). This
session's view shows **16 notes total**, 16 at root with 0 folders, and **0 notes pinned** to either
`Santo-Andre-Laboratory/CORPUS` or `…/DOCS`. Whether those 8 were deleted between the runs or exist
but are invisible to the listing this session can call is **not determined**. The tempting finding —
"an autogen note indexes a 404 repo and mis-roots CORPUS paths" — is deliberately **not** made: the
note body was not readable here, and asserting its contents would be reporting another run's
observation as this run's evidence. What *is* this run's evidence is the 24-vs-16 discrepancy, which
is itself why the weekly lineage counts 16 notes and the daily one counted 24. Unknown is not false:
Ghost, do not close.

## Negative results (recorded, no finding)

- **Relative links:** all 13 relative Markdown links in tracked `*.md` outside `_archive/` and
  `external/` resolve — **0 broken**. No finding opened.
- **No carried finding was retired and no carried finding changed severity:** `origin/main` is
  unchanged at `958b9ec`, and re-reading each of F1-F22 at HEAD reproduced it.
- **Playbook/knowledge counts:** doc 13's rebuild log (16 playbooks, 16 notes created 2026-06-21) is
  again corroborated by the live registries (F17 stays confirmed, not re-opened).
- **HTTP probes reproduce last week exactly:** `passport.minilab.work` → 404, `control.minilab.work`
  → 200, `CORPUS` and `Meu-Lab` → 404 authenticated, org repos = `ATLAS`, `AUTOMATION`, `DOCS`,
  `PROJECTIONS`. F6/F11/F21 stand unchanged; no new external finding.
- **The daily lineage's mirror-completeness claim (half of D-09) is not carried.** It was not
  independently reproduced here, so it is neither confirmed nor registered.
- **Devin Web schedules still cannot be enumerated** (`devin_schedule_manage` → HTTP 403, permission
  `org.schedules.manage` not held). F14/F16/F27 are scoped to the repo's JSON files, the macro
  registry, and observed firings only.
- **Supabase was not queried.** The project is documented inactive; reactivating it is an external
  effect requiring review. F20 stays a Ghost by choice, not by oversight.

## Evidence used

In-repo file:line contradictions (F1-F4, F7-F10, F12-F15, F17-F19, F23-F25, F28), the pinned schema
and reference verifier vendored under `external/LogLine-Foundation/` (F13), the authenticated GitHub
org listing (F6, F11, F27; corroborating F5), the live Devin Web playbook and knowledge registries
(F16, F17, F22, F29), unauthenticated HTTP probes (F21), working-tree listings and scripted path
sweeps (F5, F8, F10, F18, F19, F23, F24, F26), and **this session's own trigger metadata** (F27).
Full command trace in `logs/audit_commands.md`. Nothing external was fabricated; no command is
claimed that was not run.

## Risks / unknowns

- **F27 residual unknown:** which schedules exist in Devin Web, who owns them, and what budget they
  hold. The audit observes firings; it cannot read the registry. An owner-side schedule listing is
  the only thing that closes this — and it is the highest-leverage unknown this week, because an
  unlisted schedule with an unresolvable macro and a `"TODO"` budget is exactly what
  `devin-boundary.md` forbids.
- **F29 residual unknown:** deletion vs invisibility of the 8 autogen notes.
- **F5/F23 residual unknown:** which CLI size/layout is current — resolvable only against the CLI
  repo, which no doc names and this token cannot reach.
- **F20** remains the largest unknown: the ledger was never read. Everything this lineage says about
  `lab_log`/`logline_acts` is about documents, not about data.
- **F6/F11 residual unknown:** whether CORPUS/Meu-Lab were deleted, renamed, or merely hidden from
  this token. Absence is meaningful (the token sees the private peers) but is not a deletion receipt.
- **F7/F9 residual unknown:** an ACP agent or write-capable MCP build may exist outside this repo.
- **F16 residual unknown:** which macro namespace is canonical. Note this run was requested with
  `!lab_doc_audit`, a third spelling that resolves nowhere — the audit reports the mismatch and does
  not decide it.
- **Three audit lineages still exist**: `CORPUS/audit/runs/<date>_doc_drift_audit/` (this one),
  `CORPUS/audit/<date>_doc_drift_audit/` (2026-08-09) and `runs/<date>/…/DOC-AUDIT-…/` at the repo
  root — three locations, three ID schemes (`Fn`, `DRIFT-nnn`, `Dn`), and now two different counts
  of the same knowledge registry (F29). Content is reconciled in one direction again this week
  (F23-F26 from D-06/D-03/D-08/D-09, each independently re-verified at HEAD before registering).
  Picking one location and one ID scheme remains an **owner decision**, and it is now a correctness
  problem, not housekeeping.
- Line numbers are pinned to `958b9ec`; re-verify if the repo moves.

## Next action (NOT taken here — register first, per playbook; NO auto-merge)

- Route the confirmed findings for doc-correction **under review** (e.g. a `route-to-devin` envelope
  citing these content hashes). Do not fix docs silently.
- **F27 first this week:** reconcile the live schedule with the repo — record the real cadence, owner
  and budget, retire `draft_not_created` if the schedule exists, and fix the macro (F16) before any
  further schedule is created. Until then this audit runs on wiring no document describes.
- F24 next: either write the generator or stop calling `CURRENT_RUNNABLE_PROCESSES.md` generated —
  and fix F2 in the same pass, since the frozen snapshot is what keeps the deprecated process listed.
- F23/F25/F26: one mechanical pass — pick the current CLI size/layout (or mark it unverified), align
  the Draft `kind` values, and rebase the 23 CORPUS-root-relative pointers (start with
  `.devin/rules/lab-law.md`, which loads every session).
- F28: choose the governing clock (doc 13, the Devin schedule JSONs, or
  `CORPUS/schedules/daily_research_clock.yaml`) and say so in one place.
- F20: an owner-approved ledger read is the only thing that can close it. Until then, all `lab_log`
  findings stay doc-level.
- F13 remains the highest-leverage structural fix: express completion modes as AUX over a flat `when`
  slot, and add the vendored verifier to CI over `CORPUS/contracts/*.json` and audit run folders.
- F5/F21/F29: close only with real evidence (CLI repo; exact URL or owner receipt; owner-side
  knowledge registry view).
- Nothing here is admitted; nothing was fixed; **do not merge this branch automatically.**

## Content addressing

`logline.receipt.v0`: `tuple_hash = sha256(JCS(nine slots))`,
`content_hash = id = sha256(JCS(record without id/hashes))`, JCS = RFC 8785. Regenerate with
`python3 gen_records.py`; verify with
`node external/LogLine-Foundation/conformance/tools/verify-receipt.mjs <file>`.
See `manifest.json` for every hash. These are run-folder hashes, **not** admitted ledger IDs.
Hashes are not comparable with runs before 2026-08-10 (record-shape change, itself F13), and are not
comparable with the 2026-08-17 run for carried findings either, because each record embeds this
run's `run_id` and `when`.
