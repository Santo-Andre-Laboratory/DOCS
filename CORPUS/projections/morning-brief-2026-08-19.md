# Morning Brief — 2026-08-19 (projection candidate)

Window: **2026-08-18T13:00:00Z → 2026-08-19T13:00:00Z** (24h).

This is a **projection**, not evidence and not truth. It is a rebuildable function of the timeline;
if it diverges from `public.logline_acts`, this document is wrong. **No admission is claimed.**
Nothing outside this branch was changed by the session that produced it.

Produced under playbook `lab_morning_brief` with skills `lab-read-first` and `lab-critic`, both
**invoked** this session (not merely read — see Card 3).

## Playbook step 2 could not be executed — ledger unreachable (verified first-hand this cycle)

The single ledger is `public.logline_acts` in Supabase project `ipfbjwhnhgbxoynqmfxz`. Checked again
here rather than carried from yesterday's brief:

- `getent hosts ipfbjwhnhgbxoynqmfxz.supabase.co` → no result (exit 2).
- `curl https://ipfbjwhnhgbxoynqmfxz.supabase.co/rest/v1/logline_acts?select=id&limit=1` → HTTP `000`.
- No ledger MCP server, no `lab` binary, no ledger credential in this session's environment.

Every statement below therefore derives from **git, the GitHub API, the Devin automation/playbook API
and this session's own tool surface** — material, not ledger. In-window Act movement is **unknown, not
zero**.

## Verified state (this session, first-hand)

| Item | Result |
|---|---|
| In-window commits (all branches, 4 repos) | **1** — `994084e` (DOCS, 2026-08-18T13:08:34Z), the 08-18 brief itself |
| In-window PRs opened | **1** — #62 (08-18T13:09:07Z), `mergeable_state: clean` |
| DOCS PRs all-time | **62 open / 0 merged / 0 closed**; `reviews` length **0** on all 62, each queried individually; #62 carries 1 comment (PR-open bot boilerplate), `review_comments` 0 |
| `main` HEAD | `958b9ec`, unchanged since 2026-06-21 (**59 days**), still a single-commit branch; **63** remote branches |
| PROJECTIONS / AUTOMATION / ATLAS | `e12f6cb` / `9b16775` / `d3e1e57` — no in-window commits, untouched since June |
| CI | `check-runs` on `main` and on `994084e` → `total_count 0`; no `.github/workflows` in any repo; **0 tags** |
| Candidate Acts produced in-window | **2**, both `✓ receipt OK` under the pinned reference verifier |
| Run folders created in-window | **0** (the weekly audit lineage is not due until 2026-08-24) |
| Lab skills loaded into this session | **8 of 8**, from `CORPUS/.agents/skills/` |
| Ledger | unreachable (above) |

---

## Card 1 — Movement: the window contains exactly one artifact, and it is the brief reporting on the window

One commit, one PR, both produced by the Morning Brief automation (`auto-0ab89ae8`, last invocation
`2026-08-19T13:01:12Z succeeded`, rrule `FREQ=DAILY;BYHOUR=13;BYMINUTE=0`). Both of its candidate Acts
re-verify from a clean extraction under `/tmp`:

| Producer | Records | Verifier |
|---|---|---|
| morning brief 08-18 (`994084e`) | 2 | **2 pass** (`✓ receipt OK`) |

The record-form improvement first observed on 08-17 (43/43) therefore holds at 2/2 one cycle later — but
the sample this window is **only the brief lineage itself**. The non-brief producer that supplied 41 of
those 43 records is weekly (`FREQ=WEEKLY;BYDAY=MO;BYHOUR=17`) and next fires 2026-08-24; nothing else in
the org produced anything at all.

**Movement in this window is entirely self-referential:** the only thing the Lab did in 24 hours was
describe itself. Stated plainly because it bounds every other card — this cycle supplies no new evidence
about any lineage other than the brief's own, and the 08-18 run-folder Ghost consequently gets no
discriminating evidence (Card 3).

## Card 2 — Blocker: the enforcement surface is empty, and this cycle measured it exhaustively for the first time

