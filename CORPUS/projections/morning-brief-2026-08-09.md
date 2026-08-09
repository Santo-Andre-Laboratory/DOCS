# Lab Morning Brief — 2026-08-09 13:00 UTC

> **Projection candidate, not truth.** Not an admitted Act, not evidence closure.
> No merge, publication, notification, admission or other external consequence was created by
> this session. `public.logline_acts` was **not** queried from this session.

Window: `2026-08-08T13:00:00Z` → `2026-08-09T13:00:00Z`.
Produced under playbook `lab-morning-brief` with skill `lab-read-first`. Rebuildable.

## What changed vs the prior cycle

- **The window is empty — first fully empty window in this series.** Zero commits in any of the four
  repos, zero PRs opened, zero branches, zero run folders. `DOCS` `pushedAt` is still
  **2026-08-06T13:06:38Z**; the newest ref in the org is `08a8984` (08-06T13:06:36Z, the 08-06 brief).
  Every previous brief had at least one in-window artifact (usually itself). **This is the first cycle
  where the Lab's git surface recorded nothing at all.**
- **New evidence — the cadence gap is systematic and weekend-shaped, not sporadic.** Counting the
  brief series by weekday: **19 artifacts for 21 Sun–Thu days, and 0 for 4 Fridays and 0 for 4
  Saturdays** (missing: 07-16 Thu, 07-17 Fri, 07-18 Sat, 07-24 Fri, 07-25 Sat, 07-31 Fri, 08-01 Sat,
  08-07 Fri, 08-08 Sat). Eight of the nine gaps are Fri/Sat, and **every Friday and Saturday in the
  series is missing**. Meanwhile the automation's trigger is `FREQ=DAILY;BYHOUR=13;BYMINUTE=0` with
  `max_per_window: 1 / 86400s`, and it reports **`Last invocation: 2026-08-09T13:01:12Z (succeeded)`**.
  So ~**31%** of the daily fires produced **no artifact while the platform recorded success** — the
  previously-noted "07-31 / 08-01 gap" is not an anomaly but the fourth instance of a weekly pattern.
  Cause is **unreadable** from here: `devin_session_search` is still **403 (`org.sessions.view`)** and
  only the *last* invocation is exposed, so per-fire outcomes for 08-07 and 08-08 cannot be inspected.
- **Ledger door: re-verified installed, still attached to nothing.** `list_integrations` again reports
  `supabase`: `is_installed: true`, `is_enabled: true`, `installation_scope: org`. Both schedule-driven
  automations checked directly (Morning Brief `auto-0ab89ae8…`, Lab Pulse `auto-8b82c1aa…`) report
  `MCP servers: (none — triggered sessions get NO MCP tools)`. Playbook step 2 therefore could not run
  for the **twentieth-odd** consecutive cycle, for a configuration reason.
- **Lab Pulse: both dead references re-verified, and it "succeeded" again 1h before this brief.**
  Prompt (read verbatim from the automation) still says *"Run the Santo André Morning War Room playbook
  (**!war_room**)… Clone **lab-bootstrap**"* — the macro does not exist (`!lab_war_room` does) and the
  repo 404s (`gh repo list` shows only DOCS/PROJECTIONS/AUTOMATION/ATLAS). Last invocation
  **08-09T12:01:11Z, succeeded**, budget `4/86400s`, `max_acu_limit: 5`.
- **The bearer token is still on `main` of the org's only public repo — now ~49 days, byte-identical.**
  `DOCS/.devin/config.local.json` remains **tracked**, blob **`fafe705`** (unchanged for a fifth
  consecutive brief); redacted key-path dump still shows
  `/mcpServers/devin-platform/headers/Authorization`; last touched by the initial commit `958b9ec`
  (2026-06-21); `gh repo view` confirms DOCS `visibility: PUBLIC`. **No remediation evidenced.**
  The value was not printed, copied or rotated by this session.
