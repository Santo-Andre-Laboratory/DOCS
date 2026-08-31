# Doc Drift Audit — 2026-08-31 (weekly)

Run folder = **operational evidence, not the ledger**. No record here is admitted.
Skill: `lab-doc-audit`. Read-first: `lab-read-first`. Playbook: `!lab_doc_drift_audit`.
Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ec`. **No auto-merge. No docs were changed.**

## Mission

Detect stale paths, invented wiring, claims without evidence, outdated commands, superseded
documents, and **status tags that disagree with reality** — comparing active docs against the
process layer (`09_processes/lab/`), the pinned canon (`external/LogLine-Foundation/`), the working
tree, the actual `Santo-Andre-Laboratory` GitHub org, the live Devin Web registries and — new this
week — **the live automation registry that actually runs the Lab**. Findings are **registered, not
fixed**.

## Where the corpus lives

The standalone `Santo-Andre-Laboratory/CORPUS` repo still returns HTTP 404; the corpus lives inside
**`Santo-Andre-Laboratory/DOCS`** as a top-level `CORPUS/` directory. The audit runs against DOCS.
The request that triggered this run again names `!lab_doc_audit`, which is not a live macro (the
live one is `!lab_doc_drift_audit`) — this week that mismatch is traced to its source in the live
automation prompt (F32), not just to tracked files (F16).

## Work summary

- Read the rules (`CORPUS/.devin/rules/`), `CORPUS/AGENTS.md`, both skills, the live playbook body,
  and both prior lineages: `CORPUS/audit/runs/2026-08-24_doc_drift_audit` (F1-F29, this lineage) and
  the parallel daily run `runs/2026-08-30/doc-audit/DRIFT-AUDIT-001` (DRIFT-001…012 + GHOST-001).
  Neither is merged.
- `origin/main` is still only `958b9ec`. **No carried finding could be retired.** All 156 in-repo
  anchors cited by last week's records were re-resolved programmatically (0 problems) and each
  finding re-read semantically — F1-F28 all still hold.
- **Two Ghosts moved this week, both because a registry that used to be unreadable is readable now:**
  - `devin_automation_manage` works (it is `devin_schedule_manage` that is 403). This closes F27's
    residual unknown — the schedule that fires this audit is named, budgeted and owned — and turns it
    into the registry-level F30.
  - The knowledge listing returns **24** notes, not 16. F29 (deletion vs invisibility) resolves in
    the invisibility direction: nothing was deleted, last week's view was incomplete. Reading the
    autogen note body allowed the content claim last week correctly refused to make → F31.
- 36 findings: 32 confirmed (one `memory-register` + one `evidence-closure` each), 4 Ghosts (F5, F20,
  F21, F29 — `memory-register` only). All 68 records pass the pinned reference verifier.
- **One critical finding** (F34, a tracked credential in a public repo) — the first in this lineage.
  It is registered, not remediated: fixing it is an owner action outside a register-only audit.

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
| F23 | medium | internal contradiction / claim without evidence | yes | carried, open | MR + EC |
| F24 | medium | invented wiring / unrunnable instruction | yes | carried, open | MR + EC |
| F25 | low | contradiction / claim without evidence | yes | carried, open | MR + EC |
| F26 | low | stale path / un-rebased vendoring | yes | carried, open | MR + EC |
| F27 | high | stale status / documented-vs-live drift | yes | carried, **unknown closed** | MR + EC |
| F28 | medium | contradiction / competing temporal surfaces | yes | carried, open | MR + EC |
| F29 | low | conflicting observations of a registry | no (**Ghost**) | carried, **resolved** | MR only |
| F30 | high | documented-vs-live drift / unlisted automation | yes | **new** | MR + EC |
| F31 | medium | stale doc surface outside the repo | yes | **new** | MR + EC |
| F32 | high | invented wiring in the live layer | yes | **new** | MR + EC |
| F33 | medium | stale path / dead wiring (live layer) | yes | **new** | MR + EC |
| F34 | **critical** | security / secret in tracked file | yes | **new** | MR + EC |
| F35 | medium | superseded terminology as current authority | yes | **new** | MR + EC |
| F36 | medium | planned-as-verified / design vs live config | yes | **new** | MR + EC |

Carried findings F1-F29 are described in `CORPUS/audit/runs/2026-08-24_doc_drift_audit/README.md`
(and, for F1-F22, the 2026-08-17 run); their full text lives in this run's records. Only the new
ones, plus the two status changes, are expanded below.

### F30 — six enabled automations run the Lab, and no tracked file describes any of them (new, high)
The live automation registry is readable this week and holds **six enabled automations**, all created
by `danvoulez` between 2026-06-13 and 2026-06-16, all run-as organization: the weekly audit
(`FREQ=WEEKLY;BYDAY=MO;BYHOUR=17`, 15 ACU, last fired `2026-08-31T17:00:17Z` — **this session**), the
morning brief (`FREQ=DAILY;BYHOUR=13`, 10 ACU), a **6-hourly "Lab Pulse"** (5 ACU) that no tracked
file mentions at all, and three GitHub-triggered ones. Against this: both tracked schedule JSONs
still read `status: draft_not_created` with `max_acu_budget: "TODO"` and state different crons
(`0 10 * * 1` and `30 8 * * *`, Europe/Lisbon); `13_DEVIN_WEB_LAB_INTEGRATION.md:288-295` documents
five schedules at yet other times (weekly `0 23 * * 0`, daily `0 9 * * *`); `:245` still says
"Create the following 9 automations". `devin-boundary.md:13` requires every automation to have
budget, scope, owner and kill switch — the live layer has them, and **no tracked surface records
them**, so the repo cannot be used to review what runs. Note the live names assert BRT wall-clock
times over timezone-less UTC rrules, so the names are only correct while BRT = UTC-3.

### F31 — an autogen knowledge note indexes the 404 CORPUS repo with root-relative paths (new, medium)
`note-Santo-Andre-Laboratory-CORPUS-c4d8c3b8-autogen` is scoped "when working in repo
Santo-Andre-Laboratory/CORPUS" (HTTP 404) and teaches a top-level structure of `LAB_PACK.md`,
`packs/santo-andre-lab/`, `packs/santo-andre-lab/vectors/`, `research/fronts/` and `pack.act.json`.
Of these, four resolve **only** under the `CORPUS/` prefix and `pack.act.json` resolves nowhere at
that path (the tracked file is `CORPUS/packs/santo-andre-lab/pack.act.json`). Same defect class as
F26, but on a surface **a repo PR cannot fix** — like F22, this is a Devin Web doc surface. Its
conceptual content is consistent with `CORPUS/LAB_PACK.md`; only scope and paths are drift.

### F32 — live automation prompts order work through a macro, a repo and a tool that don't exist (new, high)
The weekly audit automation's prompt says "using the `!lab_doc_audit` playbook" — that macro does not
exist (live: `!lab_doc_drift_audit`), and **this session received that prompt verbatim**. The
6-hourly Lab Pulse prompt says "Run the Santo André Morning War Room playbook (`!war_room`). Clone
`lab-bootstrap`, validate all `.act.json` files with `loglinecanon`, run the test suite" — the live
macro is `!lab_war_room`, `Santo-Andre-Laboratory/lab-bootstrap` returns HTTP 404, and neither
`lab-bootstrap` nor `loglinecanon` appears in any tracked file outside `_archive/`. That automation
fires four times a day and its runs are reported as **succeeded** — exactly the shape
`no-fake-green.md` forbids. F16 found this namespace defect in tracked files; here it is one layer
out, where it is executable.

### F33 — three enabled GitHub automations filter on a repo that 404s (new, medium)
"PR Opened → Verification", "CI Failure Investigation" and "Release Tag → Evidence Bundle" all
condition on `repository.full_name eq Santo-Andre-Laboratory/CORPUS`. The PR one last fired
`2026-06-16T04:10:08Z` (before the consolidation); the other two never have. Every PR, CI event and
tag of this lineage happens in **DOCS**, where nothing is wired — so the PR-verification loop doc 13
presents as the review mechanism has never run over an audit PR. Doc 13:251-253 wires the same three
to `Santo-Andre-Laboratory/Meu-Lab` (F11), a **third** name that also 404s: doc and live layer are
wrong in different directions.

### F34 — a tracked MCP Bearer token in a public repository (new, **critical**)
`.devin/config.local.json` is **tracked** at the repo root (since `958b9ec`) and contains an
`mcpServers` entry for `https://mcp.devin.ai/mcp` with an `Authorization: Bearer <token>` header.
`Santo-Andre-Laboratory/DOCS` is **public** (`private=false`). The repo's only `.gitignore` ignores
`.DS_Store` and nothing else, while `CORPUS/.devin/config.local.json.example:2` states the file "is
gitignored — never commit secrets", and `CORPUS/.devin/rules/security.md:8` forbids secrets in
tracked material. The token value appears nowhere in this run folder or its logs; it was read only
through a redacting command and **never used**, so its validity is unknown by choice — validity is
not required for the finding. Independently re-verified from the daily lineage's DRIFT-012. This is
the one finding this audit cannot leave to a documentation pass: **owner action** (rotate, untrack,
gitignore, decide on history) is required, and deleting the file here would have destroyed evidence
without rotating anything.

