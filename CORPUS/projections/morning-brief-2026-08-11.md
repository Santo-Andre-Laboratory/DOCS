# Lab Morning Brief — 2026-08-11 13:00 UTC

> **Projection candidate, not truth.** Not an admitted Act, not evidence closure.
> No merge, publication, notification, admission or other external consequence was created by
> this session. `public.logline_acts` was **not** queried from this session.

Window: `2026-08-10T13:00:00Z` → `2026-08-11T13:00:00Z`.
Produced under playbook `lab-morning-brief` with skill `lab-read-first`. Rebuildable.

## What changed vs the prior cycle

- **Two in-window commits, two PRs, and — for the first time in this series — an artifact that is
  fully attributable to a known automation.** `b69e96d` (08-10T13:08:45Z, the 08-10 brief → PR #53)
  and `8fba524` (08-10T17:07:21Z, the weekly doc drift audit, **33 files / +2755 lines** → PR #54).
  The doc-audit automation `auto-ea47f2ec…` (`FREQ=WEEKLY;BYDAY=MO;BYHOUR=17`) reports
  **last invocation 2026-08-10T17:00:43Z (succeeded)** and the audit commit landed **17:07:21Z** —
  a 6.5-minute gap on the exact rrule. Yesterday's Card 1 ghost therefore **narrows**: the
  *scheduled* audit loop is now observed producing its artifact; what remains unattributed is the
  **08-09 audit** (Sunday 23:09Z) and the **08-10 weekly synthesis** (no matching automation at all).
- **This session recomputed run-folder hashes for the first time in the series — and they hold.**
  Re-running `gen_records.py` inside `CORPUS/audit/runs/2026-08-10_doc_drift_audit/` left the working
  tree **clean** (`git status --porcelain` → 0 lines): all **29** records reproduce byte-identically.
  All 29 also **pass** the pinned reference verifier
  (`external/LogLine-Foundation/conformance/tools/verify-receipt.mjs`, 0 failures). That is
  first-hand verification of the *deterministic rebuildability* the audit claims — a standing item
  in every prior rebuild request, now closed **for this run folder only**. It verifies form, not
  the findings, and it is **not** admission.
- **The audit's own record shape changed to canon, self-implicatingly.** Its finding **F13** is that
  the *documented* record shape (nested `when`, `AUX` as a tenth slot) **fails** the pinned
  `logline.receipt.v0` schema, so from this run on the lineage emits nine flat string slots + top-level
  AUX + `hashes`/`id`. It states plainly that **hashes are not comparable across the shape change**.
  15 findings: F1–F10 carried (F5 still Ghost), **F11–F15 new** (Meu-Lab 404 wiring; deprecated
  `devin_session` examples; the canon shape defect; schedule JSON vs doc macro/cron/timezone drift with
  `max_acu_budget: "TODO"`; duplicate section 2.5 hiding doc 13's own correction).
- **A new structural fork appeared: two parallel audit lineages.** `CORPUS/audit/runs/<date>…`
  (F-numbering, this cycle) and `CORPUS/audit/<date>…` (DRIFT-/GHOST- numbering, 08-09). The 08-10 run
  **reconciled the content in one direction** (re-verifying the 08-09 drifts itself rather than copying
  them) and explicitly declines to pick a location or ID scheme, calling that an owner decision.
  Neither branch is merged, so `main` is unaffected — and both lineages now sit in the same unread backlog.
- **The ledger was not read for the ~21st consecutive cycle.** `mcp_tool list_servers` →
  **"No MCP servers found."**; the Morning Brief automation still reports `MCP servers: (none)`; Supabase
  MCP remains `is_installed: true, is_enabled: true, installation_scope: org` and attached to **0 of 6**
  automations. The `INACTIVE` project claim (`ipfbjwhnhgbxoynqmfxz`) is now repeated by a **third**
  artifact (the 08-10 audit's risks section) but is still **second-hand**; this session could not verify it.
- **The bearer token is still on `main` of the org's only public repo — now ~51 days, byte-identical for
  a seventh consecutive brief.** `.devin/config.local.json` **tracked**, blob **`fafe705`**; redacted
  key-path dump again shows exactly `/mcpServers/devin-platform/{url,transport,headers/Authorization}`;
  `gh repo list` re-confirms **DOCS PUBLIC** (the other three private). **No remediation evidenced.**
- **Everything else re-verified unchanged:** PRs #53/#54 **0 reviews each**; `commits/main/check-runs`
  → **0**; no `.github/workflows` in any repo; PROJECTIONS `e12f6cb`, AUTOMATION `9b16775`, ATLAS
  `d3e1e57` untouched; standalone `CORPUS` repo still **404**; `main` still `958b9ec` (**~51 days**);
  `00_STRUCTURE.md` still titled `Meu-Lab` and still claims "309 arquivos úteis"; all 6 automations
  enabled, owner `danvoulez`, all `MCP servers: (none)`; `org.sessions.view` and
  `org.schedules.manage` both still **403**.

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `00_STRUCTURE.md` + `11_VISION.md` on `main`. Canon separations intact (registration permissive / activation contractual; projection ≠ authority; unknown ≠ false; 1–3 cards per cycle). | `00_STRUCTURE.md` is itself a standing drift finding (F8). |
| `lab-read-first` | Read from `DOCS/CORPUS/.agents/skills/lab-read-first/SKILL.md`; procedure followed (inspect state → identify evidence → smallest useful work → result with unknowns → candidate, no admission). | — |
| `public.logline_acts` | **Not queried by this session**: `mcp_tool list_servers` → none; no `lab`/`supabase`/`psql` on PATH; no ledger credentials in env; the Morning Brief automation attaches no MCP server. | In-window Act movement is **unknown, not zero**. |
| Ledger project state | **Third-hand now, still unverified**: 08-09 audit, PR #52 and the 08-10 audit all report project `ipfbjwhnhgbxoynqmfxz` `INACTIVE` / connection timeouts. | Repetition across sibling artifacts is **not** independent confirmation. |
| Git | Fresh clones of DOCS / PROJECTIONS / AUTOMATION / ATLAS (standalone `CORPUS` → not found). `git log --all --since=2026-08-10T13:00Z` → **2 commits, both DOCS** (`b69e96d`, `8fba524`); 0 in the other three. `main` unchanged `958b9ec`. Remote branches **56** (was 54). `pushedAt` **2026-08-10T17:07:29Z**. | Authoritative for git; silent about the ledger. |
| Pull requests | DOCS **54 open / 0 merged / 0 closed** all-time; **2 opened in-window** (#53 brief, #54 audit); `reviews` length **0** on both. PR #54 = 1 commit, +2755, 33 files. | Review absence is observable; off-platform review is not. |
| CI | `commits/main/check-runs` → `total_count: 0`; no `.github/workflows` in any of the 4 repos. | Absent CI ≠ passing CI. |
| Automations | 6 enabled, all `danvoulez`, **all `MCP servers: (none)`**. In-window fires: doc audit **08-10T17:00:43Z** (succeeded, budget 15 ACU, 1/week), Lab Pulse last **08-11T12:00:40Z** (succeeded, 5 ACU, 4/day), Morning Brief **08-11T13:01:03Z** (this session, 10 ACU, 1/day). | Per-fire transcripts unreadable (403), so "succeeded" is a platform outcome, not a Lab one. |
| Run folders | `CORPUS/audit/runs/2026-08-10_doc_drift_audit/` on branch `devin/1786381403-…`: README, `gen_records.py`, `manifest.json`, `logs/audit_commands.md`, **29 records**. **Generator re-run → tree clean; all 29 records pass the pinned verifier.** Not on `main`. | Verifies determinism + schema conformance, **not** the truth of the findings, and confers **no admission**. |
| Sessions / schedules | `devin_session_search(created_after=1786453200)` → **403 `org.sessions.view`**; `devin_schedule_manage list` → **403 `org.schedules.manage`** (both re-attempted). | The 08-09 audit / 08-10 synthesis producers and the 08-07/08-08 fires remain unreadable. |
| Secret on `main` | `git ls-files -s .devin/config.local.json` → tracked, blob `fafe705…`; redacted key-path dump (keys only, no values); `gh repo list` → DOCS **PUBLIC**. | Validity, and whether it was ever fetched, remain **unknown** — no access-log surface. |
| Prior briefs | `~/scratchpad/lab_morning_briefs/`: **21 files**, 07-12 → 08-10. Missing **07-16/17/18, 07-24/25, 07-31, 08-01, 08-07, 08-08**. Weekday tally: Sun–Thu **21/23**, Fri **0/4**, Sat **0/4**. | A missing file evidences a missing artifact, not a missing fire. |

## Cycle cards

### Card 1 — Movement (new, and the first *verified* movement in this series): the audit loop is attributable, deterministic and schema-conformant

Three independent things landed together this cycle. (a) **Attribution**: the weekly doc-audit
automation fired at **08-10T17:00:43Z** on its exact rrule and its artifact was committed **6.5 minutes
later** — the first in-window artifact in this series traceable end-to-end to a documented,
budgeted, owned automation. (b) **Determinism**: this session re-ran the run folder's own generator and
the tree came back **clean** — 29 records byte-identical, which is what "rebuildable projection"
is supposed to mean and what five prior briefs asked for and could not do. (c) **Conformance**: all 29
records pass the **pinned** verifier, and the lineage changed its record shape to canon *because its own
finding F13 says the documented shape is not conformant* — the audit graded itself and lost. That is the
Lab's stated method working. What it is **not**: admission. The findings are still unread material on an
unmerged branch, `main` has not moved, and form-checking 29 records says nothing about whether the 15
drifts are correctly judged.

### Card 2 — Blocker (carried, high, seventh consecutive cycle): the `mcp.devin.ai` bearer token is still on `main` of the org's only public repo

`DOCS/.devin/config.local.json` remains **tracked** and byte-identical (blob `fafe705`), carrying an
`Authorization` header for the Devin MCP control plane for **~51 days**, since the repository's initial
commit, in the **only repo the org reports as PUBLIC** (re-confirmed today: DOCS public, ATLAS /
AUTOMATION / PROJECTIONS private). It violates the Lab's own rule ("secrets never go into docs, prompts,
candidate Acts, run reports, or screenshots") and its blast radius is **outside** the Lab: that token
addresses the control plane that runs these loops, while the boundary rule says "no agent may expand its
own permissions". Remediation has two independent parts: **rotate the credential** (the only step that
ends exposure) and **untrack the file** (`.gitignore` + `git rm --cached`; history rewrite separate and
optional). This session did not print, copy, rotate or delete anything — only key *paths* were dumped.
Routed to Dan for the **seventh** consecutive brief with no evidenced change.

### Card 3 — Blocker (carried, sharpening): verified material is accumulating faster than anything can admit it

Card 1 is good news that makes this worse. The Lab can now demonstrate a loop that fires on schedule,
produces hash-reproducible, schema-conformant records, and audits itself honestly — and the output goes
into a backlog of **54 open PRs, 0 ever merged, closed or reviewed**, behind a `main` frozen **~51 days**,
across **56 remote branches**, with **no CI** and **no recorded Gate or backlog policy anywhere in the
repos**. Two *competing audit lineages* now coexist there (`CORPUS/audit/runs/…` with F-numbering,
`CORPUS/audit/…` with DRIFT-/GHOST- numbering), each holding hashed candidate sets, and the 08-10 run
correctly refuses to pick a winner because that is an owner decision. Meanwhile the input the whole
system is supposed to read — `public.logline_acts` — has been unreadable for ~21 cycles and is now
reported paused by three sibling artifacts that this brief still cannot verify. The failure mode is no
longer "the Lab produces nothing"; it is **"the Lab produces well-formed evidence that nothing consumes"**,
which the vision names directly: observation is not consequence.

`if_doubt`: rebuild this projection from `logline_acts`, git history, PR review/CI state, run-folder hash
recomputation across **both** audit lineages, the schedule/automation inventory **including any surface
outside the six known automations**, and per-session transcripts, once ledger, session and schedule
access exist.

## Movement

- **2 in-window commits**, both DOCS, both on branches: `b69e96d` (08-10T13:08:45Z, 08-10 brief, 3 files)
  and `8fba524` (08-10T17:07:21Z, weekly doc drift audit, **33 files / +2755**). 0 commits in
  PROJECTIONS / AUTOMATION / ATLAS. `main` unchanged (`958b9ec`, ~51 days).
- **2 in-window PRs opened** (#53, #54); **0 merged, 0 closed, 0 reviewed**. Backlog **52 → 54**; remote
  branches **54 → 56**. Cumulative admissions: still **zero**.
- **1 new run folder** (`CORPUS/audit/runs/2026-08-10_doc_drift_audit/`, on a branch), containing 29
  records + generator + manifest + full command log. `main` still has **no** `CORPUS/audit/` at all.
- **Substantive content produced in-window** (material, not truth): 15 doc-drift findings — 14 confirmed,
  1 Ghost (F5) — of which **5 are new** (F11 Meu-Lab 404 wiring in three docs; F12 examples still
  instantiating the deprecated `devin_session` contract; **F13** documented record shape not conformant
  to the pinned canon; F14 schedule JSONs disagreeing with their own doc on macro/day/hour/timezone with
  `max_acu_budget: "TODO"`; F15 duplicate section 2.5 hiding doc 13's own self-correction), plus a
  one-directional reconciliation of the parallel 08-09 lineage into this one.
- **New evidence produced by this session (first-hand):** the audit's automation attribution (rrule
  + last invocation 08-10T17:00:43Z vs commit 17:07:21Z); **generator re-run → working tree clean, 29/29
  records reproduced**; **29/29 records pass the pinned `verify-receipt.mjs`**; 0 reviews on #53/#54;
  `check-runs` 0 on `main`; token blob unchanged for a seventh cycle with DOCS visibility re-confirmed
  PUBLIC; `mcp_tool list_servers` → none; both self-audit permissions re-attempted and still 403;
  weekday tally updated to **21/23 Sun–Thu, 0/4 Fri, 0/4 Sat**. **No documentation was modified.**

## Blockers

1. **Live credential on `main` of the org's only public repo** (Card 2) — ~51 days, unrotated, tracked,
   byte-identical across seven remediation cycles.
2. **Ledger unreadable, and reportedly paused upstream of the wiring** (Card 3): Supabase MCP installed +
   enabled org-wide, attached to **0 of 6** automations; project reportedly `INACTIVE` per three sibling
   artifacts, none verifiable here. Playbook step 2 has not run in ~21 cycles.
3. **Activation boundary effectively closed:** 54 open PRs, 0 ever merged/closed/reviewed; `main` frozen
   ~51 days; 56 remote branches; no recorded Gate or backlog policy. Backlog grows ~2–3/day on active
   days while admissions stay at zero.
4. **Two competing audit lineages with different ID schemes and locations**, both unmerged, both holding
   hashed candidate sets. The 08-10 run reconciled content one-way and correctly refused to choose.
5. **A partially unenumerated session-producing surface** (narrowed, not closed): the 08-09 audit and the
   08-10 synthesis still match no automation, and both claim Supabase MCP tooling none of the six has;
   `org.schedules.manage` **403** blocks the settling read.
6. **4 of 6 automations still target non-existent references:** Pulse → `lab-bootstrap` (404) + `!war_room`
   (no such macro); Verification / CI-Failure / Release-Tag → `Santo-Andre-Laboratory/CORPUS` (404). The
   audit's F11 adds the docs' `Meu-Lab` (404) wiring.
7. **No CI in any repo** (0 check-runs on `main`) — and F13 is exactly the class of defect the vendored
   verifier would catch in CI, which this session just demonstrated runs in seconds.
8. **Self-audit surfaces permission-denied:** `org.sessions.view` **403**, `org.schedules.manage` **403**.

## Risks / ghosts

1. **`ghost.unattributed-session-surface.2026-08-03→08-10`** — **narrowed**: this cycle's audit is
   attributable to `auto-ea47f2ec…`, so the pattern is no longer "artifacts generally unattributable".
   Two artifacts (08-09 audit, 08-10 synthesis) remain unmatched and claim DB tooling the six lack.
   Owner, budget, scope, kill switch still unobservable. Unknown ≠ false.
2. **`ghost.ledger-project-inactive.2026-08-09`** — carried, still **second-hand** (now repeated by a
   third artifact). Repetition among siblings is not independent confirmation.
3. **`ghost.token-exposure-window.2026-06-21→08-11`** — carried; ~51 days public, unrotated; whether the
   token was ever fetched or used is unknown. Absence of a known incident is not evidence of none.
4. **`ghost.ledger-window-unreadable.2026-08-11`** — carried; in-window Act movement unknown, not zero.
   Registration is permissive and need not touch a repo, so a git-only window is silent, not empty.
5. **`ghost.audit-lineage-fork.2026-08-10`** — new: two lineages, two ID schemes, two paths, both unmerged.
   Which is canonical is unknowable from here; a wrong pick later silently orphans one hashed record set.
6. **`ghost.hash-comparability-break.2026-08-10`** — new: the record-shape change means pre-08-10 and
   post-08-10 hashes for the *same* finding differ by construction. Verified today only for the new shape;
   any cross-run hash equality claim is invalid by design, and the audit says so itself.
7. **`ghost.brief-cadence-gap.2026-07-16→08-08`** — carried; 9 missing artifacts, 8 of them Fri/Sat, cause
   unreadable (403 ×2). Every "unchanged" claim in this series carries a weekly 2-day blind spot.
8. **`ghost.lab-pulse-invisible-work.2026-06→08`** — carried; two dead references in one prompt, ~4
   fires/day, per-fire outcome permission-denied.
9. **`ghost.da-001-origin.2026-07-26`** — still open; session-level read access still 403.
10. **Verification mistaken for admission** — the sharpest risk *created* by this cycle. "29/29 reproduce
    and pass the verifier" is a statement about **form**, on an **unmerged branch**, with **no Gate**.
    It must not be read as the findings being accepted, nor as `main` being correct.
11. **Fake green:** absent CI is not passing CI; "succeeded" is compatible with a 404 clone target and a
    nonexistent macro (Pulse) and, on 08-07/08-08, with zero artifacts.
12. **Privilege-escalation risk in the fix itself:** the remedy for the ledger gap attaches a privileged
    SQL tool to unattended loops. Sequence hygiene (Card 2) first; prefer read-scoped access.
13. **Decision-loop fatigue.** Ledger access, Gate policy, the exposed token and mis-targeted automations
    have recurred across ~22 briefs with no recorded decision. Any off-ledger decision is recorded nowhere
    observable.
14. **Candidate misuse.** This file must not become a hidden source of truth or be read as admission.

## Decisions for Dan (≤3)

1. **Rotate the Devin MCP token and untrack `.devin/config.local.json` — today.** Rotation is the only
   step that ends exposure; `.gitignore` + `git rm --cached` stops re-publication; history rewrite is
   optional and separate. ~51 days on the org's only public repo, byte-identical across seven briefs.
   *No rotation, deletion or history change was performed by this session.*
2. **Open the Gate on the one thing that is now provably clean: adopt CI + admit or triage the audit
   lineage.** Two concrete sub-decisions, both cheap: (a) pick **one** audit location and ID scheme
   (`CORPUS/audit/runs/…`+F-numbers vs `CORPUS/audit/…`+DRIFT-numbers) so a hashed record set stops being
   orphaned; (b) add the **already-vendored** `verify-receipt.mjs` as the repo's first CI check over
   `CORPUS/**/*.act.json` — this session ran it over 29 records in seconds with 0 failures, so the cost is
   known and the Lab stops having "no CI" as a standing blocker. Then state the backlog rule: **54 open
   PRs, 0 admitted** — (a) admit/merge Gate-ready receipts, (b) keep loops register-only and stop routing
   them through PRs, or (c) triage-close under a stated rule. *No merge, close, admission, CI change or
   configuration change was performed by this session.*
3. **Decide the ledger: restore `ipfbjwhnhgbxoynqmfxz` (with read-scoped access wired to the brief) or
   declare it intentionally cold.** Three artifacts now report it paused and none of them verified it;
   attaching the Supabase MCP alone would not make it readable if that is true. "Cold ledger" is a
   legitimate answer, but it must be **stated**, because three loops (brief, weekly synthesis,
   `lab clock`) name it as their primary input and silently degrade to git-only. Optionally grant
   `org.sessions.view` / `org.schedules.manage` so the brief can close ghost 1 itself instead of
   re-raising it. Do this **after** decision 1.
   *No restore, resume, permission change or automation change was performed by this session.*

## Candidate records for this brief

Emitted in **canon shape** (nine flat string slots + top-level AUX + `hashes`/`id`), the first brief in
this series to do so, following the 08-10 audit's finding F13. Both pass the pinned verifier
(`verify-receipt.mjs` → `✓ receipt OK`). These are candidate hashes, **not admitted ledger IDs**:

| Record | `content_hash` = `id` |
|---|---|
| `candidate_acts/morning-brief-2026-08-11.memory-register.act.json` | `1a23dd410d62…` (full value in the record itself; see note below) |
| `candidate_acts/morning-brief-2026-08-11.evidence-closure.act.json` | `8725d9461293c4f83c3241e8c5d1abe9fc254264eb0c8a83574ab779c2399603` |

Earlier briefs in this series carried no `hashes` block, so **their hashes are not comparable with these**
— the same break the audit records as its own limitation.

The memory-register record's `source_file_sha256`
(`da289dfabc884421d9696602445a605cbde996cba6810bf63eca07994824243c`) is the digest of **these markdown
bytes before this line and the truncated hash above were written**, so it will not match a fresh
`sha256sum` of the final file — the record digests its own subject, which then cites the record. Stated
rather than hidden; `content_hash` is unaffected (it covers only the record).

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows (after the project's state is
settled); (2) git history across all four repos; (3) PR review + CI state for DOCS #1–#54; (4) hash
recomputation across **both** audit lineages — done here for `CORPUS/audit/runs/2026-08-10_doc_drift_audit/`
(29/29 reproduced, 29/29 verifier-clean), **still outstanding** for `CORPUS/audit/2026-08-09_doc_drift_audit/`;
(5) the full org schedule/automation inventory **plus any trigger surface outside the six known
automations**, and per-session transcripts for the sessions that produced PR #51 and PR #52 and for the
missing **2026-08-07** and **2026-08-08** Morning Brief fires; (6) any access log for the exposed
`mcp.devin.ai` credential. No admission is claimed.
