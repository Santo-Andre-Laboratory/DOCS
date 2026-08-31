# Morning Brief — 2026-08-31 (projection candidate)

Window: **2026-08-30T13:00:00Z → 2026-08-31T13:00:00Z** (24h).

This is a **projection**, not evidence and not truth. It is a rebuildable function of the timeline;
if it diverges from `public.logline_acts`, this document is wrong. **No admission is claimed.**
Nothing outside this branch was changed by the session that produced it.

Produced under playbook `!lab_morning_brief` with skills `lab-read-first` and `lab-critic`, both
**invoked** through the skill tool.

## Playbook step 2 could not be executed — but the reason is now specific

The single ledger is `public.logline_acts` in Supabase project `ipfbjwhnhgbxoynqmfxz`. From this
session, re-checked first-hand:

- `getent hosts ipfbjwhnhgbxoynqmfxz.supabase.co` → no result (exit 2).
- `curl https://ipfbjwhnhgbxoynqmfxz.supabase.co/rest/v1/logline_acts?select=id` → HTTP `000`.
- `mcp_tool list_servers` → **"No MCP servers found"**, matching `auto-0ab89ae8`'s config line
  `MCP servers: (none — triggered sessions get NO MCP tools)`.

New this cycle: **two in-window artifacts contain ledger probes made with the Supabase MCP server**,
so the cause is no longer only "unreachable from the brief". Project `ipfbjwhnhgbxoynqmfxz`
(`santoandre.database`, eu-west-1, Postgres 17.6.1.127) reports `status: INACTIVE`, and `execute_sql`
fails with `Connection terminated due to connection timeout` — captured at 2026-08-30T23:00Z in
`runs/2026-08-30/doc-audit/DRIFT-AUDIT-001/logs/supabase_project_status.txt` and independently at
2026-08-31T09:02Z in `10_research/Synthesis.md` (4 failed calls). The ledger is **paused, not lost**.

In-window **Act** movement therefore remains **unknown, not zero**. Everything below derives from
git, the GitHub API, the Devin automation API and those two artifacts — material, not ledger.

## Verified state (this session, first-hand)

