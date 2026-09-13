# Morning Brief — 2026-09-13 (projection candidate)

Window: **2026-09-12T13:00:00Z → 2026-09-13T13:00:00Z** (24h).

This is a **projection**, not evidence and not truth. It is a rebuildable function of the timeline;
if it diverges from `public.logline_acts`, this document is wrong. **No admission is claimed.**
Nothing outside this branch (plus one file in the shared automation scratchpad) was changed by the
session that produced it.

Produced under playbook `!lab_morning_brief` with skills `lab-read-first` and `lab-critic`, invoked
through the skill tool from `CORPUS/.agents/skills/` (DOCS clone root as project path).

## Playbook step 2 not executable from this session — ledger not measured this window

The single ledger is `public.logline_acts` in Supabase project `ipfbjwhnhgbxoynqmfxz`.

- `getent hosts ipfbjwhnhgbxoynqmfxz.supabase.co` → no result (exit 2);
  `curl …/rest/v1/logline_acts?select=id` → HTTP `000`. All six automations still carry
  `MCP servers: (none)`.
- No other producer measured the ledger in this window (no producer produced anything at all —
  see Card 1). The last ledger reading anywhere remains the 09-06 audit's `INACTIVE`.

In-window **Act** movement is therefore **unknown, not zero**. Everything below derives from git,
the GitHub API and the Devin automation API — material, not ledger.

## Verified state (this session, first-hand unless attributed)

