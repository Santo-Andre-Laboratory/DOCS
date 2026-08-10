# Lab Morning Brief — 2026-08-10 13:00 UTC

> **Projection candidate, not truth.** Not an admitted Act, not evidence closure.
> No merge, publication, notification, admission or other external consequence was created by
> this session. `public.logline_acts` was **not** queried from this session.

Window: `2026-08-09T13:00:00Z` → `2026-08-10T13:00:00Z`.
Produced under playbook `lab-morning-brief` with skill `lab-read-first`. Rebuildable.

## What changed vs the prior cycle

- **The window is not empty — three in-window commits and three PRs, after yesterday's first
  fully empty window.** `adf702d` (08-09T13:06:21Z, the 08-09 brief → PR #50), `c18b4af`
  (08-09T23:09:53Z, a doc drift audit → PR #51) and `fd64749` (08-10T09:06:25Z, a weekly research
  synthesis → PR #52). DOCS `pushedAt` moved from **2026-08-06T13:06:38Z** to
  **2026-08-10T09:06:26Z**; remote branches **51 → 54**; backlog **49 → 52 open, still 0 merged,
  0 closed**. `main` is still `958b9ec` (**~50 days frozen**) — all three landed on branches.
- **New evidence, this cycle's highest-signal finding: two of the three in-window artifacts have
  no matching automation fire, and both report reaching a ledger tool this brief does not have.**
  The doc drift audit committed **Sunday 08-09T23:09Z**, but the only doc-audit automation
  (`auto-ea47f2ec…`, `FREQ=WEEKLY;BYDAY=MO;BYHOUR=17`) reports **last invocation 2026-08-03T17:00:42Z**
  — it did not fire in this window. The weekly synthesis (08-10T09:06Z) matches **no automation
  among the six** at all. Both artifacts additionally state that they *attempted Supabase MCP calls*
  (`execute_sql`, `list_tables` against project `ipfbjwhnhgbxoynqmfxz`) — while all six automations
  report `MCP servers: (none)` and this session's `mcp_tool list_servers` returns **"No MCP servers
  found."** So the Lab has **a second, unidentified session-producing surface** with **strictly more
  tooling than its scheduled loops**. The previously isolated `ghost.synthesis-trigger` is now a
  **repeating** pattern, not a one-off.
- **New (reported, not verified here): the ledger is not merely unwired — the database is reportedly
  paused.** PR #52 and the audit's GHOST-001 both state Supabase project `ipfbjwhnhgbxoynqmfxz`
  ("santoandre.database") reports `status: INACTIVE`, with every query terminating on
  `Connection terminated due to connection timeout`. **This session could not confirm that** (no MCP
  servers here), so it is recorded as a **second-hand claim from sibling artifacts**, not as verified
  state. If true, it changes the shape of the standing blocker: attaching the Supabase MCP to the
  brief would **not** be sufficient, because the project behind it is reportedly off. Both siblings
  correctly declined to restore it — restoring a paused production project is an external effect.
- **Cadence pattern held exactly where predicted.** 08-07 (Fri) and 08-08 (Sat) remain missing;
  the series now has **20 artifacts, Sun–Thu 20/22, Fri 0/4, Sat 0/4**. Yesterday's brief predicted a
  weekend-shaped gap; this cycle neither confirms nor refutes the *cause* — `devin_session_search`
  is still **403 (`org.sessions.view`)** and `devin_schedule_manage` still **403
  (`org.schedules.manage`)**, so the 08-07/08-08 fires remain uninspectable.
- **The bearer token is still on `main` of the org's only public repo — now ~50 days, byte-identical
  for a sixth consecutive brief.** `DOCS/.devin/config.local.json` remains **tracked**, blob
  **`fafe705`**; redacted key-path dump still shows `/mcpServers/devin-platform/headers/Authorization`;
  introduced by the initial commit `958b9ec` (2026-06-21); `gh repo view` confirms DOCS
  `visibility: PUBLIC`. **No remediation evidenced.** The value was not printed, copied or rotated
  by this session.
- **Everything else re-verified unchanged:** PRs #50/#51/#52 have **0 reviews each**;
  `commits/main/check-runs` → **0**; **no `.github/workflows` in any repo**; PROJECTIONS `e12f6cb`,
  AUTOMATION `9b16775`, ATLAS `d3e1e57` untouched; standalone `CORPUS` repo still **404** (corpus lives
  at `DOCS/CORPUS/`); no `CORPUS/audit/runs/` on `main`; `00_STRUCTURE.md` still claims
  "309 arquivos úteis"; all 6 automations enabled, owner `danvoulez`, all with `MCP servers: (none)`.

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `00_STRUCTURE.md` + `11_VISION.md` on `main`. Canon separations intact (registration permissive / activation contractual; projection ≠ authority; unknown ≠ false; 1–3 cards per cycle). | `00_STRUCTURE.md` is itself a standing drift finding (now DRIFT-008 of the 08-09 audit). |
| `lab-read-first` | Read from `DOCS/CORPUS/.agents/skills/lab-read-first/SKILL.md`; procedure followed (inspect state → identify evidence → smallest useful work → result with unknowns → candidate, no admission). | — |
| `public.logline_acts` | **Not queried by this session**: `which lab supabase psql` → empty; no ledger credentials in env; `mcp_tool list_servers` → **"No MCP servers found."**; the Morning Brief automation attaches no MCP servers. Org Supabase MCP is installed + enabled at org scope. | In-window Act movement is **unknown, not zero**. |
| Ledger project state | **Second-hand only.** PR #52 and audit GHOST-001 report project `ipfbjwhnhgbxoynqmfxz` `status: INACTIVE` with connection timeouts. | **Not verified here.** A sibling artifact is material, not truth; treat as a reported claim. |
| Git | Fresh clones of DOCS / PROJECTIONS / AUTOMATION / ATLAS (standalone `CORPUS` clone → not found). `git log --all --since=2026-08-09T13:00Z` → **3 commits, all DOCS** (`adf702d`, `c18b4af`, `fd64749`); 0 in the other three. `main` unchanged at `958b9ec`. DOCS remote branches **54** (was 51). | Authoritative for git; silent about the ledger. |
| Pull requests | DOCS **52 open / 0 merged / 0 closed** all-time; **3 opened in-window** (#50 brief, #51 doc drift audit, #52 weekly synthesis). `pulls/{50,51,52}/reviews` → **0** each. PROJECTIONS 0, ATLAS 0, AUTOMATION 1 (merged 06-21). | Non-merge = deferral **or** stuck activation boundary; git cannot distinguish. |
| CI | **No `.github/workflows` in any repo**; `commits/main/check-runs` → `total_count: 0`. | Absent, not green. |
| Automations | 6 enabled, all `danvoulez`, **all `MCP servers: (none)`**. Morning Brief `auto-0ab89ae8…`: `FREQ=DAILY;BYHOUR=13`, 1/86400s, ACU 10, last **08-10T13:01:37Z succeeded** (this session). Lab Pulse `auto-8b82c1aa…`: `FREQ=HOURLY;INTERVAL=6`, last **08-10T12:00:44Z succeeded**, prompt still targets **`lab-bootstrap` (404)** + macro **`!war_room` (nonexistent)**. Weekly Doc Drift `auto-ea47f2ec…`: `FREQ=WEEKLY;BYDAY=MO;BYHOUR=17`, last **08-03T17:00:42Z** — **did not fire in-window**. Verification / CI-Failure / Release-Tag filter **`Santo-Andre-Laboratory/CORPUS` (404)**. | "succeeded" is a platform outcome, not a Lab outcome. Only the last invocation per automation is exposed, so an automation cannot be *excluded* as the source of an artifact merely by its last-invocation timestamp — but here the timestamp **and** the rrule **and** the MCP-tooling difference all point away from these six. |
| Sessions | `devin_session_search(created_after=1786366800)` → **403, missing `org.sessions.view`**. | The producing session for #51/#52 cannot be identified; the 08-07 / 08-08 fires remain unreadable. |
| Schedules | `devin_schedule_manage list` → **403, missing `org.schedules.manage`** (re-attempted this cycle, still denied). | A second trigger surface is now *evidenced by its artifacts* but still **cannot be enumerated**. |
| Secret on `main` | `git ls-files -s .devin/config.local.json` → tracked, blob `fafe705…` (unchanged); redacted key-path dump shows `/mcpServers/devin-platform/headers/Authorization`; `git log -1 --` → `958b9ec` (06-21); `gh repo view` → **PUBLIC**. | Whether the credential is still valid, and whether it was ever fetched by a third party, is **unknown** — no access-log surface. |
| Run folders | **One new run folder in-window**: `CORPUS/audit/2026-08-09_doc_drift_audit/` on branch `devin/1786316993-doc-drift-audit` (14 files: REPORT.md, MANIFEST.json, 9 drift candidates, 1 ghost, 1 evidence-closure, a deterministic generator). **Not on `main`.** | Existence and file list checked via `git show`; **hashes were not recomputed**, the generator was **not** re-run, and **no admission** was performed. |
| Prior briefs | `~/scratchpad/lab_morning_briefs/`: **20 files**, 07-12 → 08-09. Missing **07-16, 07-17, 07-18, 07-24, 07-25, 07-31, 08-01, 08-07, 08-08**. Weekday tally: Sun–Thu **20/22**, Fri **0/4**, Sat **0/4**. | A missing file evidences a missing artifact, not a missing fire. |

## Cycle cards

### Card 1 — Ghost, promoted to structural (new evidence): the Lab has a second session-producing surface, and it is better-equipped than the scheduled one

Two of three in-window artifacts cannot be attributed to any of the six known automations: the doc
drift audit landed **Sunday 23:09Z** while its only candidate automation is **Monday 17:00Z** and
reports a last invocation of **08-03**; the weekly synthesis matches **no automation at all**. Both
artifacts state they *called Supabase MCP tools* — a capability **none** of the six automations has
(`MCP servers: (none)` on all six) and which this session demonstrably lacks
(`list_servers` → none). The inference is narrow but hard to avoid: **something other than these six
automations is starting Lab sessions, and it carries privileged database tooling.** That is a
governance gap in both directions — the Lab's own boundary rule requires every automation to have
"budget, scope, owner, and kill switch", and an unenumerable surface has none of the four
observable from here; meanwhile the *documented* loop is the weaker one. This is **not** an
allegation of misuse: an equally consistent reading is Dan running sessions by hand from a
better-provisioned context. Which it is cannot be read from here — `org.schedules.manage` and
`org.sessions.view` are both **403**. Preserved as doubt, not resolved.

### Card 2 — Blocker (carried, high, sixth consecutive cycle): the `mcp.devin.ai` bearer token is still on `main` of the org's only public repo

`DOCS/.devin/config.local.json` remains **tracked** and byte-identical (blob `fafe705`), carrying an
`Authorization` header for the Devin MCP control plane for **~50 days**, since the repository's initial
commit, in the **only repo the org reports as PUBLIC**. It violates the Lab's own rule ("secrets never
go into docs, prompts, candidate Acts, run reports, or screenshots") and its blast radius is **outside**
the Lab: the token addresses the control plane that runs these loops, while the boundary rule says "no
agent may expand its own permissions". Card 1 sharpens this: if an unenumerated surface is already
starting privileged sessions, an exposed control-plane credential is exactly the wrong thing to leave
public. Remediation has two independent parts: **rotate the credential** (the only step that ends
exposure) and **untrack the file** (`.gitignore` + `git rm --cached`; history rewrite separate). This
session did not print, copy, rotate or delete anything. Routed to Dan for the **sixth** consecutive
brief with no evidenced change.

### Card 3 — Blocker (carried, reshaped): the ledger blocker is now reportedly *upstream* of the missing wiring

For ~20 cycles this brief has recorded "Supabase MCP installed and enabled org-wide, attached to 0 of 6
automations". Two sibling artifacts now add a second layer: the project behind that door,
`ipfbjwhnhgbxoynqmfxz`, **reportedly** returns `status: INACTIVE` and times out on every query. If that
holds, attaching the MCP server to the brief — the remedy this series has proposed for five cycles —
**would not by itself make the ledger readable**. This session cannot verify the claim (no MCP servers
here), so the correct state is: *two independent artifacts report the ledger project paused; this brief
confirms neither*. Either way `public.logline_acts` was not read, so **in-window Act movement remains
unknown, not zero** — which matters precisely because registration is permissive and does not have to
touch a repo.

`if_doubt`: rebuild this projection from `logline_acts`, git history, PR review/CI state, run-folder
hash recomputation, the schedule/automation inventory **including any surface outside the six known
automations**, and per-session transcripts for the 08-09 audit and 08-10 synthesis sessions, once
ledger, session and schedule access exist.

## Movement

- **3 in-window commits**, all in DOCS, all on branches: `adf702d` (08-09 brief), `c18b4af`
  (2026-08-09 doc drift audit, 14 files / +1378 lines), `fd64749` (weekly synthesis, 2 files / +201).
  0 commits in PROJECTIONS / AUTOMATION / ATLAS. `main` unchanged (`958b9ec`, ~50 days).
- **3 in-window PRs opened** (#50, #51, #52); **0 merged, 0 closed, 0 reviewed**. Backlog **49 → 52**;
  remote branches **51 → 54**. Cumulative admissions: still **zero**.
- **1 new run folder** (`CORPUS/audit/2026-08-09_doc_drift_audit/`, on a branch). `main` still has no
  `CORPUS/audit/runs/` at all.
- **Substantive content produced in-window** (material, not truth): 9 confirmed doc drifts (3 high:
  deprecated process advertised as runnable; two ledgers claimed at once; automations wired to
  `Santo-Andre-Laboratory/Meu-Lab` → 404) plus 1 Ghost and 1 evidence-closure candidate; and a weekly
  synthesis reporting **0 of 10 research fronts moved**, 9 fronts still pre-experiment-card, 1 with a
  card but no run, and 6 named Ghosts.
- **Automation fires evidenced in-window:** Lab Pulse **08-10T12:00:44Z** (succeeded; target repo 404,
  macro nonexistent, no artifact) and Morning Brief **08-10T13:01:37Z** (this session). The doc-audit
  automation did **not** fire in-window, yet a doc audit exists.
- **New evidence produced by this session:** the attribution gap for #51/#52 against all six
  automations (rrule + last-invocation + MCP-tooling mismatch); the second-hand `INACTIVE` ledger-project
  claim, recorded as reported not verified; `mcp_tool list_servers` → none, confirming this session's
  own ledger blindness first-hand; the weekday tally updated to 20/22 Sun–Thu with Fri/Sat still 0/4;
  token blob unchanged after a sixth cycle; 0 reviews on all three new PRs; `main` with 0 check-runs;
  `devin_schedule_manage` re-attempted and still 403. **No documentation was modified.**

## Blockers

1. **An unenumerated session-producing surface** (Card 1): 2 of 3 in-window artifacts unattributable to
   the six automations, and better-tooled than any of them; `org.schedules.manage` **403** blocks the
   read that would settle it.
2. **Live credential on `main` of the org's only public repo** (Card 2) — ~50 days, unrotated, tracked,
   byte-identical across six remediation cycles.
3. **Ledger unreadable, and reportedly paused upstream of the wiring** (Card 3): Supabase MCP installed
   + enabled org-wide, attached to 0 of 6 automations, and the project behind it reportedly `INACTIVE`.
   Playbook step 2 has not run in ~20 cycles.
4. **4 of 6 automations target non-existent references:** Pulse → `lab-bootstrap` (404) + `!war_room`
   (no such macro); Verification / CI-Failure / Release-Tag → `Santo-Andre-Laboratory/CORPUS` (404).
   The 08-09 audit independently found the docs wire to `Meu-Lab` (404) as well.
5. **Activation boundary effectively closed:** 52 open PRs, 0 ever merged/closed/reviewed; `main` frozen
   ~50 days; 54 remote branches; no recorded Gate or backlog policy anywhere in the repos. The backlog
   now grows ~3/day on active days while admissions stay at zero.
6. **No CI in any repo** (0 check-runs on `main`), so nothing independent gates any of the above — and
   the 08-09 audit's DRIFT-005 (documented record shape fails the pinned canon) is exactly the class of
   defect CI would catch.
7. **Self-audit surfaces permission-denied:** `org.sessions.view` **403**, `org.schedules.manage` **403**.

## Risks / ghosts

1. **`ghost.unattributed-session-surface.2026-08-03→08-10`** — **upgraded** from
   `ghost.synthesis-trigger`: now ≥2 artifacts (08-09 audit, 08-10 synthesis) with no matching
   automation fire and with MCP tooling the known automations lack. Owner, budget, scope and kill
   switch unobservable.
2. **`ghost.ledger-project-inactive.2026-08-09`** — new, **second-hand**: two artifacts report
   `ipfbjwhnhgbxoynqmfxz` `status: INACTIVE`; this brief verified neither. Unknown ≠ false, and
   reported ≠ verified.
3. **`ghost.token-exposure-window.2026-06-21→08-10`** — carried; ~50 days public, unrotated; whether the
   token was fetched or used is unknown. Absence of a known incident is not evidence of none.
4. **`ghost.ledger-window-unreadable.2026-08-10`** — carried; in-window Act movement unknown, not zero.
5. **`ghost.brief-cadence-gap.2026-07-16→08-08`** — carried as a pattern: 9 missing artifacts, 8 Fri/Sat,
   cause unreadable (403 ×2). Every "unchanged" claim in this series carries a weekly 2-day blind spot.
6. **`ghost.lab-pulse-invisible-work.2026-06→08`** — carried; two dead references in one prompt, ~4
   fires/day, per-fire outcome permission-denied.
7. **`ghost.da-001-origin.2026-07-26`** — still open; session-level read access still 403.
8. **Fake green:** absent CI is not passing CI; "succeeded" is compatible with a 404 clone target, a
   nonexistent macro, and (on 08-07/08-08) zero artifacts.
9. **Privilege-escalation risk in the fix itself:** the remedy for the ledger gap attaches a privileged
   SQL tool to unattended loops — and Card 1 suggests such tooling is *already* in play on an
   unenumerated surface. Sequence hygiene (Card 2) before wiring; prefer read-scoped access.
10. **Observation as substitute for consequence**, carried and now measurable: 52 PRs, overwhelmingly the
    Lab watching itself, unread. Yesterday's audit and synthesis are high-quality material that also
    admitted nothing. This brief adds the next PR and names the risk rather than resolving it.
11. **Decision-loop fatigue.** Ledger access, Gate policy, the exposed token and mis-targeted automations
    have recurred across ~21 briefs with no recorded decision. Any off-ledger decision is recorded
    nowhere observable.
12. **Candidate misuse.** This file must not become a hidden source of truth or be read as admission.

## Decisions for Dan (≤3)

1. **Rotate the Devin MCP token and untrack `.devin/config.local.json` — today.** Rotation is the only
   step that ends exposure; `.gitignore` + `git rm --cached` stops re-publication; history rewrite is
   optional and separate. ~50 days on the org's only public repo, byte-identical across six briefs, and
   Card 1 makes an exposed control-plane credential materially worse.
   *No rotation, deletion or history change was performed by this session.*
2. **Name the second session surface — or grant `org.schedules.manage` / `org.sessions.view` so the brief
   can.** Two in-window artifacts came from somewhere the brief cannot see, with privileged DB tooling
   the six automations lack. If that is you running sessions by hand, one sentence closes the ghost
   permanently and the brief stops re-raising it. If it is not, it is an unowned privileged loop with no
   observable kill switch. *This session changed no permissions, schedules or automations.*
3. **Decide the ledger: restore `ipfbjwhnhgbxoynqmfxz` (with read-scoped access wired to the brief) or
   declare it intentionally cold — and state the backlog/Gate policy.** Attaching the Supabase MCP alone
   no longer looks sufficient if the project is really paused; and "cold ledger" is a legitimate answer,
   but it must be *stated*, because three loops (brief, weekly synthesis, `lab clock`) currently name it
   as their primary input and silently degrade to git-only. Then decide the backlog: **52 open PRs, 0
   admitted**, `main` frozen ~50 days, now holding two hashed candidate sets (PR #46 and PR #51) off-`main`
   — (a) admit/merge the Gate-ready receipts, (b) keep loops register-only and stop routing them through
   PRs, or (c) triage-close under a stated rule. Do this **after** decision 1.
   *No merge, close, admission, restore or automation change was performed by this session.*

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows (after the project's state is
settled); (2) git history across all four repos; (3) PR review + CI state for DOCS #1–#52; (4) run-folder
artifact existence **and hash recomputation** for `CORPUS/audit/2026-08-09_doc_drift_audit/` by re-running
its generator; (5) the full org schedule/automation inventory **plus any trigger surface outside the six
known automations**, and per-session transcripts for the sessions that produced PR #51 and PR #52 and for
the missing **2026-08-07** and **2026-08-08** Morning Brief fires; (6) any access log for the exposed
`mcp.devin.ai` credential. No admission is claimed.
