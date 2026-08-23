# Morning Brief — 2026-08-23 (projection candidate)

Window: **2026-08-22T13:00:00Z → 2026-08-23T13:00:00Z** (24h).

This is a **projection**, not evidence and not truth. It is a rebuildable function of the timeline;
if it diverges from `public.logline_acts`, this document is wrong. **No admission is claimed.**
Nothing outside this branch was changed by the session that produced it.

Produced under playbook `lab_morning_brief` with skills `lab-read-first` and `lab-critic`, both
**invoked** through the skill tool (all 8 lab skills under `CORPUS/.agents/skills/` became available
only after the clone settled — consistent with the 08-19 cycle's own note on that). Card 1 below is
the result of the critic pass refuting this brief's first draft.

## Playbook step 2 could not be executed — ledger unreachable (verified first-hand this cycle)

The single ledger is `public.logline_acts` in Supabase project `ipfbjwhnhgbxoynqmfxz`. Checked here
rather than carried from the last brief:

- `getent hosts ipfbjwhnhgbxoynqmfxz.supabase.co` → no result (exit 2).
- `curl https://ipfbjwhnhgbxoynqmfxz.supabase.co/rest/v1/logline_acts?select=id` → HTTP `000`.
- No ledger MCP server, no `lab` binary, no ledger credential in this session's environment.

Everything below therefore derives from **git, the GitHub API and the Devin automation/playbook API**
— material, not ledger. In-window Act movement is **unknown, not zero**.

## Verified state (this session, first-hand)

| Item | Result |
|---|---|
| In-window commits (all branches, 4 repos) | **0** |
| In-window PRs opened | **0** |
| In-window candidate Acts / run folders | **0 / 0** |
| Last commit anywhere in the org | `9633f46` (DOCS, **2026-08-19T13:10:54Z**) — the 08-19 brief, i.e. **~96h before this window closed** |
| DOCS PRs all-time | **63 open / 0 merged / 0 closed**; `gh api pulls/N/reviews` summed over `N` in 1..63 → **0** |
| `main` HEAD | `958b9ec`, unchanged since 2026-06-21 (**63 days**), still a single-commit branch; **64** remote branches |
| PROJECTIONS / AUTOMATION / ATLAS | `e12f6cb` / `9b16775` / `d3e1e57` — untouched since June |
| CI | `check-runs` on `main` and on `9633f46` → **0**; no `.github/workflows` in any repo; **0 tags** |
| Morning Brief automation | `auto-0ab89ae8`, last invocation **2026-08-23T13:01:07Z succeeded** (this session), rrule `FREQ=DAILY;BYHOUR=13` |
| Weekly audit automation | `auto-ea47f2ec`, last invocation **2026-08-17T17:00:22Z**; next slot 2026-08-24 |
| Ledger | unreachable (above) |

The 08-19 brief's two candidate Acts were re-verified here from copies extracted into `/tmp`:
**2/2 `✓ receipt OK`** under the vendored pinned verifier
(`external/LogLine-Foundation/conformance/tools/verify-receipt.mjs`). Nothing else was produced since.

---

## Card 1 — Movement: the window is empty, and that is the *periodic* state of this loop, not a new failure — a self-refuted claim

The first draft of this brief said this was the series' first fully empty window. **That claim is
false**, and the critic pass killed it. This session recomputed the in-window commit count (all
branches, all four repos) for **every one of the 30 brief dates**:

| Brief date | Weekday | In-window commits |
|---|---|---|
| 07-05, 07-19, 07-26, 08-02, 08-09, 08-16 | **Sun** | **0** |
| every other brief date (24 of 30) | Mon–Thu | 1–10 |

The pattern is exact and has no exceptions in either direction: **every Sunday brief in the series has
an empty window, and every empty window is a Sunday brief.** Today is 2026-08-23, a **Sunday** — the
seventh, with the seventh empty window. Today's emptiness is therefore the loop's *expected periodic
state*, and reporting it as a new failure would have been fake alarm in the same family as fake green.

What the mechanism actually is, measured: the loop covers **Sun–Wed (+ some Thu) and has never once
produced on a Friday or Saturday** in 63 days.

| Metric | Value |
|---|---|
| Brief artifacts in git | **30** (2026-06-22 → 2026-08-19) |
| Weekday coverage | Mon 8, Tue 8, Sun 6, Wed 5, Thu 3, **Fri 0, Sat 0** |
| Gap before this cycle | **4 days** (08-19 → 08-23), equal to 08-12 → 08-16, smaller than 06-23 → 07-05 (12 days) |

Against that regular shape, the **one genuine deviation this week** is narrow and worth naming as such:
Thursday **08-20 is missing**, after Thursday was covered three weeks running (07-23, 07-30, 08-06).
One data point; not yet a trend.

What still **cannot be discriminated**, exactly as in every prior cycle: whether the 08-20/21/22 slots
**did not fire** or **fired and produced nothing**. The automation API exposes only the *last*
invocation (now this session, `2026-08-23T13:01:07Z succeeded`), `max_per_window` is 1 per 86400s, and
`org.sessions.view` is **403** here, so per-slot invocation history is not readable from inside a loop.
Recorded as unknown, not as zero — and note that a Fri/Sat non-fire under `FREQ=DAILY` would itself be
a platform-level fact no brief can establish.

## Card 2 — Blocker, unchanged and now 68 days old: nothing in this org can fail, and the event ring still addresses a repository that does not exist

Re-measured from scratch this cycle, not carried:

| Surface | Measured | Method |
|---|---|---|
| PR reviews | **0** across **63 of 63** PRs | `gh api pulls/N/reviews`, `N` in 1..63, summed |
| PR merges / closures | **0 / 0**, 63 open | `gh pr list --state all` |
| Check-runs | **0** on `main` and on `9633f46` | `gh api commits/<sha>/check-runs` |
| Workflows / tags | **0 / 0** in all four repos | absent `.github/workflows`; `git tag` |
| `main` age | **63 days**, 1 commit, 64 unmerged branches | `git log`, `git branch -r` (excluding `HEAD`) |

`auto-c702967b` (PR Opened → Verification), `auto-81f4d931` (CI Failure Investigation) and
`auto-cb850409` (Release Tag → Evidence Bundle) still filter
`repository.full_name == Santo-Andre-Laboratory/CORPUS`. `gh api repos/Santo-Andre-Laboratory/CORPUS`
→ **404**; `gh repo list` returns exactly DOCS (public), PROJECTIONS, AUTOMATION, ATLAS (private).
`auto-c702967b`'s last invocation is still **2026-06-16T04:10:08Z** — **68 days** and **63 PRs** with
zero verification fires; the other two report no invocation ever, and with 0 tags and 0 check-runs they
would have no event to receive even after a rebind.

The macro-namespace defect (the weekly audit's F16) is also unchanged: **13 files** carry **33**
hyphenated `!lab-…` references, including `!lab-morning-brief` and `!lab-doc-audit` in the two schedule
JSONs under `CORPUS/devin/schedules/`, while the live org exposes **16 playbooks whose macros are all
underscore-formed** — this session was invoked as `!lab_morning_brief`. (Counting note: 33 counts every
occurrence including the eight `# !lab-…` playbook headings; the 08-19 brief's "11" counted a narrower
set. No change is claimed from the difference.)

Both defects are **control-plane state** and unfixable from inside a loop. *No automation, trigger,
permission, schedule, playbook or MCP configuration was changed by this session.*

## Card 3 — Ghost: the series has two memory surfaces and they disagree, so "the last brief" is not a well-defined object

This session began, as its predecessors do, by reading the shared scratchpad — and the newest file
there is **2026-08-18**. The 08-19 brief exists in git (`9633f46`, PR #63) but **not** in the
scratchpad. The divergence runs both ways:

| Surface | Count | Only there |
|---|---|---|
| git (`CORPUS/projections/morning-brief-*.md`, all branches) | **30** | 06-22, 06-23, 07-05, 07-06, 07-07, **08-19** |
| shared scratchpad (`lab_morning_briefs/`) | **26** | **07-12, 07-15** |

Symmetric difference: **8 of 32 distinct dates**. Two cycles (07-12, 07-15) left a scratchpad memory
and no git artifact; six left a git artifact and no scratchpad memory, the most recent being the cycle
immediately before this one.

Why this matters and is not bookkeeping: neither surface is authoritative (the ledger is), but the
scratchpad is what the next session reads as continuity. A cycle that trusts it alone carries the
**08-18** state and silently skips 08-19 — which is exactly the failure mode the doctrine calls
*hidden source of truth* / *drift*. This brief only avoided it by reading git as well.

What remains a **Ghost**, preserved rather than coerced: which surface is *intended* as the brief
series' continuity record, and whether the four dates present in only one of them represent lost work
or duplicate work. The evidence that would settle it is per-session transcripts, and
`org.sessions.view` → **403**.

Also carried, with **no new discriminating evidence this window** (no run folder was produced):
the run-folder convention fork — `CORPUS/audit/runs/<date>_doc_drift_audit/` (6 instances, the
better-verified weekly lineage) vs. `runs/YYYY-MM-DD/<program>/<task-id>/` (5 instances, the shape the
written Run Folder Standard names). The weekly audit's next slot is 2026-08-24, which will supply the
next data point.

---

## Carried state (verified where possible)

- **Credential on public `main`, 63 days.** `.devin/config.local.json` still tracked on `main`, blob
  `fafe705`, byte-identical for a **thirteenth** consecutive brief; `.gitignore` on `main` contains
  only the two `.DS_Store` entries. *No value was printed, copied, rotated or deleted by this session.*
- **Lab Pulse still invisible.** `auto-8b82c1aa` reports `succeeded` at **2026-08-23T12:00:06Z** (every
  6h); its prompt clones `lab-bootstrap`, which returns **404** in this org, and calls `!war_room`; no
  observable artifact in any repo, ever.
- **Ledger cold ~27 cycles.** Unreachable again today; no restore, no read-scoped credential, and no
  written decision that the coldness is intentional.
- **Unattributed producers.** No new ones (nothing was produced). `cdf5f38` (08-16T23:09Z) and
  `28febee` (08-17T09:06Z) remain unexplained.

## Decisions for Dan (≤3, routed — none executed here)

All three are **carried, not new**. They are repeated because each is a single control-plane edit that
only Dan can make, and each has aged another four days.

1. **Rebind the three event-driven automations** from `Santo-Andre-Laboratory/CORPUS` (404) to
   `Santo-Andre-Laboratory/DOCS`, or create the `CORPUS` repo they were written for; and correct the 33
   hyphenated `!lab-…` macro references — starting with the two files under `CORPUS/devin/schedules/`,
   which name macros that cannot resolve. Cost: one string per automation. Current price: 68 days, 63
   unverified PRs.
2. **Rotate the `mcp.devin.ai` bearer token and untrack `.devin/config.local.json`** (`.gitignore` +
   `git rm --cached`; history rewrite separate and optional). Thirteenth cycle, 63 days, public repo,
   control-plane scope. Rotation is the only step that ends the exposure.
3. **Decide whether this loop should keep running on this cadence, and give it one surface and one
   check.** Card 1 shows the loop has a stable Sun–Wed rhythm with a 0-artifact Sunday by construction:
   one cycle in every seven exists only to report that nothing happened. Concretely: (a) install
   `verify-receipt.mjs` over `**/*.act.json` as the org's first CI check, so something can fail;
   (b) name **one** continuity surface for the brief series — git or the scratchpad, not both (Card 3);
   (c) drain or close the 63-PR backlog so loops stop reasoning about a June `main`; and (d) either
   restore `ipfbjwhnhgbxoynqmfxz` with read-scoped access wired into the loops, or write down that the
   ledger is **intentionally cold**. If the answer is "move it to `BYDAY=MO,TU,WE`" or "pause it", that
   is a legitimate decision and cheaper than 30 more projections; what is not legitimate is ~27 cycles
   of silent degradation to git-only with no recorded choice.

*No CI added, no branch merged, no PR closed, no automation or schedule changed, no Supabase project
restored, no doc on `main` modified, no rotation or deletion performed by this session.*

## Candidate records for this brief

Emitted in canon shape (`logline.receipt.v0`, nine flat slots + AUX, `hashes` + `id`), filled and
checked with the pinned reference verifier. These are **candidate hashes, not admitted ledger IDs**.

| Record | file |
|---|---|
| memory-register | `CORPUS/projections/candidate_acts/morning-brief-2026-08-23.memory-register.act.json` |
| evidence-closure | `CORPUS/projections/candidate_acts/morning-brief-2026-08-23.evidence-closure.act.json` |

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all
four repos; (3) PR review + CI state for DOCS #1–#63; (4) the **full invocation history** of
`auto-0ab89ae8` for the 08-20/08-21/08-22 slots and for every Fri/Sat since 06-16 — the evidence that
would discriminate non-fire from empty-fire and settle Card 1's mechanism; (5) per-session transcripts for the cycles behind the 8 divergent brief dates in Card 3;
(6) any access log for the exposed `mcp.devin.ai` credential. No admission is claimed.