### F35 — always-on rule files make the superseded Gate the current admission authority (new, medium)
`CORPUS/.devin/rules/canon-boundary.md:14-15` — loaded into **every** session in this repo — says
"Devin output is always candidate until it passes the Gate" and "Only the Gate admits consequence";
`CORPUS/.devin/instructions.md:34,37` and `CORPUS/.devin/REVIEW.md:10` repeat it.
`12_TERMINOLOGY_TRANSITION.md:28,31` supersedes exactly this: Gate → "activation boundary /
process contract evaluator", `Candidate → Gate → Act` → `register → evaluate → activate`. The rules'
*intent* (no auto-admit) is doctrinally correct — only the authority they name is dead terminology,
and `:33` keeps "Gate" as a component name, so the term is not banned, just not the admitter.
Highest-reach ActGraph residue left in the repo, by the same argument as F26's `lab-law.md`.

### F36 — every live automation grants zero MCP servers (new, medium)
All six automations report "MCP servers: (none — triggered sessions get NO MCP tools)". Doc 13's
automation design (`:210`, and the `lab.*` tool table at `:347-357`) routes registration and ledger
writes through MCP tools. So even setting F4 aside (those tools have no observable implementation),
the automations documented to use them are configured with **no MCP access at all**. The live
configuration is the *safer* one — `security.md:12` requires privileged write MCP tools off by
default — so doc 13 is the surface that should change, not the automations.

