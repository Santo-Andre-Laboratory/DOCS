# Lab Morning Brief — 2026-08-05 13:00 UTC

> **Projection candidate, not truth.** Not an admitted Act, not evidence closure.
> No merge, publication, notification, admission or other external consequence was created by
> this session. `public.logline_acts` was **not** queried from this session.

Window: `2026-08-04T13:00:00Z` → `2026-08-05T13:00:00Z`.
Produced under playbook `lab-morning-brief` with skill `lab-read-first`. Rebuildable.

## What changed vs the prior cycle

- **The window contains exactly one artifact, and it is this loop looking at itself.** One commit
  (`aff446c`, DOCS, 08-04T13:08Z — yesterday's brief) on a new branch, one PR (**#47**). Backlog
  **46 → 47 open, 0 merged, 0 closed, all-time**. `main` is still `958b9ec` (06-21):
  **~45 days, 0 admissions.** Nothing else in DOCS, PROJECTIONS, AUTOMATION or ATLAS moved.
- **New evidence — the `Lab Pulse` invisible-work Ghost has a mechanical explanation.** The Pulse
  automation's prompt instructs each session to *"clone lab-bootstrap, validate all .act.json files
  with loglinecanon, run the test suite"*. **`Santo-Andre-Laboratory/lab-bootstrap` returns 404**,
  the org contains only DOCS / PROJECTIONS / AUTOMATION / ATLAS, and a GitHub-wide search finds no
  matching Lab repo. So Pulse has been reporting **"succeeded"** every 6h (last **08-05T12:01:19Z**)
  while its first instruction cannot execute. This is the **same failure mode** as the verification
  fleet: an automation bound to a repository that does not exist. Ghost 3 narrows from "invisible
  work" to "work that had no target"; whether each session actually failed silently is still
  unreadable (per-fire logs unavailable).
- **The bearer token is still on `main` of a public repo — now ~45 days, unchanged.**
  `DOCS/.devin/config.local.json` is still **tracked**, still carries an `Authorization` header for
  `https://mcp.devin.ai/mcp` under `mcpServers/devin-platform`, still introduced in the initial
  commit `958b9ec` (2026-06-21); `Santo-Andre-Laboratory/DOCS` is still `visibility: PUBLIC` (the
  only public repo in the org). Re-verified via `git ls-files`, a redacted key-path dump and
  `gh repo list`. The value was **not** printed, copied or rotated by this session. Routed to Dan as
  decision 1 for **three consecutive briefs**; **no remediation is evidenced**.
- **PR #47 got 0 reviews and 0 checks**, like every PR before it. `pulls/47/reviews` → `[]`;
  `commits/main/check-runs` → `total_count: 0`; still **no `.github/workflows` in any repo**.
  `PR Opened → Verification` still filters `repository.full_name == "Santo-Andre-Laboratory/CORPUS"`
  and still shows last invocation **2026-06-16T04:10:08Z** — 50 days, now across 47 unreviewed PRs.
- **PR #46's audit run folder is still only on a PR branch.**
  `CORPUS/audit/runs/2026-08-03_doc_drift_audit/` (19 `act.json` records) is absent from `main`;
  `main` has **no `CORPUS/audit/runs/` directory at all**. 49 remote branches, 1 admitted state.
- **Everything else re-verified unchanged:** standalone `CORPUS` repo still absent (corpus lives in
  `DOCS/CORPUS/`); all 6 automations enabled, **none with MCP servers**; schedule layer still 403;
  `00_STRUCTURE.md` still "309 arquivos úteis"; brief series continues, **07-31 / 08-01 still absent**.

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `00_STRUCTURE.md` + `11_VISION.md` on `main`. Canon separations intact (registration permissive, activation contractual; projection ≠ authority; 1–3 cards per cycle). | `00_STRUCTURE.md` is itself a standing drift finding (audit F8/DA-005). |
| `lab-read-first` | Read from `DOCS/CORPUS/.agents/skills/lab-read-first/SKILL.md`; procedure followed (inspect state → identify evidence → smallest useful work → result with unknowns → candidate, no admission). | — |
| `public.logline_acts` | **Not queried by this session**: `which lab supabase psql` → empty, no ledger credentials in env, automation-triggered sessions get **no MCP servers**. | In-window Act movement is **unknown, not zero**. |
| Git | Fresh clones of DOCS / PROJECTIONS / AUTOMATION / ATLAS (standalone `CORPUS` clone fails: not found). In-window: **1 commit**, `aff446c` (DOCS, 08-04T13:08:37Z, brief 08-04) on a new branch. Tips: DOCS `958b9ec`, PROJECTIONS `e12f6cb`, AUTOMATION `9b16775`, ATLAS `d3e1e57` — all unchanged. | Authoritative for git; silent about the ledger. |
| Pull requests | DOCS **47 open / 0 merged / 0 closed**; in-window **#47** only. `pulls/47/reviews` → `[]`. PROJECTIONS 0, ATLAS 0, AUTOMATION 0 open / 1 merged (06-21). | Non-merge = deferral **or** stuck activation boundary; git cannot distinguish. |
| CI | **No `.github/workflows` in any repo**; `commits/main/check-runs` → 0. | Absent, not green. |
| Automations | 6 enabled, all `danvoulez`, **none with MCP servers**. Last fires: Morning Brief **08-05T13:00:56Z** (this session), Lab Pulse **08-05T12:01:19Z** (succeeded), Weekly Doc Drift Audit **08-03T17:00:42Z**, PR-Opened→Verification **06-16T04:10:08Z**; CI-Failure and Release-Tag show no invocation. Pulse prompt targets **`lab-bootstrap` (404)**; the three GitHub-triggered ones filter **`Santo-Andre-Laboratory/CORPUS` (404)**. | "succeeded" is a platform outcome (a session ran), not a Lab outcome. Only the last invocation is exposed. |
| Schedules | `devin_schedule_manage list` → **403, missing `org.schedules.manage`**. | Any second trigger surface cannot be identified from this session. |
| Secret on `main` | `git ls-files` → `.devin/config.local.json` tracked; redacted key-path dump shows `/mcpServers/devin-platform/headers/Authorization`; introduced in `958b9ec`; `gh repo list` → DOCS **PUBLIC** (others private). | Whether the credential is still valid, and whether it was ever fetched by a third party, is **unknown** — no access-log surface. |
| Run folders | **None on `main`** (`CORPUS/audit/runs/` does not exist there). PR #46's 2026-08-03 folder remains branch-only. No new run folder in-window. | Existence checked via worktree + branch refs; hashes **not** recomputed, **no admission** performed. |
| Prior briefs | `~/scratchpad/lab_morning_briefs/`: 08-02, 08-03, 08-04 present; **07-31 / 08-01 still absent**. | A missing file evidences a missing artifact, not a missing fire. |

## Cycle cards

### Card 1 — Blocker (carried, high, third consecutive cycle): the `mcp.devin.ai` bearer token is still on `main` of the org's only public repo

`DOCS/.devin/config.local.json` remains **tracked** and has carried an `Authorization` header for the
Devin MCP control plane for **~45 days**, since the repository's initial commit, in the **only repo in
the org GitHub reports as PUBLIC**. This violates the Lab's own security rule ("secrets never go into
docs, prompts, candidate Acts, run reports, or screenshots") and its blast radius is **outside** the
Lab: the token addresses the control plane that runs these very loops, and the Lab's own boundary rule
says "no agent may expand its own permissions" — an exposed platform token is exactly that risk in
someone else's hands. Two prior briefs routed rotation + untracking to Dan; the file is byte-for-byte
unchanged. Remediation has two independent parts: **rotate the credential** (the only step that ends
exposure) and **untrack the file** (`.gitignore` + `git rm --cached`; history rewrite separate). This
session did not print, copy, rotate or delete anything.

### Card 2 — Decision (new evidence): *every* automation with an external target is aimed at a repository that does not exist

This cycle establishes the pattern is not confined to the verification fleet. `Lab Pulse` — the only
automation firing more often than daily — is instructed to clone **`lab-bootstrap`**, which **404s**
and does not exist anywhere reachable; it has nonetheless reported **"succeeded"** every 6 hours for
weeks, most recently 08-05T12:01:19Z. `PR Opened → Verification`, `CI Failure Investigation` and
`Release Tag → Evidence Bundle` filter **`Santo-Andre-Laboratory/CORPUS`**, also 404; Verification has
not fired since **2026-06-16**. So **4 of 6 automations point at nothing**, and the two that do work
(Morning Brief, Drift Audit) only write observations into a backlog nothing reviews. The Lab's health
signal is structurally fake-green: the platform reports success for sessions whose first instruction
cannot execute. This is a configuration decision, not a code fix.

### Card 3 — Ghost (carried): the ledger window is unreadable, so "quiet" cannot be distinguished from "unseen"

`public.logline_acts` was not queried (no CLI, no credentials, no MCP on automation sessions) and the
schedule layer returns 403. In-window Act movement is therefore **unknown, not zero**, and any second
trigger surface stays unidentifiable. The one thing this brief can say is narrower than usual: the
*git* window contains only this loop's own output, so if the Lab did work this cycle, it did it
somewhere this brief structurally cannot see. Recorded, not resolved.

`if_doubt`: rebuild this projection from `logline_acts`, git history, PR review/CI state, run-folder
hashes, per-invocation automation logs and the schedule inventory once ledger and schedule access exist.

## Movement

- **1 in-window commit**, DOCS, on a new branch, 0 on `main`: `aff446c` (08-04T13:08:37Z) — the
  2026-08-04 morning brief. PROJECTIONS / AUTOMATION / ATLAS: no commits.
- **1 in-window PR opened** (**#47**, 08-04T13:09Z); 0 merged, 0 closed. Backlog **46 → 47**.
- **0 new run folders**; `main` still has no `CORPUS/audit/runs/` at all.
- **Automation fires evidenced in-window:** Lab Pulse **08-05T12:01:19Z** (succeeded, no artifact,
  target repo 404); Morning Brief **08-05T13:00:56Z** (this session). The 08-04 brief commit is
  attributed to the prior day's Morning Brief fire. Nothing unattributed happened in this window.
- **New evidence produced by this session:** `lab-bootstrap` (Lab Pulse's clone target) does not
  exist in the org or on GitHub search — a mechanical explanation for the Pulse invisible-work Ghost;
  `main` carries **zero check-runs**; PR #47 has **0 reviews**; token on public `main` unchanged after
  a third cycle. No documentation was modified.

## Blockers

1. **Live credential on `main` of the org's only public repo** (Card 1) — ~45 days, unrotated,
   tracked, unchanged across three remediation cycles.
2. **4 of 6 automations target non-existent repositories** (Card 2): Pulse → `lab-bootstrap` (404);
   Verification / CI-Failure / Release-Tag → `Santo-Andre-Laboratory/CORPUS` (404).
3. **Activation boundary effectively closed:** 47 open PRs, 0 merged/closed/reviewed ever; `main`
   frozen ~45 days; 49 remote branches; no recorded Gate or backlog policy anywhere in the repos.
4. **Ledger unreachable from this loop:** automation-triggered sessions get **no MCP servers** and no
   `lab`/`supabase`/`psql` binary or credentials exist here, so step 2 of the playbook cannot run.
5. **No CI in any repo** (0 check-runs on `main`), so nothing independent gates any of the above.
6. **Schedule layer unreadable:** `devin_schedule_manage` → 403 (`org.schedules.manage` missing).

## Risks / ghosts

1. **`ghost.token-exposure-window.2026-06-21→08-05`** — carried; ~45 days public, unrotated; whether
   the token was fetched or used is unknown. Absence of a known incident is not evidence of none.
2. **`ghost.ledger-window-unreadable.2026-08-05`** — in-window Act movement unknown, not zero.
3. **`ghost.lab-pulse-invisible-work.2026-06→08`** — **narrowed**: the clone target `lab-bootstrap`
   does not exist, so "no artifact" is expected; whether each fire errored or improvised is unreadable.
4. **`ghost.brief-cadence-gap.2026-07-31→08-01`** — carried; fire status still unreadable (403).
5. **`ghost.synthesis-trigger.2026-08-03`** — pre-window; no matching automation among the 6.
6. **`ghost.da-001-origin.2026-07-26`** — still open; session-level read access unavailable.
7. **Fake green, now demonstrated twice:** absent CI is not passing CI, and "automation succeeded" is
   compatible with an automation whose target repository does not exist.
8. **Observation as substitute for consequence**, carried: 47 PRs, overwhelmingly the Lab watching
   itself, unread. This brief adds the next one and names the risk rather than resolving it.
9. **Decision-loop fatigue.** Ledger access, Gate policy, the exposed token and mis-targeted
   automations have recurred across ~18 briefs with no recorded decision. Any off-ledger decision is
   recorded nowhere observable.
10. **Candidate misuse.** This file must not become a hidden source of truth or be read as admission.

## Decisions for Dan (≤3)

1. **Rotate the Devin MCP token and untrack `.devin/config.local.json` — today.** Rotation is the only
   step that ends exposure; `.gitignore` + `git rm --cached` stops re-publication; history rewrite is
   optional and separate. ~45 days on the org's only public repo, unchanged across three briefs.
   *No rotation, deletion or history change was performed by this session.*
2. **Re-target or disable the four automations that point at nothing.** Either repoint
   Verification / CI-Failure / Release-Tag from `Santo-Andre-Laboratory/CORPUS` to `DOCS`, and give
   Lab Pulse a target that exists (or disable it), or accept that 4 of 6 loops burn sessions and emit
   green signals for work that cannot happen. Related access asks: grant `org.schedules.manage` and
   attach the ledger MCP server to the Morning Brief automation so the brief can run step 2 of its own
   playbook.
3. **Declare the backlog / Gate policy.** 47 open PRs, 0 admitted, `main` frozen ~45 days, holding
   PR #46's 19 hashed `act.json` records off-`main`. Decide: (a) admit/merge the Gate-ready receipts,
   (b) keep loops register-only and stop routing them through PRs, or (c) triage-close under a stated
   rule. *No merge, close or admission was performed by this session.*

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all
four repos; (3) PR review + CI state for DOCS #1–#47; (4) run-folder artifact existence and hash
recomputation; (5) the org schedule inventory and per-invocation automation logs (especially Lab Pulse
fires against the missing `lab-bootstrap`); (6) any access log for the exposed `mcp.devin.ai`
credential. No admission is claimed.