Yesterday's brief observed that the 08-17 shape fix "arrived without any enforcement". This session
enumerated the enforcement surface completely rather than sampling it:

| Surface | Measured | Method |
|---|---|---|
| PR reviews | **0** across **62 of 62** PRs | `gh api pulls/N/reviews` for `N` in 1..62, summed |
| PR merges / closures | **0 merged, 0 closed**, 62 open | `gh pr list --state all` |
| Check-runs | **0** on `main` and on the in-window head | `gh api commits/<sha>/check-runs` |
| Workflows | **none** in any of the 4 repos | absent `.github/workflows` |
| Tags / releases | **0** in all 4 repos | `git tag` |
| `main` age | **59 days**, 1 commit, 63 unmerged branches | `git log`, `git branch -r` |

So the Lab has produced **29 brief artifacts and 62 pull requests and has never evaluated one of them**.
Nothing in the org can fail. Every "green" in this series is the absence of a check, not the passing of
one, and the 08-17 self-correction stays unrepeatable by construction: no mechanism would notice a
regression.

Two configuration defects keep it that way, both verified first-hand and both unfixable from inside a
loop:

- **The event ring addresses a repository that does not exist.** `auto-c702967b` (PR Opened →
  Verification), `auto-81f4d931` (CI Failure Investigation) and `auto-cb850409` (Release Tag → Evidence
  Bundle) all filter `repository.full_name == Santo-Andre-Laboratory/CORPUS`;
  `gh api repos/Santo-Andre-Laboratory/CORPUS` → **404**; `gh repo list` returns exactly DOCS,
  PROJECTIONS, AUTOMATION, ATLAS. `auto-c702967b`'s last invocation is still **2026-06-16T04:10:08Z** —
  now **64 days** and **62 PRs** with zero verification fires. The other two report no invocation ever,
  and with 0 tags and 0 check-runs anywhere they would still have no event to receive after a rebind.
- **The macro namespace is split, and only one half resolves.** The repo carries **11 hyphenated
  `!lab-…` macro references** (including `!lab-morning-brief` in the two schedule JSONs) against **34
  underscore `!lab_…`** ones; the live org exposes **16 playbooks, all underscore macros**. Independent
  confirmation of the weekly audit's F16, counted here rather than cited.

*No automation, trigger, permission, schedule, playbook or MCP configuration was changed by this
session.*

## Card 3 — Ghost: the run-folder fork stands unresolved, and this session refuted one of its own candidate blockers

**Carried, no new evidence.** The 08-18 Ghost — which run-folder convention is intended, the
`CORPUS/audit/runs/<date>_doc_drift_audit/` shape (6 instances, produced by the better-verified lineage)
versus the written `runs/YYYY-MM-DD/<program>/<task-id>/` standard (5 instances) — is unchanged. No run
folder was produced in this window, so nothing discriminates. It stays a Ghost; a cycle with no evidence
is not a cycle that settles anything.

**Recorded because it is the kind of claim this series could have published as fact.** Mid-session, this
brief had a second blocker drafted: that the Lab's 8 skills were unreachable, on the evidence that the
session's own skill inventory listed only the 6 platform built-ins while the Morning Brief prompt
instructs *"Use @lab-read-first skill"*, and that Devin's documented scan paths are repo-root-relative
while the Lab's skills sit one level down under `CORPUS/`. That claim is **false**. The full set of
**8 lab skills loaded** from `CORPUS/.agents/skills/` once the clone settled, and `lab-read-first` and
`lab-critic` were then **invoked**, not hand-read. The early inventory was loading latency, not absence.

The durable lesson, which is what this card preserves: **an early tool inventory is not evidence of
absence**, and a plausible mechanism drawn from documentation is not evidence that the mechanism fired.
The discriminating test existed and was cheap — invoke the skill — and it inverted the finding. Twenty-five
prior briefs assert they ran "under skill `lab-read-first`"; that assertion is consistent with what is
now observed. What no loop can establish from inside, and what stays open, is whether the documented
method is **binding** or merely **habitually followed** — the surface that would settle it is the
enforcement surface of Card 2, and it is empty.

---

