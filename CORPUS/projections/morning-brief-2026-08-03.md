# Lab Morning Brief — 2026-08-03 13:00 UTC

> **Projection candidate, not truth.** Not an admitted Act, not evidence closure.
> No merge, publication, notification, admission or other external consequence was created by
> this session. `public.logline_acts` was **not** queried from this session.

Window: `2026-08-02T13:00:00Z` → `2026-08-03T13:00:00Z`.
Produced under playbook `lab-morning-brief` with skill `lab-read-first`. Rebuildable.

## What changed vs the prior cycle

- **The window is not empty.** Three commits, three PRs (**#42, #43, #44**), backlog **41 → 44 open,
  0 merged, 0 closed, all-time**. All three land on unmerged branches; `main` is still `958b9ec`
  (06-21) — **~43 days, 0 admissions**.
- **New (high, security): a bearer token is committed on `main` of a public repo.**
  `DOCS/.devin/config.local.json` is tracked and carries an `Authorization: Bearer cog_2…` header for
  `https://mcp.devin.ai/mcp`. Present since the **initial commit `958b9ec` (2026-06-21)**;
  `Santo-Andre-Laboratory/DOCS` is `visibility: public`. Surfaced in-window by the weekly synthesis
  (its **B-05**) and independently re-verified here by `git ls-files` + a redacted key-path dump.
  The value was **not** printed, copied or rotated by this session.
- **Two loops produced substantive artifacts in-window — and both reached the ledger.** The doc drift
  audit (08-02T23:06Z, PR #43) registered **7 findings + 1 evidence-closure as 8 `logline.receipt.v0`
  records** with content hashes, verified against the mirrored reference verifier; the weekly
  synthesis (08-03T09:06Z, PR #44) covered all 10 research fronts. Both report Supabase MCP results:
  `ipfbjwhnhgbxoynqmfxz` = **INACTIVE (paused)**, `execute_sql`/`list_tables` → connection timeout,
  `restore_project` → refused (read-only). **The 5-cycle-carried "paused, unverified" claim is now
  backed by in-window artifacts** — as those runs' reported results, not as admitted truth.
- **New Ghost — the artifacts have no matching automation fire.** `CORPUS — Weekly Doc Drift Audit`
  still shows last invocation **2026-07-27T17:00:17Z**, and there is **no synthesis automation at all**
  among the 6; yet an audit ran 08-02T23:06Z and a synthesis ran 08-03T09:06Z. The synthesis names a
  schedule `0 9 * * 1`, but `devin_schedule_manage list` → **HTTP 403** (`org.schedules.manage`
  missing). Which trigger produced this work is **unknown, not absent**.
- **Cadence partly repaired, gap not closed:** the brief series resumed 08-02 and continues today;
  **07-31 / 08-01 remain missing** and their fire status is still unreadable.
- **Everything else re-verified unchanged:** standalone `CORPUS` still absent (org = ATLAS,
  AUTOMATION, DOCS, PROJECTIONS); three automations still filter
  `repository.full_name == "Santo-Andre-Laboratory/CORPUS"`; `PR Opened → Verification` **still last
  fired 2026-06-16T04:10:08Z**; **0 reviews** on #42/#43/#44; no MCP servers on any of the 6
  automations; no `.github/workflows` anywhere; `00_STRUCTURE.md` still "309 arquivos úteis";
  `13_DEVIN_WEB_LAB_INTEGRATION.md` still calls `lab_log` the single ledger (10/16/21/62) and
  deprecates it (66).

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `00_STRUCTURE.md` + `11_VISION.md` on `main`. Canon separations intact. | `00_STRUCTURE.md` is itself a standing drift finding (DA-005). |
| `lab-read-first` | Read from `CORPUS/.agents/skills/lab-read-first/SKILL.md`; procedure followed. | — |
| `public.logline_acts` | **Not queried by this session**: `which lab supabase psql` → empty, no ledger credentials in env, and automation-triggered sessions get **no MCP servers**. | In-window Act movement is **unknown**, not zero. Paused state is carried from in-window peer artifacts. |
| Git | Fresh clones of DOCS / PROJECTIONS / AUTOMATION / ATLAS (standalone `CORPUS` clone fails again). In-window: **3 commits**, all DOCS, all on new branches: `db55ec3` (08-03T09:06Z synthesis), `e120bd6` (08-02T23:06Z audit), `94880cf` (08-02T13:04Z brief). Tips: DOCS `958b9ec`, PROJECTIONS `e12f6cb`, AUTOMATION `9b16775`, ATLAS `d3e1e57`. | Authoritative for git; silent about the ledger. |
| Pull requests | DOCS **44 open / 0 merged / 0 closed**; in-window **#42, #43, #44**. `pulls/N/reviews` for 42/43/44 → **0 each**. PROJECTIONS 0, ATLAS 0, AUTOMATION 0 open / 1 merged (06-21). | Non-merge = deferral **or** stuck activation boundary; git cannot distinguish. |
| CI | **No `.github/workflows` in any repo.** | Absent, not green. |
| Automations | 6 enabled, all `danvoulez`, **none with MCP servers**. Last fires: Morning Brief **08-03T13:00:42Z** (this session), Lab Pulse **08-03T12:00:54Z**, Weekly Doc Drift Audit **07-27T17:00:17Z** (next due **today 17:00Z**), PR-Opened→Verification **06-16T04:10:08Z**. | "succeeded" is a platform outcome (a session ran), not a Lab outcome. Only the last invocation is exposed. |
| Schedules | `devin_schedule_manage list` → **403, missing `org.schedules.manage`**. | The trigger behind the 08-02 audit and 08-03 synthesis cannot be identified from this session. |
| Secret on `main` | `git ls-files` → `.devin/config.local.json` tracked; key-path dump (values redacted) shows one `Authorization: Bearer cog_2…` for `mcp.devin.ai`; introduced in `958b9ec`; repo `visibility: public`. | Whether the credential is still valid, and whether it was ever used by a third party, is **unknown** — no access-log surface. |
| Run folders | Two new artifact folders in-window, both on PR branches: `09_processes/lab/audits/2026-08-02_doc_drift/` (9 files) and `10_research/synthesis/2026-08-03/`. **Still none on `main`.** | Existence verified via git; hashes **not** recomputed here, **no admission** performed. |
| Prior briefs | `~/scratchpad/lab_morning_briefs/`: 08-02 present, **07-31 / 08-01 still absent**. | A missing file evidences a missing artifact, not a missing fire. |

## Cycle cards

### Card 1 — Blocker (new, high): a bearer token for `mcp.devin.ai` sits on `main` of a public repo

`DOCS/.devin/config.local.json` is **tracked**, not ignored, and has carried an
`Authorization: Bearer cog_2…` header since the repository's **initial commit on 2026-06-21** — 43 days
in a repo GitHub reports as `public`. This is a direct violation of the Lab's own security rule
("secrets never go into docs, prompts, candidate Acts, run reports, or screenshots") and it is the
first Lab finding whose blast radius is **outside** the Lab: the token addresses the Devin platform MCP
endpoint, i.e. the same control plane that runs these loops. Remediation is a human decision with two
independent parts — **rotate the credential** (the only step that actually ends exposure; removal from
history does not) and **untrack the file** (`.gitignore` + `git rm --cached`, with history rewrite as a
separate call). This session did not print, copy, rotate or delete anything.

### Card 2 — Ghost (new): real work appeared with no automation fire to account for it

The two most substantive artifacts the Lab has produced in weeks — the 08-02 doc drift audit (8 hashed
receipt records, verifier-checked) and the 08-03 weekly synthesis — have **no corresponding automation
invocation**: the weekly-audit automation still reads 07-27, and no synthesis automation exists among
the 6. They also had a capability this session lacks (Supabase MCP), while all 6 automations are
configured with **no MCP servers**. The most economical reading is that a **separate schedule layer**
drives them — the synthesis cites `0 9 * * 1` — but `devin_schedule_manage` returns **403** here, so it
cannot be confirmed. Recorded as `ghost.unattributed-loop-trigger.2026-08-02→03`, not coerced into
"hidden automation" or "manual run". Consequence to note: the Lab currently has **two trigger surfaces,
only one of which its own brief can see** — the brief has been reporting automation state as if it were
the whole picture, and Card 1 of the 07-31/08-01 cadence Ghost may have the same explanation.

### Card 3 — Decision: 44 open PRs, still 0 admitted — and now the backlog holds hashed receipts

The activation boundary is unchanged, but its content changed: PR #43 carries **8 `logline.receipt.v0`
records with content hashes verified against the reference verifier** — the closest thing to
Gate-ready material the Lab has produced. It sits unreviewed next to 43 other unmerged PRs, and the
audit's own findings (DA-002 ledger unverifiable, DA-005 "309 arquivos") describe drift that is still
live on `main` **because nothing merges**. The load-bearing question is now sharper than backlog
hygiene: either the audit's receipts are Gate-eligible (then something must admit them), or they are
register-only by design (then the Lab should stop routing them through PRs and say so).

`if_doubt`: rebuild this projection from `logline_acts`, git history, PR review/CI state, run-folder
hashes, per-invocation automation logs and the schedule inventory once ledger and schedule access exist.

## Movement

- **3 in-window commits**, all in DOCS, all on new branches (0 on `main`): `94880cf` brief 08-02,
  `e120bd6` doc drift audit 08-02, `db55ec3` weekly synthesis 08-03.
- **3 in-window PRs opened** (#42, #43, #44); 0 merged, 0 closed. Backlog **41 → 44**.
- **2 new artifact folders**: `09_processes/lab/audits/2026-08-02_doc_drift/` (7 memory-register +
  1 evidence-closure + README, all hashed) and `10_research/synthesis/2026-08-03/`.
- **Automation fires evidenced in-window:** Lab Pulse **08-03T12:00:54Z** (succeeded, still no
  observable artifact); Morning Brief **08-03T13:00:42Z** (this session).
- **New evidence produced by this session:** independent confirmation of the tracked bearer token on
  `main` and of `DOCS` being public; the mismatch between in-window artifacts and automation
  invocation records; `devin_schedule_manage` 403; 0 reviews on #42–#44; re-verified drift on `main`.
  No documentation was modified.

## Blockers

1. **Live credential on `main` of a public repo** (Card 1) — 43 days, unrotated, tracked.
2. **Activation boundary effectively closed:** 44 open PRs, 0 merged/closed/reviewed ever; `main`
   frozen ~43 days; no recorded Gate or backlog policy anywhere in the repos.
3. **Ledger paused** (`ipfbjwhnhgbxoynqmfxz` INACTIVE; restore refused under read-only MCP) — now
   evidence-backed by in-window peer runs rather than carried. No registration, activation or
   evidence closure can occur against it.
4. **Brief sessions have no ledger path at all:** automation-triggered sessions get **no MCP servers**,
   so step 2 of the playbook (query `logline_acts`) cannot be executed by this loop even if the
   ledger were up.
5. **Three automations bound to a non-existent repo**, plus Lab Pulse cloning a non-existent
   `lab-bootstrap`: no verification / CI-investigation / release-evidence loop can fire where work lands.
6. **No CI in any repo**, so nothing independent gates any of the above.
7. **Partial platform read access:** schedules 403; per-fire logs and session outputs unreadable.

## Risks / ghosts

1. **`ghost.unattributed-loop-trigger.2026-08-02→03`** (new) — substantive artifacts with no matching
   automation fire and no readable schedule inventory.
2. **`ghost.token-exposure-window.2026-06-21→08-03`** (new) — the token has been public for 43 days;
   whether it was fetched or used by anyone is unknown. Absence of an incident is not evidence of none.
3. **`ghost.brief-cadence-gap.2026-07-31→08-01`** — carried; possibly explained by Card 2.
4. **`ghost.lab-pulse-invisible-work.2026-06→08`** — fired again in-window, still no artifact.
5. **`ghost.ledger-window-unreadable.2026-08-03`** — in-window Act movement unknown, not zero.
6. **`ghost.da-001-origin.2026-07-26`** — still open; session-level read access still unavailable.
7. **Fake green, two ways:** absent CI is not passing CI; "automation succeeded" is not "Lab healthy".
8. **Observation as substitute for consequence**, carried: 44 PRs, overwhelmingly the Lab watching
   itself, unread. This brief adds the 45th and names the risk rather than resolving it.
9. **Decision-loop fatigue.** Ledger access, Gate policy and the mis-targeted automations have recurred
   across ~16 briefs with no recorded decision. Any off-ledger decision is recorded nowhere observable.
10. **Candidate misuse.** This file must not become a hidden source of truth or be read as admission.

## Decisions for Dan (≤3)

1. **Rotate the `cog_2…` Devin MCP token and untrack `.devin/config.local.json` — today.** Rotation is
   the only step that ends exposure; `.gitignore` + `git rm --cached` stops re-publication; history
   rewrite is optional and separate. 43 days public on a repo anyone can clone. *No rotation, deletion
   or history change was performed by this session.*
2. **Grant `org.schedules.manage` read (or the schedule inventory some other way).** The Lab is running
   at least one loop the brief cannot see (Card 2); until that surface is readable, the brief
   systematically under-reports the Lab's own activity and Ghosts stay open by construction. Attaching
   the Supabase MCP server to the Morning Brief automation would additionally let step 2 of the
   playbook run for the first time.
3. **Declare the backlog policy — and decide specifically about PR #43.** (a) admit/merge the 8 hashed
   audit receipts and the drift fixes they justify, (b) keep them register-only and have loops write to
   `runs/` without PRs, or (c) triage-close under a stated rule. Any of the three ends ~43 days of
   monotonic growth. *No merge, close or admission was performed by this session.*

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all
four repos; (3) PR review + CI state for DOCS #1–#44; (4) run-folder artifact existence and hash
recomputation for `09_processes/lab/audits/2026-08-02_doc_drift/` and `10_research/synthesis/2026-08-03/`;
(5) the org schedule inventory and per-invocation automation logs; (6) any access log for the exposed
`mcp.devin.ai` credential. No admission is claimed.
