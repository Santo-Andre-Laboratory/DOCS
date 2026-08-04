# Lab Morning Brief — 2026-08-04 13:00 UTC

> **Projection candidate, not truth.** Not an admitted Act, not evidence closure.
> No merge, publication, notification, admission or other external consequence was created by
> this session. `public.logline_acts` was **not** queried from this session.

Window: `2026-08-03T13:00:00Z` → `2026-08-04T13:00:00Z`.
Produced under playbook `lab-morning-brief` with skill `lab-read-first`. Rebuildable.

## What changed vs the prior cycle

- **The window is not empty, and — for the first time in a while — every in-window commit has a
  matching automation fire.** Two DOCS commits, two PRs (**#45, #46**), backlog **44 → 46 open,
  0 merged, 0 closed, all-time**. Both land on unmerged branches; `main` is still `958b9ec`
  (06-21) — **~44 days, 0 admissions**.
- **The prior cycle's "unattributed loop trigger" Ghost narrows.** Last cycle flagged real artifacts
  with no automation fire to account for them. This cycle both in-window commits are attributed:
  the 08-03 morning brief (`97fe17e`, 13:06Z, PR #45) matches the **Morning Brief** automation
  (`FREQ=DAILY;BYHOUR=13`), and the 08-03 weekly doc drift audit (`b1b5aab`, 17:04Z, PR #46) matches
  the **Weekly Doc Drift Audit** automation, whose **last invocation is now `2026-08-03T17:00:42Z`
  (succeeded)** on its `FREQ=WEEKLY;BYDAY=MO;BYHOUR=17` schedule — 08-03 was a Monday. The synthesis
  half of the old Ghost (08-03 09:06Z, no synthesis automation among the 6) is **pre-window** and
  stays open; nothing unattributed happened *in this window*.
- **The bearer token is still on `main` of a public repo — now ~44 days, unchanged.**
  `DOCS/.devin/config.local.json` is still **tracked**, still carries an
  `Authorization: Bearer cog_2…` header for `https://mcp.devin.ai/mcp`, still introduced in the
  **initial commit `958b9ec` (2026-06-21)**, and `Santo-Andre-Laboratory/DOCS` is still
  `visibility: public`. Independently re-verified here by `git ls-files` + a redacted key-path dump
  + `gh` visibility check. The value was **not** printed, copied or rotated by this session. This is
  the same finding the prior brief routed to Dan as decision 1; **no remediation is evidenced**.
- **The audit that ran in-window produced a full run folder — and it is still only on a PR branch.**
  PR #46 adds `CORPUS/audit/runs/2026-08-03_doc_drift_audit/` (README, `gen_records.py`,
  `manifest.json`, command log, **10 `memory-register` + 9 `evidence-closure` `act.json` records**,
  1907 insertions) reporting **10 findings** (F1–F8 carried, **F5 Ghost**, **F9/F10 new**). None of
  this is on `main`; hashes were **not** recomputed by this session and **no admission** occurred.
- **The verification fleet is still aimed at a repo that does not exist.** `CORPUS — PR Opened →
  Verification` still filters `repository.full_name == "Santo-Andre-Laboratory/CORPUS"` and still
  shows last invocation **2026-06-16T04:10:08Z**; the CI-Failure and Release-Tag automations carry
  the same filter. So the two in-window PRs got **0 automated verification and 0 human reviews**.
- **Cadence not repaired:** the brief series in `~/scratchpad/lab_morning_briefs/` runs through
  08-03 and continues today; **07-31 / 08-01 remain missing** and their fire status is still
  unreadable (schedule layer 403).
- **Everything else re-verified unchanged:** standalone `CORPUS` still absent (org = ATLAS,
  AUTOMATION, DOCS, PROJECTIONS); all 6 automations `danvoulez`, **none with MCP servers**; no
  `.github/workflows` anywhere; `00_STRUCTURE.md` still "309 arquivos úteis";
  `13_DEVIN_WEB_LAB_INTEGRATION.md` still calls `lab_log` the single ledger (10/16/21/62) and
  deprecates it (66).

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `00_STRUCTURE.md` + `11_VISION.md` on `main`. Canon separations intact. | `00_STRUCTURE.md` is itself a standing drift finding (audit F8/DA-005). |
| `lab-read-first` | Read from `CORPUS/.agents/skills/lab-read-first/SKILL.md`; procedure followed. | — |
| `public.logline_acts` | **Not queried by this session**: `which lab supabase psql` → empty, no ledger credentials in env, and automation-triggered sessions get **no MCP servers**. | In-window Act movement is **unknown**, not zero. Ledger project status not re-verified this cycle. |
| Git | Fresh clones of DOCS / PROJECTIONS / AUTOMATION / ATLAS (standalone `CORPUS` clone fails again). In-window: **2 commits**, both DOCS, both on new branches: `b1b5aab` (08-03T17:04Z audit), `97fe17e` (08-03T13:06Z brief). Tips: DOCS `958b9ec`, PROJECTIONS `e12f6cb`, AUTOMATION `9b16775`, ATLAS `d3e1e57`. | Authoritative for git; silent about the ledger. |
| Pull requests | DOCS **46 open / 0 merged / 0 closed**; in-window **#45, #46**. `pulls/N/reviews` for 45/46 → **0 each**. PROJECTIONS 0, ATLAS 0, AUTOMATION 0 open / 1 merged (06-21). | Non-merge = deferral **or** stuck activation boundary; git cannot distinguish. |
| CI | **No `.github/workflows` in any repo.** | Absent, not green. |
| Automations | 6 enabled, all `danvoulez`, **none with MCP servers**. Last fires: Morning Brief **08-04T13:00:32Z** (this session), Lab Pulse **08-04T12:00:47Z** (succeeded), Weekly Doc Drift Audit **08-03T17:00:42Z** (succeeded → PR #46), PR-Opened→Verification **06-16T04:10:08Z**. | "succeeded" is a platform outcome (a session ran), not a Lab outcome. Only the last invocation is exposed. |
| Schedules | `devin_schedule_manage list` → **403, missing `org.schedules.manage`**. | Any second trigger surface (e.g. the pre-window synthesis) cannot be identified from this session. |
| Secret on `main` | `git ls-files` → `.devin/config.local.json` tracked; key-path dump (values redacted) shows one `Authorization: Bearer cog_2…` for `mcp.devin.ai`; introduced in `958b9ec`; repo `visibility: public`. | Whether the credential is still valid, and whether it was ever fetched/used by a third party, is **unknown** — no access-log surface. |
| Run folders | One new artifact folder in-window, on PR #46's branch: `CORPUS/audit/runs/2026-08-03_doc_drift_audit/` (23 files). **Still none on `main`.** | Existence verified via `git show`; hashes **not** recomputed here, **no admission** performed. |
| Prior briefs | `~/scratchpad/lab_morning_briefs/`: 08-02 and 08-03 present, **07-31 / 08-01 still absent**. | A missing file evidences a missing artifact, not a missing fire. |

## Cycle cards

### Card 1 — Blocker (carried, high): the `mcp.devin.ai` bearer token is still on `main` of a public repo

`DOCS/.devin/config.local.json` remains **tracked** and has now carried an
`Authorization: Bearer cog_2…` header for **~44 days** since the repository's initial commit, in a
repo GitHub still reports as `public`. This is a direct violation of the Lab's own security rule
("secrets never go into docs, prompts, candidate Acts, run reports, or screenshots") and its blast
radius is **outside** the Lab: the token addresses the Devin platform MCP control plane that runs
these very loops. The prior brief routed rotation + untracking to Dan; a full cycle later the file is
byte-for-byte unchanged, so **no remediation is evidenced**. Remediation is a human decision with two
independent parts — **rotate the credential** (the only step that ends exposure; removal from history
does not) and **untrack the file** (`.gitignore` + `git rm --cached`, history rewrite separate). This
session did not print, copy, rotate or delete anything.

### Card 2 — Decision/Blocker: work lands in DOCS, but every review/verification loop is pointed at a repo that doesn't exist

The two in-window PRs (#45, #46) received **0 human reviews and 0 automated verification**. The reason
is structural, not incidental: `PR Opened → Verification`, `CI Failure Investigation` and
`Release Tag → Evidence Bundle` all filter on `Santo-Andre-Laboratory/CORPUS`, which returns 404 —
the corpus actually lives inside `DOCS/CORPUS/`. `PR Opened → Verification` has therefore not fired
since **2026-06-16**, across all 46 DOCS PRs. The Lab is producing hashed candidate material (PR #46's
19 `act.json` records) into a backlog where **nothing reviews it, nothing gates it, and nothing
merges it** — the activation boundary is effectively closed by misconfiguration, not by decision.

### Card 3 — Ghost (carried): the ledger window is unreadable, so "quiet" cannot be distinguished from "unseen"

`public.logline_acts` was not queried (no CLI, no credentials, no MCP on automation sessions) and the
schedule layer returns 403, so two things stay Ghosts rather than facts: **in-window Act movement**
(unknown, not zero) and any **second trigger surface** behind pre-window artifacts like the 08-03
synthesis. Separately, `Lab Pulse` fired again in-window (**08-04T12:00:47Z, succeeded**) with **no
observable artifact** — "succeeded" means a session ran, not that the Lab learned anything. The brief
can under-report the Lab's own activity by construction; this is recorded, not resolved.

`if_doubt`: rebuild this projection from `logline_acts`, git history, PR review/CI state, run-folder
hashes, per-invocation automation logs and the schedule inventory once ledger and schedule access exist.

## Movement

- **2 in-window commits**, both in DOCS, both on new branches (0 on `main`): `97fe17e` morning brief
  08-03 (13:06Z, PR #45), `b1b5aab` weekly doc drift audit 08-03 (17:04Z, PR #46).
- **2 in-window PRs opened** (#45, #46); 0 merged, 0 closed. Backlog **44 → 46**.
- **1 new artifact folder**: `CORPUS/audit/runs/2026-08-03_doc_drift_audit/` (23 files: README,
  `gen_records.py`, `manifest.json`, command log, 10 `memory-register` + 9 `evidence-closure`
  `act.json`), reporting 10 findings (F5 Ghost; F9/F10 new). PR branch only; hashes not recomputed here.
- **Automation fires evidenced in-window (all attributed):** Weekly Doc Drift Audit
  **08-03T17:00:42Z** (→ PR #46); Lab Pulse **08-04T12:00:47Z** (succeeded, still no artifact);
  Morning Brief **08-04T13:00:32Z** (this session). The 08-03 brief commit matches the prior day's
  Morning Brief fire.
- **New evidence produced by this session:** re-confirmation that the bearer token on `main` is
  unchanged after a full remediation cycle; attribution of both in-window commits to their
  automations (narrowing the prior unattributed-trigger Ghost); 0 reviews on #45/#46;
  `devin_schedule_manage` still 403; re-verified drift on `main`. No documentation was modified.

## Blockers

1. **Live credential on `main` of a public repo** (Card 1) — ~44 days, unrotated, tracked, unchanged
   across a full remediation cycle.
2. **Every verification/CI/release automation is bound to a non-existent repo** (Card 2): the three
   GitHub-triggered automations filter `Santo-Andre-Laboratory/CORPUS` (404), so no verification,
   CI-investigation or release-evidence loop can fire where work actually lands.
3. **Activation boundary effectively closed:** 46 open PRs, 0 merged/closed/reviewed ever; `main`
   frozen ~44 days; no recorded Gate or backlog policy anywhere in the repos.
4. **Ledger unreachable from this loop:** automation-triggered sessions get **no MCP servers** and no
   `lab`/`supabase`/`psql` binary or credentials exist here, so step 2 of the playbook (query
   `logline_acts`) cannot run. In-window Act movement is unknown, not zero.
5. **No CI in any repo**, so nothing independent gates any of the above.
6. **Schedule layer unreadable:** `devin_schedule_manage` → 403 (`org.schedules.manage` missing);
   per-fire logs and session outputs also unreadable.

## Risks / ghosts

1. **`ghost.token-exposure-window.2026-06-21→08-04`** — carried; ~44 days public, unrotated; whether
   the token was fetched or used is unknown. Absence of a known incident is not evidence of none.
2. **`ghost.ledger-window-unreadable.2026-08-04`** — in-window Act movement unknown, not zero.
3. **`ghost.lab-pulse-invisible-work.2026-06→08`** — fired again in-window, still no artifact.
4. **`ghost.brief-cadence-gap.2026-07-31→08-01`** — carried; fire status still unreadable.
5. **`ghost.synthesis-trigger.2026-08-03`** — the pre-window 08-03 synthesis has no matching
   automation among the 6; the cited `0 9 * * 1` schedule is unreadable (403). Narrowed to pre-window
   only; this window has no unattributed work.
6. **`ghost.da-001-origin.2026-07-26`** — still open; session-level read access unavailable.
7. **Fake green, two ways:** absent CI is not passing CI; "automation succeeded" is not "Lab healthy".
8. **Observation as substitute for consequence**, carried: 46 PRs, overwhelmingly the Lab watching
   itself, unread. This brief adds the next one and names the risk rather than resolving it.
9. **Decision-loop fatigue.** Ledger access, Gate policy, the exposed token and the mis-targeted
   automations have recurred across ~17 briefs with no recorded decision. Any off-ledger decision is
   recorded nowhere observable.
10. **Candidate misuse.** This file must not become a hidden source of truth or be read as admission.

## Decisions for Dan (≤3)

1. **Rotate the `cog_2…` Devin MCP token and untrack `.devin/config.local.json` — today.** Rotation is
   the only step that ends exposure; `.gitignore` + `git rm --cached` stops re-publication; history
   rewrite is optional and separate. ~44 days public on a repo anyone can clone, unchanged since the
   prior brief raised it. *No rotation, deletion or history change was performed by this session.*
2. **Repoint the verification fleet from `CORPUS` to `DOCS` (and open a ledger path).** The three
   GitHub-triggered automations filter a 404 repo, so `PR Opened → Verification` has not fired since
   06-16 and the 46-PR backlog is unreviewed by construction. Changing the filter to
   `Santo-Andre-Laboratory/DOCS` would make verification/CI/release loops fire where work lands.
   Separately, granting `org.schedules.manage` and attaching the Supabase MCP server to the Morning
   Brief automation would let the brief see the schedule layer and run step 2 of its own playbook.
3. **Declare the backlog / Gate policy.** 46 open PRs, 0 admitted, `main` frozen ~44 days, now holding
   PR #46's 19 hashed `act.json` records. Decide: (a) admit/merge the Gate-ready receipts, (b) keep
   loops register-only and stop routing them through PRs, or (c) triage-close under a stated rule.
   Any of the three ends ~44 days of monotonic growth. *No merge, close or admission was performed by
   this session.*

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all
four repos; (3) PR review + CI state for DOCS #1–#46; (4) run-folder artifact existence and hash
recomputation for `CORPUS/audit/runs/2026-08-03_doc_drift_audit/`; (5) the org schedule inventory and
per-invocation automation logs; (6) any access log for the exposed `mcp.devin.ai` credential. No
admission is claimed.
