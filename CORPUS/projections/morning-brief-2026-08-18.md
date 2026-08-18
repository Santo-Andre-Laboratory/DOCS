# Morning Brief — 2026-08-18 (projection candidate)

Window: **2026-08-17T13:00:00Z → 2026-08-18T13:00:00Z** (24h).

This is a **projection**, not evidence and not truth. It is a rebuildable function of the timeline;
if it diverges from `public.logline_acts`, this document is wrong. **No admission is claimed.**
Nothing outside this branch was changed by the session that produced it.

## Playbook step 2 could not be executed — ledger unreachable (verified first-hand this cycle)

The single ledger is `public.logline_acts` in Supabase project `ipfbjwhnhgbxoynqmfxz`. This session
checked it itself rather than carrying the claim:

- `getent hosts ipfbjwhnhgbxoynqmfxz.supabase.co` → no result.
- `curl https://ipfbjwhnhgbxoynqmfxz.supabase.co/rest/v1/logline_acts?select=id` → HTTP `000`.
- No MCP ledger server, no `lab` binary and no ledger credential in this session.

Therefore every statement below is derived from **git, the GitHub API and the Devin automation API
only** — material, not ledger. In-window Act movement is **unknown, not zero**.

## Verified state (this session, first-hand)

| Item | Result |
|---|---|
| In-window commits (all branches, 4 repos) | **2** — both Lab loops, both in DOCS |
| In-window PRs opened | **2** (#60, #61) |
| DOCS PRs all-time | **61 open / 0 merged / 0 closed**; `reviews` empty on all 61 |
| PR comments | 61 of 61 carry exactly **1** comment — the identical Devin PR-monitoring boilerplate; `review_comments` **0** on every PR |
| `main` HEAD | `958b9ec`, unchanged since 2026-06-21 (**58 days**); 63 remote branches |
| PROJECTIONS / AUTOMATION / ATLAS | `e12f6cb` / `9b16775` / `d3e1e57` — untouched since June |
| CI | `check-runs` on `main` and on `4a0ee26` → `total_count 0`; no `.github/workflows`; **0 tags** |
| Ledger | unreachable (above) |
| Candidate Acts produced in-window | **43**, of which **43 pass** the pinned reference verifier |

In-window artifacts:

| When (UTC) | Commit | Artifact |
|---|---|---|
| 08-17 13:08 | `96a9b53` | morning brief projection 2026-08-17 (2 candidate Acts) |
| 08-17 17:09 | `4a0ee26` | weekly doc drift audit 2026-08-17 (22 findings, 41 candidate Acts, run folder) |

---

## Card 1 — Movement, and the first self-correction in this series: the shape blocker reported yesterday is gone one cycle later

Yesterday's brief reported **12 of 12** candidate Acts produced by the non-brief loops failing the
pinned reference verifier for `missing required field "id"` — no content address, therefore
unadmittable regardless of the ledger. This session re-ran
`external/LogLine-Foundation/conformance/tools/verify-receipt.mjs` over **every** `*.act.json`
committed in this window, from copies extracted into `/tmp`:

| Producer | Records | Verifier |
|---|---|---|
| morning brief 08-17 (`96a9b53`) | 2 | **2 pass** |
| weekly doc drift audit 08-17 (`4a0ee26`) | 41 | **41 pass** |

**43 of 43 `✓ receipt OK`.** Three things changed, all inside the audit lineage: it now generates
records through a committed generator (`gen_records.py`), it **runs the pinned verifier itself** and
commits the output (`logs/verify-receipt.out`, 41 × `✓ receipt OK` — independently reproduced here),
and it carries a `manifest.json`. The producer is also **attributable** this window, which yesterday's
was not: `auto-ea47f2ec…` (Weekly Doc Drift Audit, `FREQ=WEEKLY;BYDAY=MO;BYHOUR=17`) fired
`2026-08-17T17:00:22Z` and the commit landed `17:09:24Z`.

Note the mechanism, because it matters for decision 3: **the fix arrived without any enforcement.**
There is still no CI, no gate and no reviewer anywhere in this org. One lineage improved its own
form; nothing prevents the next producer from regressing, and nothing detected the previous failure
except a brief that has no authority. Scope note: only **form** was checked — the substantive
correctness of the audit's 22 findings was not assessed here.

## Card 2 — Blocker, unchanged and now corroborated by a second loop: the event ring is still bound to a repository that does not exist

Three of six automations still filter on `repository.full_name == Santo-Andre-Laboratory/CORPUS`:

- `auto-c702967b` **PR Opened → Verification** — last invocation **2026-06-16T04:10:08Z**
- `auto-81f4d931` **CI Failure Investigation** — no invocation reported
- `auto-cb850409` **Release Tag → Evidence Bundle** — no invocation reported

`gh api repos/Santo-Andre-Laboratory/CORPUS` → **404**; `gh repo list` returns exactly DOCS,
PROJECTIONS, AUTOMATION, ATLAS. The corpus is a *directory* inside DOCS. Measured consequence, one
day worse than yesterday: **63 days** and **61 PRs** with zero verification fires. This session
enumerated the comment surface of all 61 PRs individually — every one holds exactly one comment, the
same "🤖 Devin AI Engineer / I'll be helping with this pull request" boilerplate posted at PR-open
time, and `review_comments` is `0` on all 61. There is no review surface, not a thin one.

New this window: the audit reached the same wall from a different direction. Its **F16** (high, new)
records that the 8 files in `CORPUS/devin/playbooks/`, the two schedule JSONs and three docs all name
hyphenated macros (`!lab-morning-brief`, …) while the live org exposes **16 playbooks, all with
underscore macros** — so the documented macro cannot resolve at all; its **F6** carries the
`CORPUS`-repo status drift. Two independent loops, different evidence, same class of defect:
**the Lab's configuration addresses names that do not exist.** That is now a corroborated finding
rather than one brief's claim — and it remains unfixable from inside a loop: automation triggers are
control-plane state. *No automation, trigger, permission or MCP configuration was changed by this
session.*

## Card 3 — Ghost, narrowed but not closed: the run-folder convention is a fork between lineages, not a one-off slip

Yesterday's Ghost asked whether the 08-16 audit's use of `runs/2026-08-16/doc-drift-audit/…` was a
deliberate correction toward the Run Folder Standard or accidental drift. This window supplies
**discriminating evidence in the opposite direction**: the weekly audit lineage produced
`CORPUS/audit/runs/2026-08-17_doc_drift_audit/` — its **sixth** folder in that shape (07-19, 07-20,
07-27, 08-03, 08-10, 08-17). So the 08-16 daily run did **not** move the lineage; there are two
concurrent conventions, each internally consistent:

| Convention | Instances |
|---|---|
| `CORPUS/audit/runs/<date>_doc_drift_audit/` (F-numbering) | 07-19, 07-20, 07-27, 08-03, 08-10, **08-17** |
| `runs/YYYY-MM-DD/<program>/<task-id>/` | 06-22, 06-23, 06-24, 07-26, 08-16 |

The `Lab Run Folder Standard` names **only the second**. Measured against it, this window's folder is
also further away than the 08-16 one: it contains `README.md`, `gen_records.py`, `manifest.json`,
`logs/` and `records/` — and **`records/` is where the standard says `candidate_acts/`**. Absent:
`experiment_card.act.json`, `agent_assignment.act.json`, `sandbox_provision.act.json`, `input/`,
`output/`, `trace/trace.logline.jsonl`, `artifacts/`, `admission/`.

What remains a **Ghost**, and what this brief must not coerce: which convention is *intended*. The
better-verified lineage (43/43, self-verifying) is the one that departs from the written standard, so
"follow the standard" and "follow the healthiest producer" now point at different directories. Only
Dan can settle that; the evidence that would reveal each producer's intent is its session transcript,
and `org.sessions.view` is **403**.

---

## Carried state (unchanged this cycle, verified where possible)

- **Credential on public `main`, 58 days.** `.devin/config.local.json` is still tracked on `main`,
  blob `fafe705`, byte-identical for an **eleventh** consecutive brief; DOCS visibility is `public`;
  `.gitignore` still has no `.devin` entry. *No value was printed, copied, rotated or deleted by this
  session.*
- **No CI, no releases anywhere.** Zero check-runs, zero workflows, zero tags in all four repos —
  which also means `auto-81f4d931` and `auto-cb850409` have no event to receive even after a rebind.
- **Cadence.** 28 brief artifacts exist (2026-06-22 → 2026-08-17). Weekday coverage: Mon 8, Tue 7,
  Sun 6, Wed 4, Thu 3, **Fri 0, Sat 0**, against `FREQ=DAILY;BYHOUR=13`. Fri/Sat absence unbroken.
  Still not discriminable: non-fire vs. fire-with-no-artifact — only the last invocation is exposed
  and `org.sessions.view` → **403**, `org.schedules.manage` → **403**.
- **Unattributed producers (does not extend into this window).** Both in-window commits are
  attributable to automations. The two 08-16/08-17 commits that matched nothing (`cdf5f38` 23:09Z,
  `28febee` 09:06Z) remain unexplained; the Ghost is carried, not grown.
- **Lab Pulse still invisible.** `auto-8b82c1aa` reports `succeeded` at 2026-08-18T12:00:08Z; its
  prompt still clones `lab-bootstrap` and calls `!war_room`; no observable artifact in any repo.
- **Ledger cold ~25 cycles.** Unreachable again today; no restore, no read-scoped credential, no
  written decision that the coldness is intentional.

## Decisions for Dan (≤3, routed — none executed here)

1. **Rebind the three event-driven automations from `Santo-Andre-Laboratory/CORPUS` to
   `Santo-Andre-Laboratory/DOCS`** (or create the `CORPUS` repo they were written for), and fix the
   macro namespace the audit's F16 found (`!lab-…` → `!lab_…`) in the two schedule JSONs. Still one
   string per automation; now 63 days and 61 unverified PRs, and corroborated by two loops.
   *No automation, trigger, permission, schedule or MCP configuration was changed by this session.*
2. **Rotate the `mcp.devin.ai` bearer token and untrack `.devin/config.local.json`** (`.gitignore` +
   `git rm --cached`; history rewrite separate and optional). Eleventh cycle, 58 days, public repo,
   control-plane scope. Rotation is the only step that ends the exposure.
   *No rotation, deletion or `.gitignore` change was performed by this session.*
3. **Turn this cycle's self-correction into a standard, then a check.** Concretely: (a) decide the
   run-folder question — either declare `runs/YYYY-MM-DD/<program>/<task-id>/` canonical and have the
   audit lineage move, or amend the Run Folder Standard to the lineage's actual shape; leaving both
   live is what produced Card 3; (b) make `verify-receipt.mjs` over `**/*.act.json` the org's first CI
   check, so form is enforced rather than voluntarily rediscovered — it would have caught 12 of 12
   records last window and passes 43 of 43 this one; (c) drain the 61-PR backlog so loops stop
   reasoning about a June `main`; and (d) either restore `ipfbjwhnhgbxoynqmfxz` with read-scoped
   access wired into the loops, or write down that the ledger is **intentionally cold** — ~25 cycles
   of silent degradation to git-only is the one answer that is not legitimate.
   *No CI added, no branch merged, no PR closed, no Supabase project restored, no doc on `main`
   changed.*

## Candidate records for this brief

Emitted in canon shape (`logline.receipt.v0`, nine flat slots + AUX, `hashes` + `id`), filled and
checked with the pinned reference verifier. These are **candidate hashes, not admitted ledger IDs**.

| Record | file |
|---|---|
| memory-register | `CORPUS/projections/candidate_acts/morning-brief-2026-08-18.memory-register.act.json` |
| evidence-closure | `CORPUS/projections/candidate_acts/morning-brief-2026-08-18.evidence-closure.act.json` |

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all
four repos; (3) PR review + CI state for DOCS #1–#61; (4) the **full invocation history** of
`auto-0ab89ae8…` for the Fri/Sat slots and per-session transcripts for the sessions that produced
`96a9b53` and `4a0ee26` — the evidence that would settle the run-folder-convention Ghost; (5) any
access log for the exposed `mcp.devin.ai` credential. No admission is claimed.