- **Everything else re-verified unchanged:** DOCS **49 open PRs / 0 merged / 0 closed** all-time; PR #49
  has **0 reviews**; `commits/main/check-runs` → **0**; **no `.github/workflows` in any repo**; `main`
  still `958b9ec` (**~49 days frozen**); **51 remote branches**; standalone `CORPUS` repo still **404**
  (corpus lives at `DOCS/CORPUS/`); no `CORPUS/audit/runs/` on `main`; `00_STRUCTURE.md` still claims
  "309 arquivos úteis"; all 6 automations enabled, owner `danvoulez`.

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `00_STRUCTURE.md` + `11_VISION.md` on `main`. Canon separations intact (registration permissive / activation contractual; projection ≠ authority; unknown ≠ false; 1–3 cards per cycle). | `00_STRUCTURE.md` is itself a standing drift finding (audit F8/DA-005). |
| `lab-read-first` | Read from `DOCS/CORPUS/.agents/skills/lab-read-first/SKILL.md`; procedure followed (inspect state → identify evidence → smallest useful work → result with unknowns → candidate, no admission). | — |
| `public.logline_acts` | **Not queried by this session**: `which lab supabase psql` → empty; no ledger credentials in env; the Morning Brief automation attaches **no MCP servers**. Org Supabase MCP is installed + enabled but wired to no automation. | In-window Act movement is **unknown, not zero**. |
| Git | Fresh clones of DOCS / PROJECTIONS / AUTOMATION / ATLAS (standalone `CORPUS` clone → not found). `git log --all --since=2026-08-08T13:00Z` → **0 commits in all four repos**. Tips unchanged: DOCS `958b9ec` (main) / newest ref `08a8984`, PROJECTIONS `e12f6cb`, AUTOMATION `9b16775`, ATLAS `d3e1e57`. DOCS remote branches **51**. | Authoritative for git; silent about the ledger. |
| Pull requests | DOCS **49 open / 0 merged / 0 closed**; **0 opened in-window** (newest is #49, 08-06T13:07:06Z). `pulls/49/reviews` → `0`. PROJECTIONS 0, ATLAS 0, AUTOMATION 1 (merged 06-21). | Non-merge = deferral **or** stuck activation boundary; git cannot distinguish. |
| CI | **No `.github/workflows` in any repo**; `commits/main/check-runs` → `total_count: 0`. | Absent, not green. |
| Automations | 6 enabled, all `danvoulez`, **all `MCP servers: (none)`**. Morning Brief: `FREQ=DAILY;BYHOUR=13`, budget 1/day, ACU 10, last **08-09T13:01:12Z succeeded**. Lab Pulse: every 6h, last **08-09T12:01:11Z succeeded**, prompt targets **`lab-bootstrap` (404)** + macro **`!war_room` (nonexistent)**. Verification / CI-Failure / Release-Tag filter **`Santo-Andre-Laboratory/CORPUS` (404)**. | "succeeded" is a platform outcome (a session ran), not a Lab outcome — and this cycle it is demonstrably compatible with **zero artifacts**. Only the last invocation is exposed. |
| Sessions | `devin_session_search(created_after=1786021200)` → **403, missing `org.sessions.view`**. | Whether the 08-07 / 08-08 fires errored, improvised or produced nothing is **unreadable**. |
| Schedules | `devin_schedule_manage` remains **403, missing `org.schedules.manage`** (carried). | Any second trigger surface cannot be identified from this session. |
| Secret on `main` | `git ls-files -s .devin/config.local.json` → tracked, blob `fafe705…` (unchanged); redacted key-path dump shows `/mcpServers/devin-platform/headers/Authorization`; `git log -1 --` → `958b9ec` (06-21); `gh repo view` → **PUBLIC**. | Whether the credential is still valid, and whether it was ever fetched by a third party, is **unknown** — no access-log surface. |
| Run folders | **None on `main`** (`CORPUS/audit/runs/` does not exist there); audit run folders exist only on audit branches (latest `b1b5aab`, PR #46's 08-03 run). **No new run folder in-window.** | Existence checked via worktree + refs; hashes **not** recomputed; **no admission** performed. |
| Prior briefs | `~/scratchpad/lab_morning_briefs/`: 19 files, 07-12 → 08-06. Missing **07-16, 07-17, 07-18, 07-24, 07-25, 07-31, 08-01, 08-07, 08-08**. Weekday tally: Sun–Thu **19/21**, Fri **0/4**, Sat **0/4**. | A missing file evidences a missing artifact, not a missing fire. |

## Cycle cards

### Card 1 — Blocker (new evidence, this cycle's highest-signal finding): the loop reports success on days it produces nothing, on a weekly Fri/Sat rhythm

The brief series has **19 artifacts across 21 Sun–Thu days and none across 4 Fridays and 4 Saturdays**.
The trigger is plainly daily (`FREQ=DAILY;BYHOUR=13`), the budget permits one fire per day, and the
automation reports `succeeded`. So roughly **a third of the fires yield no artifact while the platform
records success** — the exact "fake green" shape the Lab's own rules forbid, now measured on the Lab's
own observation loop rather than on its code. Two readings remain open and this session cannot separate
them: (a) the fires run and fail/produce nothing (silent error, ACU limit, environment), or (b) the
fires do not happen and only the last invocation's success is visible. Separating them needs
`org.sessions.view` (**403**) or `org.schedules.manage` (**403**). Until then the Lab cannot tell
whether its daily brief is a daily instrument or a 5-day-a-week one — which also means **every
"unchanged since yesterday" statement in this series has an unmeasured 2-day blind spot each week**.

### Card 2 — Blocker (carried, high, fifth consecutive cycle): the `mcp.devin.ai` bearer token is still on `main` of the org's only public repo

`DOCS/.devin/config.local.json` remains **tracked** and byte-identical (blob `fafe705`), carrying an
`Authorization` header for the Devin MCP control plane for **~49 days**, since the repository's initial
commit, in the **only repo the org reports as PUBLIC**. It violates the Lab's own rule ("secrets never
go into docs, prompts, candidate Acts, run reports, or screenshots") and its blast radius is **outside**
the Lab: the token addresses the control plane that runs these loops, while the boundary rule says "no
agent may expand its own permissions" — an exposed platform token is exactly that risk in other hands.
Note the interaction with Card 3: the remedy there attaches *more* privileged tooling to unattended
loops, which is only prudent after hygiene. Remediation has two independent parts: **rotate the
credential** (the only step that ends exposure) and **untrack the file** (`.gitignore` +
`git rm --cached`; history rewrite separate). This session did not print, copy, rotate or delete
anything. Routed to Dan for the **fifth** consecutive brief with no evidenced change.

### Card 3 — Ghost (carried, narrowed): a fully empty window over an unreadable ledger, with the installed ledger door still attached to nothing

This is the first cycle whose git surface is **completely empty** — and that is precisely the case where
git-only projection is weakest: an empty git window is compatible with "nothing happened" **and** with
"registration happened in `logline_acts` and never reached a repo", which is the Lab's *intended*
behaviour (registration is permissive; it does not activate infrastructure). The org Supabase MCP is
**installed and enabled at org scope** and attached to **0 of 6 automations**, so this brief again
cannot look. The doubt is therefore preserved, not resolved: **in-window Act movement is unknown, not
zero.** Attaching a privileged SQL tool to an unattended loop is itself a reviewed decision under the
Lab's security policy, so this session changed **no** automation — routed, not done.

`if_doubt`: rebuild this projection from `logline_acts`, git history, PR review/CI state, run-folder
hashes, per-invocation session transcripts (especially the **08-07 and 08-08** Morning Brief fires) and
the schedule inventory, once ledger, session and schedule access exist.

## Movement

- **0 in-window commits** across DOCS / PROJECTIONS / AUTOMATION / ATLAS; `main` unchanged (`958b9ec`).
- **0 in-window PRs** opened, merged or closed. Backlog flat at **49 open / 0 merged / 0 closed**;
  remote branches flat at **51**.
- **0 new run folders**; `main` still has no `CORPUS/audit/runs/` at all.
- **Automation fires evidenced in-window:** Lab Pulse **08-09T12:01:11Z** (succeeded; target repo 404,
  macro nonexistent, no artifact) and Morning Brief **08-09T13:01:12Z** (this session). The 08-07 and
  08-08 fires are **not observable** (only last invocation exposed; sessions 403) yet left **no artifact**.
- **New evidence produced by this session:** the first fully empty window in the series; the weekday
  tally showing **0/4 Fridays and 0/4 Saturdays** against 19/21 Sun–Thu; Morning Brief trigger, budget
  and last-invocation values read directly; Lab Pulse's two dead references re-read verbatim from the
  live automation; Supabase MCP re-verified installed+enabled and attached to neither schedule
  automation; token blob unchanged after a fifth cycle; PR #49 with 0 reviews; `main` with 0 check-runs.
  **No documentation was modified.**

## Blockers

1. **The observation loop is silently intermittent** (Card 1): ~1/3 of daily fires produce no artifact
   while reporting success; every Friday and Saturday in the series is missing.
2. **Live credential on `main` of the org's only public repo** (Card 2) — ~49 days, unrotated, tracked,
   byte-identical across five remediation cycles.
3. **Ledger unwired, not unreachable:** Supabase MCP installed + enabled org-wide, attached to 0 of 6
   automations, so playbook step 2 cannot run.
4. **4 of 6 automations target non-existent references:** Pulse → `lab-bootstrap` (404) + `!war_room`
   (no such macro); Verification / CI-Failure / Release-Tag → `Santo-Andre-Laboratory/CORPUS` (404).
5. **Activation boundary effectively closed:** 49 open PRs, 0 ever merged/closed/reviewed; `main` frozen
   ~49 days; 51 remote branches; no recorded Gate or backlog policy anywhere in the repos.
6. **No CI in any repo** (0 check-runs on `main`), so nothing independent gates any of the above.
7. **Self-audit surfaces permission-denied:** `org.sessions.view` **403**, `org.schedules.manage` **403**
   — the two reads that would settle Card 1.

## Risks / ghosts

1. **`ghost.brief-cadence-gap.2026-07-16→08-08`** — **upgraded from anomaly to pattern**: 9 missing
   artifacts, 8 of them Fri/Sat, cause unreadable (403 ×2). Every "unchanged" claim in this series
   carries a weekly 2-day blind spot.
2. **`ghost.empty-window.2026-08-09`** — new: first fully empty git window; compatible with genuine
   quiet **and** with ledger-only registration that this brief cannot see.
3. **`ghost.token-exposure-window.2026-06-21→08-09`** — carried; ~49 days public, unrotated; whether the
   token was fetched or used is unknown. Absence of a known incident is not evidence of none.
4. **`ghost.ledger-window-unreadable.2026-08-09`** — carried; in-window Act movement unknown, not zero.
5. **`ghost.lab-pulse-invisible-work.2026-06→08`** — carried; two dead references in one prompt, ~4
   fires/day, per-fire outcome permission-denied.
6. **`ghost.synthesis-trigger.2026-08-03`** — pre-window; no matching automation among the 6.
7. **`ghost.da-001-origin.2026-07-26`** — still open; session-level read access still 403.
8. **Fake green, now demonstrated on the Lab's own loop:** absent CI is not passing CI; "succeeded" is
   compatible with a 404 clone target, with a nonexistent macro, **and now with zero artifacts**.
9. **Privilege-escalation risk in the fix itself:** the remedy for the ledger gap attaches a privileged
   write tool (SQL execute, migrations) to unattended loops. Sequence hygiene (Card 2) before wiring,
   and prefer read-scoped access.
10. **Observation as substitute for consequence**, carried: 49 PRs, overwhelmingly the Lab watching
    itself, unread. This brief adds the next one and names the risk rather than resolving it.
11. **Decision-loop fatigue.** Ledger access, Gate policy, the exposed token and mis-targeted automations
    have recurred across ~20 briefs with no recorded decision. Any off-ledger decision is recorded
    nowhere observable.
12. **Candidate misuse.** This file must not become a hidden source of truth or be read as admission.

## Decisions for Dan (≤3)

1. **Rotate the Devin MCP token and untrack `.devin/config.local.json` — today.** Rotation is the only
   step that ends exposure; `.gitignore` + `git rm --cached` stops re-publication; history rewrite is
   optional and separate. ~49 days on the org's only public repo, byte-identical across five briefs.
   *No rotation, deletion or history change was performed by this session.*
2. **Grant `org.sessions.view` (and `org.schedules.manage`), or accept that the brief is a 5-day
   instrument and say so.** Card 1 is unresolvable from inside: with session read access, the 08-07 /
   08-08 fires can be read directly and the Fri/Sat pattern either fixed or documented. Without it, the
   Lab's daily instrument silently skips ~2 days a week while reporting success — which is the failure
   mode the Lab's own rules single out. *This session changed no permissions and no schedule.*
3. **Attach the already-installed Supabase MCP (read-scoped if possible) to the brief, fix or disable
   the four mis-pointed automations, and declare the backlog / Gate policy.** One field
   (`tools.mcp_servers`) unblocks playbook step 2; repoint Verification / CI-Failure / Release-Tag from
   `Santo-Andre-Laboratory/CORPUS` (404) to `DOCS`, and give Lab Pulse a real target plus the correct
   macro `!lab_war_room` (or disable it). Then decide the backlog: 49 open PRs, 0 admitted, `main` frozen
   ~49 days, holding PR #46's hashed `act.json` records off-`main` — (a) admit/merge the Gate-ready
   receipts, (b) keep loops register-only and stop routing them through PRs, or (c) triage-close under a
   stated rule. Do this **after** decision 1. *No merge, close, admission or automation change was
   performed by this session.*

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all
four repos; (3) PR review + CI state for DOCS #1–#49; (4) run-folder artifact existence and hash
recomputation; (5) the org schedule inventory and per-invocation session transcripts — specifically the
**2026-08-07** and **2026-08-08** Morning Brief fires and the ~4/day Lab Pulse fires against the missing
`lab-bootstrap` and the unmatched `!war_room` macro; (6) any access log for the exposed `mcp.devin.ai`
credential. No admission is claimed.