### F27 — status change: residual unknown closed
Last week F27 rested on observed firing times because `devin_schedule_manage` returns HTTP 403. This
week the owning automation is named, with rrule, budget (15 ACU), owner and last invocation. The
documented-vs-live drift itself stays **open**; only the "which schedule, whose, what budget"
unknown is closed. Registry-level statement: F30.

### F29 — status change: Ghost resolved (invisibility, not deletion)
The knowledge listing now returns **24** notes — the 16 Lab-era notes plus the 8 `*-autogen` repo
indexes — so the 8 were never deleted; the 2026-08-24 view was incomplete. The methodological
lesson is kept: a registry count is a per-session view, not a fact about the org, and must be cited
with the session that observed it. The content claim withheld last week is now made as F31, on this
run's own reading of the note body.

## Negative results (recorded, no finding)

- **Relative links:** all 13 relative Markdown links in tracked `*.md` outside `_archive/` and
  `external/` resolve — **0 broken**, third week running.
- **No carried finding was retired and none changed severity:** `origin/main` is unchanged at
  `958b9ec`; 156/156 cited anchors still resolve; each finding was re-read.
- **F26 re-verified with a differently written sweep:** 17 CORPUS-only path refs in 5 files (last
  week's looser tokenizer counted 23). The class persists; the count is method-dependent, so this
  run cites only its own.
- **HTTP probes reproduce exactly:** `passport.minilab.work` → 404, `control.minilab.work` → 200,
  `CORPUS`/`Meu-Lab` → 404 authenticated, org repos = ATLAS, AUTOMATION, DOCS, PROJECTIONS.
- **Playbook registry unchanged:** 16 playbooks, underscore macros; doc 13's rebuild log stays
  corroborated (F17 confirmed, not re-opened).
- **Devin classic schedules still cannot be enumerated** (`devin_schedule_manage` → HTTP 403,
  `org.schedules.manage` not held). F14/F16/F27/F30 are scoped to the repo's JSON files, the macro
  registry, the **automation** registry and observed firings only.
- **Supabase was not queried.** The project is documented inactive; reactivating it is an external
  effect requiring review. F20 stays a Ghost by choice, not by oversight.
- **The daily lineage's DRIFT-005/006 (CLI paths, `lab-256`) were not carried as new findings** —
  they are already covered by F5 (Ghost) and F23, and nothing new was reproducible here.

## Evidence used

In-repo `file:line` contradictions (F1-F4, F7-F10, F12-F15, F17-F19, F23-F25, F28, F34, F35), the
pinned schema and reference verifier vendored under `external/LogLine-Foundation/` (F13), the
authenticated GitHub org and repo listings (F6, F11, F31-F34), the live Devin Web playbook,
knowledge and **automation** registries (F16, F17, F22, F29-F33, F36), unauthenticated HTTP probes
(F21), working-tree listings and scripted path/link sweeps (F5, F8, F10, F18, F19, F23, F24, F26,
F31), and this session's own trigger metadata and prompt (F27, F32). Full command trace in
`logs/audit_commands.md`. Nothing external was fabricated; no command is claimed that was not run.

## Risks / unknowns

- **F34 is the only unknown with a clock on it:** whether the tracked token is still valid, and
  whether it was ever exposed while the repo was public. Neither is answerable from here — the audit
  deliberately did not test the credential. Treat it as live until an owner says otherwise.
- **F30 residual unknown:** the classic-schedule surface is still unreadable (403), so "six
  automations" is the complete *automation* picture, not necessarily the complete *scheduled work*
  picture. Two enabled automations (`Lab Pulse`, and the CORPUS-scoped GitHub three) have no
  documented owner beyond their creator field.
- **F32 residual unknown:** what the Lab Pulse sessions actually did four times a day for eleven
  weeks. The registry says "succeeded"; that is the registry's word, and this audit did not read
  those sessions. Reading them is the cheapest next evidence step in the whole lineage.
- **F20** remains the largest unknown: the ledger was never read. Everything this lineage says about
  `lab_log`/`logline_acts` is about documents, not data.
- **F5/F23 residual unknown:** which CLI size/layout is current — resolvable only against the CLI
  repo, which no doc names.
- **F6/F11/F33 residual unknown:** whether CORPUS/Meu-Lab were deleted, renamed, or hidden from this
  token. Absence is meaningful (the token sees the private peers) but is not a deletion receipt.
- **F7/F9/F36 residual unknown:** an ACP agent or write-capable MCP build may exist outside this repo.
- **F16/F32 residual unknown:** which macro namespace is canonical. Three spellings are now in play
  (`!lab_doc_drift_audit` live, `!lab-doc-audit` in tracked JSON, `!lab_doc_audit` in the live
  automation prompt); the audit reports the mismatch and does not decide it.
- **Three audit lineages still exist** — `CORPUS/audit/runs/<date>_doc_drift_audit/` (this one),
  `CORPUS/audit/<date>_doc_drift_audit/` (2026-08-09) and `runs/<date>/…/DRIFT-AUDIT-…/` at the repo
  root — three locations and three ID schemes (`Fn`, `DRIFT-nnn`, `Dn`). Content was reconciled in
  one direction again (F34/F35 from DRIFT-012/DRIFT-010, each independently re-verified at HEAD).
  Picking one location and one ID scheme remains an **owner decision**.
- Line numbers are pinned to `958b9ec`; re-verify if the repo moves.

## Next action (NOT taken here — register first, per playbook; NO auto-merge)

- **F34 first, ahead of everything else in this lineage:** rotate the MCP token, untrack
  `.devin/config.local.json`, add it (and `**/config.local.json`) to `.gitignore`, and decide whether
  the public history needs rewriting. This is the only finding where delay has a cost that grows.
- **F30/F32/F33 next, as one owner pass over the live automation layer:** record the six automations
  in a tracked surface (or retire the `draft_not_created` JSONs), fix the two prompts that name
  `!lab_doc_audit` / `!war_room` / `lab-bootstrap` / `loglinecanon`, and re-point the three
  GitHub automations from `…/CORPUS` to `…/DOCS`. Until then this audit runs on wiring no document
  describes, and three review automations cannot fire.
- **Read the Lab Pulse sessions** (F32) before deciding whether that automation should keep running.
- F24: either write the generator or stop calling `CURRENT_RUNNABLE_PROCESSES.md` generated — and fix
  F2 in the same pass, since the frozen snapshot is what keeps the deprecated process listed.
- F35/F26: one mechanical pass over `CORPUS/.devin/` — replace Gate-as-admitter with the activation
  boundary, and rebase the CORPUS-root-relative pointers. Both files load into every session.
- F28/F14: choose the governing clock and say so in one place, now that the live cadences are known.
- F13 remains the highest-leverage structural fix: express completion modes as AUX over a flat
  `when` slot, and add the vendored verifier to CI over `CORPUS/contracts/*.json` and run folders.
- F20/F5/F21: close only with real evidence (owner-approved ledger read; the CLI repo; an exact URL
  or owner receipt).
- Route the confirmed findings for doc-correction **under review** (e.g. a `route-to-devin` envelope
  citing these content hashes). Do not fix docs silently.
- Nothing here is admitted; nothing was fixed; **do not merge this branch automatically.**

## Content addressing

`logline.receipt.v0`: `tuple_hash = sha256(JCS(nine slots))`,
`content_hash = id = sha256(JCS(record without id/hashes))`, JCS = RFC 8785. Regenerate with
`python3 gen_records.py`; verify with
`node external/LogLine-Foundation/conformance/tools/verify-receipt.mjs <file>`.
See `manifest.json` for every hash. These are run-folder hashes, **not** admitted ledger IDs.
Hashes are not comparable with runs before 2026-08-10 (record-shape change, itself F13), nor with
the 2026-08-24 run for carried findings, because each record embeds this run's `run_id` and `when`.
Records for F27 and F29 additionally carry a `resolution` AUX field, emitted only for findings whose
status changed this week.