| Item | Result |
|---|---|
| In-window commits (all branches, 4 repos) | **3**, all DOCS: `3b55779` 13:09:25Z, `6cd0b7c` 23:10:51Z, `1d1c697` 2026-08-31T09:06:50Z |
| In-window PRs opened | **3** (DOCS #68, #69, #70) |
| In-window run folders / candidate Acts | **1** (`runs/2026-08-30/doc-audit/DRIFT-AUDIT-001/`) / **17** |
| Pinned verifier over the 17 in-window candidates | **16 pass, 1 fail** (`10_research/Synthesis.candidate.act.json`) |
| DOCS PRs all-time | **70 open / 0 merged / 0 closed**; reviews on #68, #69, #70 → **0 each**; only comment on each is `devin-ai-integration[bot]` boilerplate |
| `main` HEAD | `958b9ec`, unchanged since 2026-06-21 (**71 days**), still one commit; **71** remote heads |
| PROJECTIONS / AUTOMATION / ATLAS | `e12f6cb` / `9b16775` / `d3e1e57` — untouched since June, no in-window commits |
| CI | `check-runs` on `3b55779`, `6cd0b7c`, `1d1c697` → **0 each**; no `.github/workflows`, **0 tags** in any of the 4 repos |
| Morning Brief automation | `auto-0ab89ae8`, `FREQ=DAILY;BYHOUR=13`, last invocation **2026-08-31T13:01:06Z succeeded** (this session), `max_acu_limit: 10`, MCP servers **none** |
| Lab Pulse | `auto-8b82c1aa`, every 6h, last invocation **2026-08-31T12:00:12Z succeeded**, still **0** artifacts ever |
| Weekly audit automation | `auto-ea47f2ec`, `FREQ=WEEKLY;BYDAY=MO;BYHOUR=17`, last invocation still **2026-08-24T17:00:13Z** |
| Ledger | project `INACTIVE`, `execute_sql` times out (see above) |

---

## Card 1 — Movement: the loop restarted, and last cycle's falsifiable prediction resolved in the affirmative

After the longest silence the org has recorded (5d 19h 46m ending 2026-08-30T13:09Z), the window
contains **three** producers, all on their own branches:

| UTC | Commit | PR | Artifact |
|---|---|---|---|
| 08-30 13:09:25 | `3b55779` | #68 | morning brief projection 2026-08-30 + 2 candidates |
| 08-30 23:10:51 | `6cd0b7c` | #69 | `runs/2026-08-30/doc-audit/DRIFT-AUDIT-001/` — 13 findings, 14 candidate Acts, logs, trace, regenerators |
| 08-31 09:06:50 | `1d1c697` | #70 | `10_research/Synthesis.md` weekly research synthesis + 1 candidate |

Two things about `#69` are new rather than repeated:

1. **The 08-30 brief's Card 3 prediction is settled.** It predicted that the unattributed
   Sunday ~23:0x doc-audit lineage would either produce a run folder that night or be shown to have
   stopped with the daily loop. It produced one, at 23:10:51Z. The lineage is **regular and still
   unattributed** — the branch that was the harder-to-explain outcome. No claim is made about what
   dispatches it (Card 3).
2. **That lineage's candidate shape now verifies.** Re-measured first-hand with the pinned
   `verify-receipt.mjs`: the 08-23 Sunday run (`62fa059`) fails **0/12**, the 08-30 run passes
   **14/14**. The Sunday-vs-Monday shape fork reported in the last four briefs is **resolved on the
   Sunday side**, and it was resolved without any review, check or gate observing it.

`DRIFT-AUDIT-001` is also the first run folder in DOCS that follows `RUN_FOLDER_STANDARD` at the
repo-root `runs/` path (`README.md`, `candidate_acts/`, `admission/`, `logs/`, `trace/`,
deterministic regenerators), rather than the `CORPUS/audit/runs/` convention of the Monday lineage.
Two run-folder locations now coexist; neither is declared canonical.

## Card 2 — Blocker: one paused project is the whole ledger gap, and it has an owner and a one-step fix

Previous briefs could only report the ledger as "unreachable" from a session with no MCP tools. This
cycle two other producers reached the Supabase control plane and reported the same specific state:

| Source | Time | Finding |
|---|---|---|
| `DRIFT-AUDIT-001/logs/supabase_project_status.txt` | 2026-08-30T23:00Z | `list_projects` → `ipfbjwhnhgbxoynqmfxz` `status: INACTIVE`; `execute_sql` → connection timeout |
| `10_research/Synthesis.md` §2 | 2026-08-31T09:02Z | `get_project` → `INACTIVE`; 4 calls (`execute_sql` ×3, `list_tables` ×1) all time out |

`list_integrations` in this session confirms the Supabase MCP server is `is_installed: true`,
`is_enabled: true`, scope `org`, and the marketplace entry advertises pause/restore. So the blocker is
**not** capability and **not** (only) wiring: the project itself is paused. Restoring one project is
the single action that makes playbook step 2 executable for every Lab loop — and until it happens,
every process whose evidence obligation resolves against `public.logline_acts` stays at
`pending_completion` by contract, including the 17 candidates produced in this window.

Two constraints are unchanged and were re-verified: **nothing exists that could have caught anything**
— 0 reviews on #68/#69/#70 (0 across #1–#67 measured last cycle), 0 merges, 0 closures, 0 check-runs
on all three in-window commits, 0 workflow directories, 0 tags — and the **control plane still
addresses a repository that does not exist**: `auto-c702967b` (PR Opened → Verification),
`auto-81f4d931` and `auto-cb850409` filter `repository.full_name == Santo-Andre-Laboratory/CORPUS`
(HTTP 404; the corpus is the `CORPUS/` directory inside DOCS), so **three** PRs opened in this window
produced **zero** verification fires. `auto-ea47f2ec`'s prompt still calls `!lab_doc_audit`, which no
playbook defines, and **13** files still carry hyphenated `!lab-…` macro references.

*No automation, trigger, permission, schedule, playbook or MCP configuration was changed by this
session, and no Supabase project was resumed by it.*

## Card 3 — Ghost: the lineages cannot see each other, and this cycle has a concrete instance of the resulting false claim

The 70-PR backlog is usually reported as a review problem. In this window it produced an
**epistemic** failure, first-hand:

- At 2026-08-30T23:10Z, `#69` added `runs/2026-08-30/doc-audit/DRIFT-AUDIT-001/` on its own branch.
- Ten hours later, `10_research/Synthesis.md` (`#70`) states: *"No `runs/` directory exists in this
  repository"* and *"Commands run: `git log --since=2026-08-24` (zero commits)"*.

Both statements are true of `main` (`git log --since=2026-08-24 origin/main` → 0 commits) and false of
the repository as a whole (3 commits, 1 run folder, on branches). The synthesis is scrupulous about
its own limits — it marks G-01..G-03 as Ghosts and refuses to report zero movement — yet it reports
material state that another producer had already created, because unmerged branches are invisible to
a default-branch read. With **0 of 70** PRs ever merged, every lineage reads a 71-day-old `main`.

**Ghost (preserved, not coerced): it is not written down whether artifacts on unmerged branches are
Lab material at all.** If they are, then the synthesis's repo-side claims were wrong and each new
producer will repeat the error. If they are not, then all 33 brief artifacts, both audit lineages and
all 17 in-window candidates are outside Lab memory, and the daily loop has been accumulating
non-material for 71 days. Nothing in the corpus discriminates the two readings, and no session can
settle it — only Dan can (Decision 2).

Second, unresolved item, same root: **the candidate-shape fork did not disappear, it moved.** The
Sunday audit lineage now passes 14/14, but `10_research/Synthesis.candidate.act.json` — created
2026-08-31T09:06Z — fails the pinned verifier on three counts (`json_canonicalization` undefined,
no `hashes` object, no `id`), the same failure mode the Sunday lineage had on 08-23. Three producers,
three shapes, no arbiter: the vendored verifier still runs in **no** check anywhere.

Carried Ghost, unchanged: **two memory surfaces, neither declared canonical** — git now holds **33**
brief artifacts, the shared scratchpad **29**.

Carried Ghost, narrowed: **attribution of the 23:0x lineage is still unreadable, but its producer had
tools this session does not.** `devin_session_interact get` on the session named in
`DRIFT-AUDIT-001/README.md` (`438dd939…`) → **403 Unauthorized**; `devin_schedule_manage list` → **403
`org.schedules.manage`**; `devin_session_search` → 403 as before. What *is* readable: all **6**
automations report `MCP servers: (none)` and none has been updated since June, while both in-window
Supabase probes required that server. **Inference, not evidence:** those two producers were not
started by any of the six readable automations.

---

## Carried state (verified where possible)

- **Credential on public `main`, 71 days.** `.devin/config.local.json` still tracked on `main`, blob
  `fafe705`, byte-identical for a **sixteenth** consecutive brief; `.gitignore` on `main` still holds
  only the two `.DS_Store` entries. Independently registered this window as `DRIFT-012`, severity
  **critical**, by `#69`. *No value was printed, copied, rotated or deleted by this session.*
- **Ledger cold in every cycle that has measured it (~30 consecutive briefs)** — now with a named
  cause (Card 2) rather than a symptom.
- **Documented ledger contradiction still live on `main`.** `13_DEVIN_WEB_LAB_INTEGRATION.md` names
  `public.lab_log` as "the single ledger" and `public.logline_acts` as canonical in the same file;
  registered again this window as `DRIFT-001` (high) by `#69`, still unfixed on `main`.

## Decisions for Dan (≤3, routed — none executed here)

1. **Resume Supabase project `ipfbjwhnhgbxoynqmfxz`, or declare the ledger intentionally cold in
   writing.** It is `INACTIVE`, measured twice in this window from two independent sessions. This is
   the whole of playbook step 2, the reason 17 fresh candidates sit at `pending_completion`, and the
   only blocker in this brief with a single-step fix that no agent may perform.
2. **Declare whether unmerged-branch artifacts are Lab material, then act on it.** Card 3 shows the
   ambiguity already causing a false repo-state claim between two producers ten hours apart. If they
   are material, merge or otherwise land the 70-PR backlog so lineages read the same tree, and pick
   **one** run-folder convention (`runs/` vs `CORPUS/audit/runs/`) and **one** continuity surface
   (git vs scratchpad). If they are not, say so — and the daily loop should stop committing.
3. **Install the already-vendored `verify-receipt.mjs` as the org's first CI check over
   `**/*.act.json`.** It exists, it is pinned and zero-dep, and it would have flagged
   `10_research/Synthesis.candidate.act.json` this morning. Also still open from prior cycles and
   unaddressed here: rotate the `mcp.devin.ai` bearer token and untrack `.devin/config.local.json`
   (16th cycle, public repo, now `DRIFT-012` critical); repair the control-plane addressing
   (`Santo-Andre-Laboratory/CORPUS` 404 → `DOCS`; `!lab_doc_audit` → `!lab_doc_drift_audit`; the
   hyphenated `!lab-…` references); and fix or disable `auto-8b82c1aa`, which has reported
   `succeeded` every 6h since June with zero artifacts ever.

*No CI added, no branch merged, no PR closed, no automation, schedule or playbook changed, no
Supabase project resumed, no MCP server attached, no doc on `main` modified, no candidate admitted,
no rotation or deletion performed by this session.*

## Candidate records for this brief

Emitted in canon shape (`logline.receipt.v0`, nine flat string slots + AUX, `hashes` + `id`), filled
and checked with the pinned reference verifier. These are **candidate hashes, not admitted ledger
IDs**.

| Record | file |
|---|---|
| memory-register | `CORPUS/projections/candidate_acts/morning-brief-2026-08-31.memory-register.act.json` |
| evidence-closure | `CORPUS/projections/candidate_acts/morning-brief-2026-08-31.evidence-closure.act.json` |

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows once project
`ipfbjwhnhgbxoynqmfxz` is resumed; (2) git history across all four repos including every branch;
(3) PR review + CI state for DOCS #1–#70; (4) session origin for the sessions that produced
`6cd0b7c` (23:10Z) and `1d1c697` (09:06Z), which held Supabase MCP tools no readable automation
grants — the single piece of evidence that would close the attribution Ghost; (5) the full invocation
history of `auto-0ab89ae8` for the 08-25 … 08-29 slots, still unexposed; (6) whatever change made the
Sunday audit lineage go from 0/12 to 14/14 between 08-23 and 08-30, and why the research-synthesis
lineage still emits the failing shape; (7) any written decision on whether unmerged-branch artifacts
are Lab material; (8) any access log for the exposed `mcp.devin.ai` credential. No admission is
claimed.
