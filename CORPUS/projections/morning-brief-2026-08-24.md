# Morning Brief — 2026-08-24 (projection candidate)

Window: **2026-08-23T13:00:00Z → 2026-08-24T13:00:00Z** (24h).

This is a **projection**, not evidence and not truth. It is a rebuildable function of the timeline;
if it diverges from `public.logline_acts`, this document is wrong. **No admission is claimed.**
Nothing outside this branch was changed by the session that produced it.

Produced under playbook `!lab_morning_brief` with skills `lab-read-first` and `lab-critic`, both
**invoked** through the skill tool (the eight lab skills under `CORPUS/.agents/skills/` become
available only after the DOCS clone settles). Card 2 records a causal claim this brief made and then
**refuted with its own measurement**.

## Playbook step 2 could not be executed — ledger unreachable (verified first-hand this cycle)

The single ledger is `public.logline_acts` in Supabase project `ipfbjwhnhgbxoynqmfxz`. Re-checked
here rather than carried:

- `getent hosts ipfbjwhnhgbxoynqmfxz.supabase.co` → no result (exit 2).
- `curl https://ipfbjwhnhgbxoynqmfxz.supabase.co/rest/v1/logline_acts?select=id` → HTTP `000`.
- No ledger MCP server, no `lab` binary, no ledger credential in this session's environment.

Everything below therefore derives from **git, the GitHub API and the Devin automation/playbook API**
— material, not ledger. In-window **Act** movement is **unknown, not zero**; in-window *candidate*
movement is measured.

## Verified state (this session, first-hand)