| Item | Result |
|---|---|
| In-window commits (all branches, 4 repos) | **0** |
| Last commit anywhere | `67d382a` 2026-09-08T13:06:10Z (brief 09-08, PR #77) — **5 days** of silence across DOCS, PROJECTIONS, AUTOMATION, ATLAS |
| In-window PRs opened / reviews / comments | **0 / 0 / 0** (`issues/comments?since=2026-09-12T13:00Z` → 0) |
| In-window run folders | **0** |
| DOCS PRs all-time | **77 open / 0 merged / 0 closed**; PR #77 (09-08) has 0 reviews, 0 review comments |
| `main` HEAD | `958b9ec`, unchanged since 2026-06-21 (**84 days**), one commit; **79** remote heads; repo **public** |
| PROJECTIONS / AUTOMATION / ATLAS | `e12f6cb` / `9b16775` / `d3e1e57` — untouched since June |
| CI | `check-runs` on `67d382a` → **0**; **0** Actions workflows; `repos/…/CORPUS` → **404** (still the wired target of three GitHub-event automations; clone through the git proxy fails "not found") |
| `.devin/config.local.json` on `main` | still tracked, blob `fafe705` **byte-identical, twentieth consecutive brief**; `.gitignore` unchanged |
| Pinned verifier over the 09-08 brief's 2 candidates | **2 / 2** `✓ receipt OK` (Node 22 fetched into session home; system `node` absent, fourth consecutive cycle) |
| Morning Brief automation | `auto-0ab89ae8`, last invocation **2026-09-13T13:00:59Z succeeded** (this session), MCP none |
| Weekly audit automation | `auto-ea47f2ec`, last invocation **2026-09-07T17:00:20Z succeeded**, prompt still names `!lab_doc_audit` |
| Lab Pulse | `auto-8b82c1aa`, last invocation **2026-09-13T12:00:05Z succeeded**, still **0** artifacts ever in git |
| Session visibility | `devin_session_search created_after=2026-09-08` → **403** `Missing required permission 'org.sessions.view'` |
| Brief artifacts | git: **37** morning-brief branches (dates 06-xx…09-08); shared scratchpad: **32** files, last `morning-brief-2026-09-08.md` |

---

## Card 1 — Movement: none. Four daily-brief cycles (09-09…09-12) left no trace anywhere

Zero commits, zero PRs, zero run folders, zero comments in the window — and the same is true for
the four preceding windows. Last cycle's open prediction (c) was "09-08…09-12 silent apart from the
daily brief". Observed: **silent including the daily brief.** No branch, no PR, no scratchpad file
exists for 09-09, 09-10, 09-11 or 09-12, although `auto-0ab89ae8` is `[enabled]` with a daily rrule
and its only exposed field reads "last invocation 2026-09-13 13:00:59 succeeded" (this session).

Whether the automation fired on those four days and produced nothing, fired and failed, or did not
fire at all is **not measurable from this session**: the API exposes only the last invocation, and
session search is 403. This is the same measurement gap as before, but it now hides four missing
artifacts of the brief's own lineage instead of someone else's. Recorded as a Ghost (Card 3), not
as "the automation is broken" and not as "nothing happened".

The one thing that did happen: the Lab Pulse automation reports a successful invocation at
12:00:05Z today, one hour before this session, and — as in every prior cycle — nothing in any repo
corresponds to it.

## Card 2 — Blocker: unchanged in substance, older by five days

- **77 open / 0 merged / 0 reviewed**, `main` at one commit for **84 days**. PR #77 joined the
  queue with no reaction. The 09-08 brief's 2 candidates re-verify clean (2/2) — the material is
  sound and unreachable from `main`, same as the 76 PRs before it.
- **0 check-runs, 0 workflows.** Verifier ran only because this session fetched Node again.
- **F37 still open**: `activate.evidence_closure.v1` requires `evidence_store`, defined nowhere;
  this brief's own evidence-closure candidate therefore remains register-only by construction.
- **Credential on public `main`**: `.devin/config.local.json`, blob `fafe705`, **20th consecutive
  brief**. *No value was printed, copied, rotated or deleted by this session.*
- **Control-plane addressing**: three GitHub-event automations still target the 404 `CORPUS` repo;
  `auto-ea47f2ec` still calls `!lab_doc_audit`.

Nothing on this list moved. The cost of not moving is now measured in a fifth week of a tracked
credential and a sixth week of unmerged audits.

## Card 3 — Ghost: the brief's own lineage has a four-day hole with no owner statement

Three unattributed lineages are now on the board, one of them this brief's:

1. **Daily brief 09-09…09-12** — four expected artifacts, zero present, automation reports
   "succeeded" for the only date it exposes. Unknown, not false; unknown, not "skipped".
2. **Sunday ~23:0x audit lineage** (ten occurrences, last 09-06, session `43ee7fc9…` 403) — not
   in the automation list. Today is Sunday; whether it fires tonight is the first testable event of
   the coming window.
3. **Monday 09:0x weekly research synthesis** — absent for the second consecutive Monday (last
   08-31); the Monday 17:00Z weekly audit (`auto-ea47f2ec`) fired 09-07 and is due again tomorrow.

Carried Ghost: **two memory surfaces, neither canonical** — git holds brief artifacts for **37**
dates, the shared scratchpad **32** files; the gap between them grew by one this cycle (the 09-08
brief is on both; nothing else is on either).

---

## Carried state (verified where possible)

- **Credential on public `main`, 84 days, 20th brief.** Still tracked.
- **Ledger cold in every cycle that has measured it; not measured by anyone this window.**
- **`lab` CLI still absent**; DA-06 ghost unchanged.
- **Four audit lineages / ID schemes** remain live and unreconciled (F-, DA-, DRIFT-AUDIT-001,
  08-30 run folder); no new lineage this window.

## Decisions for Dan (≤3, routed — none executed here)

1. **State whether the daily brief is meant to run every day.** If yes: grant `org.sessions.view`
   to the automation's run identity (or expose invocation history) so a missing artifact can be
   traced to a failed run, an empty run, or no run — today it cannot. If no: change the rrule so
   the schedule and the artifact trail agree. Either answer turns Ghost #1 into a fact in one step.
2. **Rotate the `mcp.devin.ai` bearer token and untrack `.devin/config.local.json`** (20th cycle,
   F34 critical / DA-09 high). Bundled, unchanged: resume Supabase `ipfbjwhnhgbxoynqmfxz` or
   declare the ledger intentionally cold, and attach the read-only Supabase MCP to
   `auto-0ab89ae8`/`auto-ea47f2ec` so step 2 of the playbook becomes executable.
3. **Decide what a merge means here** (carried, 77/0/0): declare unmerged branches the material
   surface and bulk-close, or land a weekly batch; pick one audit lineage/ID scheme and define
   `evidence_store` (or move `evidence_closure` to infra-dependent) while doing so. One workflow
   file (`setup-node` + `verify-receipt.mjs` over `**/*.act.json`) would be the first check-run in
   org history.

*No CI added, no branch merged, no PR closed or reviewed, no automation, schedule or playbook
changed, no Supabase project resumed, no MCP server attached, no doc on `main` modified, no
candidate admitted, no rotation or deletion performed by this session. Node was installed only
under this session's home directory.*

## Candidate records for this brief

Emitted in canon shape (`logline.receipt.v0`, nine flat string slots + AUX, `hashes` + `id`), filled
and checked with the pinned reference verifier (stdout `✓ receipt OK` confirmed). These are
**candidate hashes, not admitted ledger IDs**. Per F37, the evidence-closure record names a process
whose `requires_infra` is undefined; it is register-only and claims no activation.

| Record | file |
|---|---|
| memory-register | `CORPUS/projections/candidate_acts/morning-brief-2026-09-13.memory-register.act.json` |
| evidence-closure | `CORPUS/projections/candidate_acts/morning-brief-2026-09-13.evidence-closure.act.json` |

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across
all four repos; (3) PR review + CI state for DOCS #1–#77; (4) the invocation history of
`auto-0ab89ae8` for 09-09…09-12 (fired / failed / empty / not fired); (5) whether the Sunday
~23:0x lineage fires on 09-13; (6) whether the Monday research synthesis and the Monday weekly
audit fire on 09-14; (7) any access log for the exposed `mcp.devin.ai` credential. No admission is
claimed.
