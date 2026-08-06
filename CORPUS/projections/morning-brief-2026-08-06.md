# Lab Morning Brief — 2026-08-06 13:00 UTC

> **Projection candidate, not truth.** Not an admitted Act, not evidence closure.
> No merge, publication, notification, admission or other external consequence was created by
> this session. `public.logline_acts` was **not** queried from this session.

Window: `2026-08-05T13:00:00Z` → `2026-08-06T13:00:00Z`.
Produced under playbook `lab-morning-brief` with skill `lab-read-first`. Rebuildable.

## What changed vs the prior cycle

- **The window again contains exactly one artifact, and it is this loop looking at itself.**
  One commit (`b412d94`, DOCS, 08-05T13:05:32Z — yesterday's brief) on a new branch, one PR (**#48**).
  Backlog **47 → 48 open, 0 merged, 0 closed, all-time**. `main` is still `958b9ec` (06-21):
  **~46 days, 0 admissions**, now **50 remote branches**. PROJECTIONS / AUTOMATION / ATLAS: no commits.
- **New evidence — the ledger is not unreachable, it is unattached.** The org **already has the
  Supabase MCP server installed and enabled at org scope** (`list_integrations` → `supabase`:
  `is_installed: true`, `is_enabled: true`, `installation_scope: org`). Every one of the **6
  automations** reports `MCP servers: (none — triggered sessions get NO MCP tools)`. So step 2 of the
  Morning Brief playbook ("Query `logline_acts`") fails for a **configuration** reason, not a missing
  capability: the credentialed door exists and is simply not wired to the loops that need it. This
  reframes ~19 briefs' worth of "ledger unreachable" from a capability gap into a one-field change.
- **New evidence — `Lab Pulse` has a *second* dead reference, in the same prompt.** Its prompt says
  *"Run the Santo André Morning War Room playbook (**!war_room**)"*, but the playbook's actual macro is
  **`!lab_war_room`** (`playbook-85e2d29730c04187b4a329b3ce9755f1`, "Lab Morning War Room"); no
  playbook exposes `!war_room`. Combined with the 404 clone target (**`lab-bootstrap`** — re-verified
  404 in the org and absent from GitHub search), Pulse's instruction has **both** a non-existent repo
  and a non-matching macro. The War Room playbook it means to invoke then requires `lab ping` /
  `lab tail` — and no `lab` binary exists on these sessions. Pulse still reported **"succeeded"**
  (last **08-06T12:01:20Z**).
- **Per-fire verification is now positively established as closed, not merely absent.** This session
  attempted `devin_session_search` for the window: **403, missing `org.sessions.view`**; the schedule
  layer is still **403, missing `org.schedules.manage`**. Two of the three read surfaces a brief would
  need to audit its own fleet are permission-denied.
- **The bearer token is still on `main` of a public repo — now ~46 days, byte-identical.**
  `DOCS/.devin/config.local.json` remains **tracked** (blob `fafe705`, unchanged), still carries an
  `Authorization` header for `https://mcp.devin.ai/mcp` under `mcpServers/devin-platform`, still
  introduced in the initial commit `958b9ec` (2026-06-21); `Santo-Andre-Laboratory/DOCS` is still the
  org's **only PUBLIC** repo. Routed to Dan as decision 1 for **four consecutive briefs**; **no
  remediation is evidenced**. The value was **not** printed, copied or rotated by this session.
- **PR #48 got 0 reviews and 0 checks**, like every PR before it. `pulls/48/reviews` → `[]`;
  `commits/main/check-runs` → `total_count: 0`; still **no `.github/workflows` in any repo**.
  `PR Opened → Verification` still filters `repository.full_name == "Santo-Andre-Laboratory/CORPUS"`
  (404) and still shows last invocation **2026-06-16T04:10:08Z** — 51 days, now across 48 unreviewed PRs.
- **Everything else re-verified unchanged:** `main` has **no `CORPUS/audit/runs/` directory at all**
  (the audit run folders exist only on their audit branches — latest `b1b5aab`, PR #46's 08-03 run);
  standalone `CORPUS` repo still 404 (corpus lives in `DOCS/CORPUS/`); all 6 automations enabled,
  owner `danvoulez`; `00_STRUCTURE.md` still "309 arquivos úteis"; brief series continues,
  **07-31 / 08-01 still absent**.

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `00_STRUCTURE.md` + `11_VISION.md` on `main`. Canon separations intact (registration permissive, activation contractual; projection ≠ authority; 1–3 cards per cycle). | `00_STRUCTURE.md` is itself a standing drift finding (audit F8/DA-005). |
| `lab-read-first` | Read from `DOCS/CORPUS/.agents/skills/lab-read-first/SKILL.md`; procedure followed (inspect state → identify evidence → smallest useful work → result with unknowns → candidate, no admission). | — |
| `public.logline_acts` | **Not queried by this session**: `which lab supabase psql` → empty, no ledger credentials in env, and the Morning Brief automation attaches **no MCP servers**. The org-level **Supabase MCP server is installed and enabled** but not attached to any automation. | In-window Act movement is **unknown, not zero**. |
| Git | Fresh clones of DOCS / PROJECTIONS / AUTOMATION / ATLAS (standalone `CORPUS` clone fails: not found). In-window: **1 commit**, `b412d94` (DOCS, 08-05T13:05:32Z, brief 08-05) on branch `devin/1785935044-lab-morning-brief-2026-08-05`. Tips: DOCS `958b9ec`, PROJECTIONS `e12f6cb`, AUTOMATION `9b16775`, ATLAS `d3e1e57` — all unchanged. DOCS remote branches **50**. | Authoritative for git; silent about the ledger. |
| Pull requests | DOCS **48 open / 0 merged / 0 closed**; in-window **#48** only (08-05T13:05:57Z). `pulls/48/reviews` → `[]`. PROJECTIONS 0, ATLAS 0, AUTOMATION 1 (merged 06-21). | Non-merge = deferral **or** stuck activation boundary; git cannot distinguish. |
| CI | **No `.github/workflows` in any repo**; `commits/main/check-runs` → `total_count: 0`. | Absent, not green. |
| Automations | 6 enabled, all `danvoulez`, **all with `MCP servers: (none)`**. Last fires: Morning Brief **08-06T13:00:34Z** (this session), Lab Pulse **08-06T12:01:20Z** (succeeded), Weekly Doc Drift Audit **08-03T17:00:42Z**, PR-Opened→Verification **06-16T04:10:08Z**; CI-Failure and Release-Tag show no invocation. Pulse prompt targets **`lab-bootstrap` (404)** and macro **`!war_room` (no such macro; actual `!lab_war_room`)**; the three GitHub-triggered ones filter **`Santo-Andre-Laboratory/CORPUS` (404)**. | "succeeded" is a platform outcome (a session ran), not a Lab outcome. Only the last invocation is exposed. |
| Sessions | `devin_session_search` for the window → **403, missing `org.sessions.view`**. | Whether each Pulse fire errored, improvised or produced nothing is **unreadable**. |
| Schedules | `devin_schedule_manage list` → **403, missing `org.schedules.manage`**. | Any second trigger surface cannot be identified from this session. |
| Secret on `main` | `git ls-files -s .devin/config.local.json` → tracked, blob `fafe705…` (unchanged); redacted key-path dump shows `/mcpServers/devin-platform/headers/Authorization`; `git log -1 --` → `958b9ec`; `gh repo list` → DOCS **PUBLIC** (others private). | Whether the credential is still valid, and whether it was ever fetched by a third party, is **unknown** — no access-log surface. |
| Run folders | **None on `main`** (`CORPUS/audit/runs/` does not exist there). Audit run folders live only on audit branches (`b1b5aab` = 08-03 run, PR #46). No new run folder in-window. | Existence checked via worktree + branch refs; hashes **not** recomputed, **no admission** performed. |
| Prior briefs | `~/scratchpad/lab_morning_briefs/`: 08-02 → 08-05 present; **07-31 / 08-01 still absent**. | A missing file evidences a missing artifact, not a missing fire. |

## Cycle cards

### Card 1 — Decision (new evidence, highest leverage this cycle): the ledger door is already installed; it is just not attached to the loops

For ~19 cycles this brief has recorded "ledger unreachable" as an access gap. That framing is now
narrower and cheaper: the org has the **Supabase MCP server installed and enabled at org scope**,
while **all six automations** report `MCP servers: (none)`. Automation-triggered sessions therefore
get no ledger tool, so **step 2 of the Morning Brief playbook cannot run by configuration**, and the
brief has been reduced to a git-only projection every day since. This is a single field on the
automation (`tools.mcp_servers`) — plus, for auditability of its own fleet, the two org permissions
this session was denied (`org.sessions.view`, `org.schedules.manage`). Attaching a *privileged write*
tool to an unattended loop is exactly what the Lab's own security policy says must be a deliberate,
reviewed decision ("privileged write tools must be off by default"), so this session did **not**
change any automation — it is routed, not done.

### Card 2 — Blocker (carried, high, fourth consecutive cycle): the `mcp.devin.ai` bearer token is still on `main` of the org's only public repo

`DOCS/.devin/config.local.json` remains **tracked** and byte-identical (blob `fafe705`), carrying an
`Authorization` header for the Devin MCP control plane for **~46 days**, since the repository's
initial commit, in the **only repo the org reports as PUBLIC**. This violates the Lab's own rule
("secrets never go into docs, prompts, candidate Acts, run reports, or screenshots") and its blast
radius is **outside** the Lab: the token addresses the control plane that runs these loops, and the
Lab's boundary rule says "no agent may expand its own permissions" — an exposed platform token is
exactly that risk in someone else's hands. Note the interaction with Card 1: the remedy for Card 1 is
to attach *more* privileged tooling to unattended loops, which is only safe once credential hygiene is
fixed. Remediation has two independent parts: **rotate the credential** (the only step that ends
exposure) and **untrack the file** (`.gitignore` + `git rm --cached`; history rewrite separate). This
session did not print, copy, rotate or delete anything.

### Card 3 — Ghost (carried, narrowed again): `Lab Pulse` reports success through two dead references, and its per-fire truth is permission-denied

Pulse's prompt contains **two** references that resolve to nothing: the clone target
**`lab-bootstrap`** (404 in the org, absent from GitHub search) and the macro **`!war_room`** (no
playbook exposes it; the real one is `!lab_war_room`). Even if both resolved, the War Room playbook's
first operational step needs `lab ping` / `lab tail`, and no `lab` binary exists on these sessions.
Pulse nonetheless reported **"succeeded"** at 08-06T12:01:20Z, as it has every 6h for weeks. What each
fire actually did remains **unreadable**: `devin_session_search` → 403 (`org.sessions.view`). So the
Ghost narrows from "invisible work" to "work whose instructions cannot resolve, and whose outcome the
Lab is not permitted to inspect". Recorded, not resolved.

`if_doubt`: rebuild this projection from `logline_acts`, git history, PR review/CI state, run-folder
hashes, per-invocation session transcripts and the schedule inventory once ledger, session and
schedule access exist.

## Movement

- **1 in-window commit**, DOCS, on a new branch, 0 on `main`: `b412d94` (08-05T13:05:32Z) — the
  2026-08-05 morning brief. PROJECTIONS / AUTOMATION / ATLAS: no commits.
- **1 in-window PR opened** (**#48**, 08-05T13:05:57Z); 0 merged, 0 closed. Backlog **47 → 48**;
  DOCS remote branches **49 → 50**.
- **0 new run folders**; `main` still has no `CORPUS/audit/runs/` at all.
- **Automation fires evidenced in-window:** Lab Pulse **08-06T12:01:20Z** (succeeded, no artifact,
  target repo 404 and macro unmatched); Morning Brief **08-06T13:00:34Z** (this session). The 08-05
  brief commit is attributed to the prior day's Morning Brief fire. Nothing unattributed happened in
  this window's git surface.
- **New evidence produced by this session:** the org's Supabase MCP server is installed and enabled
  but attached to **none** of the 6 automations (ledger gap is configuration, not capability);
  Pulse's `!war_room` macro does not exist (actual: `!lab_war_room`); `org.sessions.view` is **403**,
  closing per-fire verification; token blob on public `main` unchanged after a fourth cycle; `main`
  carries **zero check-runs**; PR #48 has **0 reviews**. No documentation was modified.

## Blockers

1. **Ledger unwired, not unreachable** (Card 1): Supabase MCP installed + enabled org-wide, attached
   to 0 of 6 automations, so playbook step 2 cannot run.
2. **Live credential on `main` of the org's only public repo** (Card 2) — ~46 days, unrotated,
   tracked, byte-identical across four remediation cycles.
3. **4 of 6 automations target non-existent references:** Pulse → `lab-bootstrap` (404) + `!war_room`
   (no such macro); Verification / CI-Failure / Release-Tag → `Santo-Andre-Laboratory/CORPUS` (404).
4. **Activation boundary effectively closed:** 48 open PRs, 0 merged/closed/reviewed ever; `main`
   frozen ~46 days; 50 remote branches; no recorded Gate or backlog policy anywhere in the repos.
5. **No CI in any repo** (0 check-runs on `main`), so nothing independent gates any of the above.
6. **Self-audit surfaces permission-denied:** `org.sessions.view` **403** (new this cycle),
   `org.schedules.manage` **403** (carried).

## Risks / ghosts

1. **`ghost.token-exposure-window.2026-06-21→08-06`** — carried; ~46 days public, unrotated; whether
   the token was fetched or used is unknown. Absence of a known incident is not evidence of none.
2. **`ghost.ledger-window-unreadable.2026-08-06`** — in-window Act movement unknown, not zero; cause
   now identified as unattached tooling rather than missing capability.
3. **`ghost.lab-pulse-invisible-work.2026-06→08`** — **narrowed again**: two dead references in one
   prompt; per-fire outcome permission-denied.
4. **`ghost.brief-cadence-gap.2026-07-31→08-01`** — carried; fire status still unreadable (403 ×2).
5. **`ghost.synthesis-trigger.2026-08-03`** — pre-window; no matching automation among the 6.
6. **`ghost.da-001-origin.2026-07-26`** — still open; session-level read access **now explicitly 403**.
7. **Fake green, demonstrated three ways:** absent CI is not passing CI; "automation succeeded" is
   compatible with a 404 clone target; and it is also compatible with a macro that does not exist.
8. **Privilege-escalation risk in the fix itself:** the natural remedy for Card 1 attaches a
   privileged write tool (SQL execute, migrations) to unattended loops. Sequencing matters — hygiene
   (Card 2) before wiring (Card 1), and read-scoped access if available.
9. **Observation as substitute for consequence**, carried: 48 PRs, overwhelmingly the Lab watching
   itself, unread. This brief adds the next one and names the risk rather than resolving it.
10. **Decision-loop fatigue.** Ledger access, Gate policy, the exposed token and mis-targeted
    automations have recurred across ~19 briefs with no recorded decision. Any off-ledger decision is
    recorded nowhere observable.
11. **Candidate misuse.** This file must not become a hidden source of truth or be read as admission.

## Decisions for Dan (≤3)

1. **Rotate the Devin MCP token and untrack `.devin/config.local.json` — today.** Rotation is the only
   step that ends exposure; `.gitignore` + `git rm --cached` stops re-publication; history rewrite is
   optional and separate. ~46 days on the org's only public repo, byte-identical across four briefs.
   *No rotation, deletion or history change was performed by this session.*
2. **Attach the already-installed Supabase MCP server to the Morning Brief (and Drift Audit)
   automation, read-scoped if possible — or state that the brief is intentionally git-only.** The door
   is installed and enabled org-wide and wired to nothing; this is one field (`tools.mcp_servers`).
   Do it *after* decision 1, since it hands privileged data tooling to unattended loops. Related
   access asks: grant `org.sessions.view` and `org.schedules.manage` so the brief can audit its own
   fleet. *This session did not modify any automation.*
3. **Fix or disable the four mis-pointed automations, and declare the backlog / Gate policy.**
   Repoint Verification / CI-Failure / Release-Tag from `Santo-Andre-Laboratory/CORPUS` to `DOCS`, and
   give Lab Pulse a target that exists plus the correct macro `!lab_war_room` (or disable it). Then
   decide the backlog: 48 open PRs, 0 admitted, `main` frozen ~46 days, holding PR #46's 19 hashed
   `act.json` records off-`main` — (a) admit/merge the Gate-ready receipts, (b) keep loops
   register-only and stop routing them through PRs, or (c) triage-close under a stated rule.
   *No merge, close, admission or automation change was performed by this session.*

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all
four repos; (3) PR review + CI state for DOCS #1–#48; (4) run-folder artifact existence and hash
recomputation; (5) the org schedule inventory and per-invocation session transcripts (especially Lab
Pulse fires against the missing `lab-bootstrap` and the unmatched `!war_room` macro); (6) any access
log for the exposed `mcp.devin.ai` credential. No admission is claimed.