| Item | Result |
|---|---|
| In-window commits (all branches, 4 repos) | **2**, both in DOCS |
| In-window PRs opened | **2** (#64, #65) |
| In-window run folders | **1** (`runs/2026-08-23/doc-audit/DOC-AUDIT-2026-08-23/`, 34 files) |
| In-window candidate Acts | **14** (12 from the audit run, 2 from the 08-23 brief) |
| Candidate Acts passing the pinned verifier | **2 of 14** (both from the brief; **12/12 audit candidates fail**) |
| DOCS PRs all-time | **65 open / 0 merged / 0 closed**; `gh api pulls/N/reviews` for `N` in 1..65 → **0** |
| `main` HEAD | `958b9ec`, unchanged since 2026-06-21 (**64 days**), still one commit; **66** remote branches |
| PROJECTIONS / AUTOMATION / ATLAS | `e12f6cb` / `9b16775` / `d3e1e57` — untouched since June |
| CI | `check-runs` on `main`, `a2d61f6`, `62fa059` → **0 each**; no `.github/workflows`; **0 tags** |
| Morning Brief automation | `auto-0ab89ae8`, last invocation **2026-08-24T13:00:58Z succeeded** (this session) |
| Weekly audit automation | `auto-ea47f2ec`, rrule `FREQ=WEEKLY;BYDAY=MO;BYHOUR=17`, last invocation **2026-08-17T17:00:22Z** |
| Ledger | unreachable (above) |

The two in-window commits:

| Commit | UTC | PR | Content |
|---|---|---|---|
| `a2d61f6` | 2026-08-23T13:08:44Z | #64 | the 08-23 morning brief + 2 candidate Acts |
| `62fa059` | 2026-08-23T23:16:06Z | #65 | `DOC-AUDIT-2026-08-23` run folder: 9 `memory-register` + 1 `evidence-closure` candidate, 9 findings |

---

## Card 1 — Movement: the window is not empty, and the thing that filled it was not dispatched by any automation this session can read

The doc-audit run in `62fa059` is the most complete run folder the org has produced: it is the first
to use the **full three-level shape the written Run Folder Standard names** —
`runs/YYYY-MM-DD/<program>/<task-id>/` — with `trace/trace.logline.jsonl`, `output/{critic,score,
invariant_report,final_state,replay_hash}`, `admission/{admitted,pending,rejected}_refs.json`,
`input/`, `logs/evidence/` and `candidate_acts/`. Its `output/invariant_report.json` reports 13
invariants: **9 hold, 3 violated, 1 not_met**, each with a cited artifact. Its `output/critic.json`
critiques **the run itself**, not only its subject, and records 4 Ghosts rather than coercing them.

**But nothing in the readable control plane dispatched it.** `auto-ea47f2ec` (the weekly doc audit)
fires `FREQ=WEEKLY;BYDAY=MO;BYHOUR=17` and its last invocation is **2026-08-17T17:00:22Z**; this run
landed **Sunday 2026-08-23 at 23:16Z**. It is the **fourth** artifact in a ~23:0x-Sunday lineage that
no readable automation accounts for:

| Producer lineage | Instances | Time | Dispatcher |
|---|---|---|---|
| Monday audit | 07-20, 07-27, 08-03, 08-10, 08-17 | 17:0x–17:09Z | `auto-ea47f2ec`, invocation timestamps match |
| **Sunday audit** | 07-19, 07-26, 08-16, **08-23** | 23:06–23:16Z | **unaccounted for** |

The 08-23 brief listed `cdf5f38` (08-16T23:09Z) and `28febee` (08-17T09:06Z) as isolated
"unattributed producers". They are not isolated: **half of the org's nine doc-audit runs come from
the unattributed Sunday lineage**, weekly, for five weeks. Whether it is a legacy schedule, a second
automation outside this org, or a human-started session **cannot be discriminated from inside a
loop**: `org.sessions.view` → **403** and `org.schedules.manage` → **403** here. Recorded as a Ghost
in Card 3, not resolved.

## Card 2 — Blocker: 12 of 14 in-window candidate Acts fail the pinned reference verifier — and the causal story this brief first wrote for it is false

Run against the vendored pinned verifier
(`external/LogLine-Foundation/conformance/tools/verify-receipt.mjs`, zero-dep, JCS + SHA-256):

| Producer | Candidates | Pass | Failure modes |
|---|---|---|---|
| 08-23 brief (`a2d61f6`) | 2 | **2** | — |
| `DOC-AUDIT-2026-08-23` (`62fa059`) | 12 | **0** | `json_canonicalization` undefined; slot `when` is an **object**; no `hashes`; no `id` |

The `when` failure is a direct **canon-boundary** breach: the canon has exactly nine **flat string**
slots, and these candidates carry `"when": {"registered_at": "..."}`. Their hashes exist only in a
sidecar `candidate_acts/hashes.json`, so `id == content_hash` does not hold on the record itself.

This is **not fake green**: `hashes.json` and `output/critic.json` both state plainly that the hashes
were computed locally, are not ledger-authoritative, and will be recomputed by the lab CLI at
registration. The run does not claim what it did not do.

**The refuted claim.** This brief's first draft asserted that the failure is explained by the
dispatch defect in Card 1 — that the properly-dispatched lineage is conformant and the unattributed
one is not, because it runs without its playbook. Two measurements kill it:

1. **The verifier history is time-split, not lineage-split.** Every audit run before 08-10 fails
   regardless of lineage (07-19 Sun 0/9, 07-20 Mon 0/11, 07-26 Sun 0/10, 07-27 Mon 0/15, 08-03 Mon
   0/19); from 08-10 the **Monday** lineage passes (08-10 **29/29**, 08-17 **41/41**) while the
   **Sunday** lineage still fails (08-16 0/10, 08-23 0/12). So a shape fix landed in one producer
   around 08-10 and **never propagated to the other**. The 08-18 brief's "the shape blocker
   self-corrected" was true only of the lineage it measured.
2. **The macro evidence points the opposite way.** The live org exposes 16 playbooks, all
   underscore-formed; the doc-audit macro is **`!lab_doc_drift_audit`**. `auto-ea47f2ec`'s prompt
   calls **`!lab_doc_audit`**, which **does not exist**. The unattributed Sunday run's own commit
   message cites the *correct* macro. So the **conformant** lineage is the one invoking a macro that
   cannot resolve, and the **non-conformant** lineage is the one naming it correctly. Any causal
   story from playbook binding to Act shape is therefore unsupported, in both directions.

What is left is the measurement without the story: **two live producers emit two incompatible
candidate shapes, and only one passes the reference verifier that is already vendored in this repo.**

Nothing can catch it. Re-measured from scratch this cycle: **0** reviews across **65 of 65** PRs
(`gh api pulls/N/reviews`, summed — the only comment on #64 and #65 is the PR-open bot boilerplate),
**0** merges, **0** closures, **0** check-runs on `main`/`a2d61f6`/`62fa059`, **0** workflow
directories and **0** tags in all four repos, `main` **64 days** old at one commit behind **66**
unmerged branches. The verifier that would have failed these 12 records is 1 file already in-tree.

Unchanged control-plane state, re-verified: `auto-c702967b` (PR Opened → Verification),
`auto-81f4d931` (CI Failure) and `auto-cb850409` (Release Tag) still filter
`repository.full_name == Santo-Andre-Laboratory/CORPUS`; `gh api repos/…/CORPUS` → **404** (the
corpus is the `CORPUS/` **directory inside DOCS**). `auto-c702967b`'s last invocation is still
**2026-06-16T04:10:08Z** — **69 days**, now **65 PRs**, zero verification fires. **13** files still
carry **33** hyphenated `!lab-…` references, including the two schedule JSONs under
`CORPUS/devin/schedules/`.

*No automation, trigger, permission, schedule, playbook or MCP configuration was changed by this
session.*

## Card 3 — Ghost: the org cannot attribute its own producers, and that is now the blocking uncertainty for two open questions

Two questions this cycle would otherwise have closed both reduce to the same missing evidence:

| Question | Would be settled by | Status here |
|---|---|---|
| What fires the Sunday ~23:0x audit lineage (Card 1) | schedule list, session origin | `org.schedules.manage` **403**, `org.sessions.view` **403** |
| Whether the 08-20/21/22 daily brief slots did not fire or fired empty | per-slot invocation history | API exposes only the **last** invocation |

Preserved as a Ghost, not coerced: the Sunday producer is **regular, weekly and productive**, so
"unattributed" here means *unattributable from inside*, not *unauthorised*. No claim is made either
way.

Two carried Ghosts did move this cycle, in opposite directions:

- **Run-folder convention fork — narrowed.** The 08-23 run is the first to use the full standard
  shape including the `<task-id>` level, and it came from the Sunday lineage; the Monday lineage
  remains on `CORPUS/audit/runs/<date>_doc_drift_audit/`. The fork now tracks **producer**, not
  authorship confusion within one producer. Standing count: Monday shape 6 instances (incl. 07-19),
  standard shape 6 (06-22, 06-23, 06-24, 07-26, 08-16, 08-23).
- **Two memory surfaces — partially self-corrected.** git now holds **31** brief artifacts and the
  shared scratchpad **27**; 08-23 landed on both. The symmetric difference is unchanged at **8 of 33**
  dates: git-only 06-22, 06-23, 07-05, 07-06, 07-07, **08-19**; scratchpad-only 07-12, 07-15. Which
  surface is *intended* as the series' continuity record is still unwritten, so a cycle that trusts
  the scratchpad alone would still silently skip 08-19.

---

## Carried state (verified where possible)

- **Credential on public `main`, 64 days.** `.devin/config.local.json` still tracked on `main`, blob
  `fafe705`, byte-identical for a **fourteenth** consecutive brief; `.gitignore` on `main` still
  contains only the two `.DS_Store` entries. *No value was printed, copied, rotated or deleted by
  this session.*
- **Lab Pulse still invisible.** `auto-8b82c1aa` reports `succeeded` at **2026-08-24T12:00:10Z**
  (every 6h, so ~4 fires inside this window); its prompt clones `lab-bootstrap`, which returns
  **404** in this org, and calls `!war_room` (live macro: `!lab_war_room`). No observable artifact in
  any repo, ever.
- **Ledger cold ~28 cycles.** Unreachable again today. The in-window audit independently reports the
  project as INACTIVE and files a finding (**D-02**) that active docs name a *different* single
  ledger (`lab_log`) alongside `logline_acts` — a documented hidden-source-of-truth risk, now
  registered as a candidate rather than fixed.

## Decisions for Dan (≤3, routed — none executed here)

1. **Make one thing able to fail, and make it the shape check.** Install the already-vendored
   `verify-receipt.mjs` over `**/*.act.json` as the org's first CI check. This cycle produced the
   concrete case for it: **12 candidate Acts that breach the nine-flat-string-slot canon shipped into
   a PR that no reviewer, check or gate looked at**, in an org where a passing shape has existed since
   08-10. Cost: one workflow file.
2. **Repair the control plane's addressing, one string at a time.** Point `auto-ea47f2ec` at
   `!lab_doc_drift_audit` (it currently calls `!lab_doc_audit`, which no playbook defines); rebind
   `auto-c702967b` / `auto-81f4d931` / `auto-cb850409` from `Santo-Andre-Laboratory/CORPUS` (404) to
   `DOCS`, or create the CORPUS repo they were written for; and correct the 33 hyphenated `!lab-…`
   references, starting with `CORPUS/devin/schedules/`. Current price: 69 days and 65 unverified PRs.
3. **Grant the loops enough read access to attribute their own producers — or accept that they
   cannot.** `org.sessions.view` and `org.schedules.manage` are both 403, which is why a weekly,
   five-week-old, artifact-producing Sunday audit lineage is a Ghost instead of a fact (Card 1), and
   why "did the 08-20/21/22 slots fire" is unanswerable (Card 3). Either grant read scope, or write
   down that producer attribution is out of scope for these loops so no future brief spends a card on
   it. Still open from prior cycles and unaddressed here: rotate the `mcp.devin.ai` bearer token and
   untrack `.devin/config.local.json` (14th cycle, public repo); name **one** continuity surface for
   the brief series; drain the 65-PR backlog; and either restore `ipfbjwhnhgbxoynqmfxz` with
   read-scoped access or record that the ledger is **intentionally** cold.

*No CI added, no branch merged, no PR closed, no automation, schedule or playbook changed, no
Supabase project restored, no doc on `main` modified, no candidate admitted, no rotation or deletion
performed by this session.*

## Candidate records for this brief

Emitted in canon shape (`logline.receipt.v0`, nine flat string slots + AUX, `hashes` + `id`), filled
and checked with the pinned reference verifier. These are **candidate hashes, not admitted ledger
IDs**.

| Record | file |
|---|---|
| memory-register | `CORPUS/projections/candidate_acts/morning-brief-2026-08-24.memory-register.act.json` |
| evidence-closure | `CORPUS/projections/candidate_acts/morning-brief-2026-08-24.evidence-closure.act.json` |

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all
four repos; (3) PR review + CI state for DOCS #1–#65; (4) the **dispatch record for
2026-08-23T23:16Z** — the schedule, automation or session that produced `DOC-AUDIT-2026-08-23`, and
the same for 07-19T23:06Z, 07-26T23:06Z and 08-16T23:09Z, which is the evidence that would close
Card 1; (5) the **full invocation history** of `auto-0ab89ae8` for the 08-20/08-21/08-22 slots;
(6) whatever change landed in the Monday audit lineage between 08-03 and 08-10 that made its
candidates verify, and why it did not reach the Sunday lineage (Card 2); (7) any access log for the
exposed `mcp.devin.ai` credential. No admission is claimed.