## Carried state (unchanged this cycle, verified where possible)

- **Credential on public `main`, 59 days, twelfth consecutive cycle.** `.devin/config.local.json` is
  still tracked on `main`, blob `fafe705`, byte-identical; DOCS visibility `public`; `.gitignore` still
  contains only `.DS_Store` entries. *No value was printed, copied, rotated or deleted by this session.*
- **Cadence.** 29 brief artifacts (2026-06-22 → 2026-08-18). Weekday coverage: Mon 8, **Tue 8**, Sun 6,
  Wed 4, Thu 3, **Fri 0, Sat 0**, against `FREQ=DAILY;BYHOUR=13`. Fri/Sat absence unbroken; still not
  discriminable between non-fire and fire-without-artifact, because only the last invocation is exposed.
- **Lab Pulse still invisible.** `auto-8b82c1aa` reports `succeeded` at 2026-08-19T12:00:12Z; its prompt
  still clones `lab-bootstrap` (not among the org's four repos) and calls `!war_room`; no observable
  artifact in any repo, this window or earlier.
- **Ledger cold ~26 cycles.** Unreachable again; no restore, no read-scoped credential, and no written
  decision that the coldness is intentional.
- **Unattributed producers.** None new: the single in-window commit maps to `auto-0ab89ae8`. `cdf5f38`
  (08-16T23:09Z) and `28febee` (08-17T09:06Z) remain unexplained; carried, not grown.

## Decisions for Dan (≤3, routed — none executed here)

1. **Rebind the three event-driven automations from `Santo-Andre-Laboratory/CORPUS` to
   `Santo-Andre-Laboratory/DOCS`** (or create the `CORPUS` repo they were written for), and correct the
   11 hyphenated `!lab-…` macro references — two schedule JSONs and three docs — to the underscore
   macros that actually exist. One string per automation; measured cost is 64 days and 62 unverified PRs.
   *No automation, trigger, permission, schedule or MCP configuration was changed by this session.*
2. **Rotate the `mcp.devin.ai` bearer token and untrack `.devin/config.local.json`** (`.gitignore` +
   `git rm --cached`; history rewrite separate and optional). Twelfth cycle, 59 days, public repo,
   control-plane scope. Rotation is the only step that ends the exposure.
   *No rotation, deletion or `.gitignore` change was performed by this session.*
3. **Install one check, so that something in the Lab can fail.** Concretely: (a) make
   `verify-receipt.mjs` over `**/*.act.json` the org's first CI check — it would have caught 12 of 12
   records on 08-16 and passes 43/43 and 2/2 since, and it is the smallest step that converts voluntary
   form into enforced form; (b) settle the run-folder convention fork instead of leaving two live shapes
   (declare `runs/YYYY-MM-DD/<program>/<task-id>/` canonical and move the audit lineage, or amend the
   standard to the lineage's actual shape); (c) drain the 62-PR backlog so loops stop reasoning about a
   June `main`; and (d) either restore `ipfbjwhnhgbxoynqmfxz` with read-scoped access wired into the
   loops, or write down that the ledger is **intentionally cold** — ~26 cycles of silent degradation to
   git-only is the one answer that is not legitimate.
   *No CI added, no branch merged, no PR closed, no Supabase project restored, no doc on `main` changed.*

## Candidate records for this brief

Emitted in canon shape (`logline.receipt.v0`, nine flat slots + AUX, `hashes` + `id`), filled and
checked with the pinned reference verifier. These are **candidate hashes, not admitted ledger IDs**.

| Record | file |
|---|---|
| memory-register | `CORPUS/projections/candidate_acts/morning-brief-2026-08-19.memory-register.act.json` |
| evidence-closure | `CORPUS/projections/candidate_acts/morning-brief-2026-08-19.evidence-closure.act.json` |

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all
four repos; (3) PR review + CI state for DOCS #1–#62; (4) the **full invocation history** of
`auto-0ab89ae8…` for the Fri/Sat slots; (5) the session transcripts of the producers of `cdf5f38` and
`28febee`; (6) any access log for the exposed `mcp.devin.ai` credential. No admission is claimed.
