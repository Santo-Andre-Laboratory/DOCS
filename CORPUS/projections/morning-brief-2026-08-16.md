# Lab Morning Brief — 2026-08-16 13:00 UTC

> **Projection candidate, not truth.** Not an admitted Act, not evidence closure.
> No merge, publication, notification, admission or other external consequence was created by
> this session. `public.logline_acts` was **not** queried from this session.

Window: `2026-08-15T13:00:00Z` → `2026-08-16T13:00:00Z`.
Produced under playbook `lab-morning-brief` with skill `lab-read-first`. Rebuildable.

## What changed vs the prior cycle

- **The window is completely empty, and so were the three before it.** `git log --all --since=2026-08-15T13:00Z`
  returns **0 commits** in **all four** repos. The last commit anywhere in the org is `dfffe93`
  (DOCS, **2026-08-12T13:15:05Z**, the 08-12 brief branch) — **3 d 23 h 45 min** of total silence at the
  moment of writing. No PR was opened, reviewed, merged or closed. Unlike every previous cycle, the
  window does not even contain the brief that reports on it: **no artifact exists for 08-13, 08-14 or
  08-15** — verified first-hand, not inferred from the local scratchpad: `git branch -r` has brief
  branches up to `…-lab-morning-brief-2026-08-12` and none after.
- **The cadence gap is now perfectly regular, which makes it systematic rather than random.** Over the
  five full weeks 07-12 → 08-15 the brief series has **Sun 5/5, Mon 5/5, Tue 5/5, Wed 5/5, Thu 3/5,
  Fri 0/5, Sat 0/5**. Ten consecutive Friday/Saturday windows have produced **zero** artifacts while the
  trigger is `FREQ=DAILY;BYHOUR=13;BYMINUTE=0`. The automation itself is demonstrably alive: its
  **last invocation is 2026-08-16T13:01:00Z, `succeeded`** — this session. So the misses are either
  **non-fires** or **fires that produced nothing**, and the platform surface exposes only the *last*
  invocation, so this brief **cannot** distinguish the two (`org.sessions.view` → **403**). Registered as
  a **sharpened ghost**, not a diagnosis.
- **The reproducible audit lineage is now first-hand, on a different machine.** Previous briefs
  inherited "the 08-10 lineage is environment-independent" from sibling sessions. Re-checked here from a
  **fresh clone**: all **29** committed records in `CORPUS/audit/runs/2026-08-10_doc_drift_audit/records/`
  pass the pinned `verify-receipt.mjs` (**29/29, 0 failures**), and re-running its `gen_records.py` from a
  **detached non-base HEAD (`8fba524`)** leaves `git status --porcelain` **empty** — byte-identical output,
  no runtime `git rev-parse HEAD` dependence. The 08-09 lineage's opposite behaviour (content addresses
  that change with the working tree) therefore stands as a **lineage-specific defect**, not an artifact of
  one machine.
- **The 08-12 brief's own candidate records verify from a clean, independent checkout.** Both
  `morning-brief-2026-08-12.{memory-register,evidence-closure}.act.json` → `✓ receipt OK`
  (`6bd24be7…`, `50ddd908…`). Cross-session hash stability now holds for two consecutive brief cycles.
- **The ledger was not read again — carried count ≈ 23rd consecutive cycle.** `mcp_tool list_servers` →
  **"No MCP servers found."**; all **6** automations report `MCP servers: (none)`; Supabase MCP remains
  `is_installed: true, is_enabled: true, installation_scope: org` and attached to **0 of 6**. No
  `lab`/`supabase`/`psql` binary and no ledger credential in this environment. The `INACTIVE` project
  claim (`ipfbjwhnhgbxoynqmfxz`) remains **second-hand and unverified here**.
- **The bearer token is still on `main` of the org's only public repo — 56 days, byte-identical for a
  ninth consecutive brief.** `.devin/config.local.json` **tracked**, blob **`fafe705`**; the GitHub API
  re-confirms DOCS `visibility: public`. **No remediation evidenced.**
- **Everything else re-verified unchanged:** DOCS **56 open / 0 merged / 0 closed** all-time and
  **0 of 56** PRs carry any review; `commits/main/check-runs` → **`total_count: 0`**; no
  `.github/workflows` in any repo; **58** remote branches; `main` still `958b9ec` (**56 days**);
  `pushed_at` **2026-08-12T13:15:11Z**; standalone `CORPUS` repo still **404** while three automations
  still filter on it; weekly audit last fired **2026-08-10T17:00:43Z**, next due **Mon 2026-08-17T17:00Z**;
  Lab Pulse last fired **2026-08-16T12:00:11Z** (`succeeded`) with no artifact anywhere;
  `org.sessions.view` and `org.schedules.manage` both still **403**.

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `00_STRUCTURE.md` + `11_VISION.md` on `main`. Canon separations intact (registration permissive / activation contractual; projection ≠ authority; unknown ≠ false; 1–3 cards per cycle). | `00_STRUCTURE.md` is itself a standing drift finding (still titled `Meu-Lab`). |
| `lab-read-first` | Read from `DOCS/CORPUS/.agents/skills/lab-read-first/SKILL.md`; procedure followed (inspect state → identify evidence → smallest useful work → result with unknowns → candidate, no admission). | — |
| `public.logline_acts` | **Not queried by this session**: `mcp_tool list_servers` → none; no `lab`/`supabase`/`psql` on PATH; no ledger credential in env; the Morning Brief automation attaches no MCP server. | In-window Act movement is **unknown, not zero**. |
| Git | Fresh clones of DOCS / PROJECTIONS / AUTOMATION / ATLAS (standalone `CORPUS` → not found). `git log --all --since=2026-08-15T13:00Z` → **0 commits in all four**. Since 08-12: also **0**. Last commit anywhere `dfffe93` 2026-08-12T13:15:05Z. `main` unchanged `958b9ec`; remote branches **58**. | Authoritative for git; silent about the ledger. |
| Missing briefs 08-13/14/15 | First-hand: no branch, no commit, no PR for those dates in any repo. | Evidences **missing artifacts**, not missing *fires*. |
| Pull requests | DOCS **56 open / 0 merged / 0 closed** all-time; **0 opened in-window**; `reviews` empty on **56/56**. | Review absence is observable; off-platform review is not. |
| CI | `commits/main/check-runs` → `total_count: 0`; no `.github/workflows` in any of the 4 repos. | Absent CI ≠ passing CI. |
| Automations | 6 enabled, all `danvoulez`, all `MCP servers: (none)`. Morning Brief last **2026-08-16T13:01:00Z succeeded** (this session, 10 ACU, 1/day); Lab Pulse last **2026-08-16T12:00:11Z succeeded** (5 ACU, 4/day); Weekly Doc Drift Audit last **2026-08-10T17:00:43Z**; `PR Opened → Verification` last **2026-06-16T04:10:08Z**; `CI Failure Investigation` and `Release Tag → Evidence Bundle` report no invocation. | Only the **last** invocation is exposed — fire history for 08-13/14/15 is **unreadable**. "succeeded" is a platform outcome, not a Lab one. |
| Audit lineage 08-10 | Fresh worktree at `origin/devin/1786381403-weekly-doc-drift-audit-2026-08-10` (HEAD `8fba524`). **29/29** records pass `verify-receipt.mjs`; `python3 gen_records.py` re-run → `git status --porcelain` **empty**. | Verifies **form** and environment independence, **not** the truth of the 15 findings. |
| 08-12 candidate records | Both extracted from the 08-12 branch into a clean path and verified → `✓ receipt OK` twice. | Confirms cross-session hash stability; **not** admission. |
| Secret on `main` | `git ls-files -s .devin/config.local.json` → tracked, blob `fafe705…`; `gh api repos/…/DOCS` → `visibility: public`. | Validity, and whether it was ever fetched, remain **unknown** — no access-log surface. |
| Sessions / schedules | `devin_session_search(created_after=1786622400)` → **403 `org.sessions.view`**; `devin_schedule_manage list` → **403 `org.schedules.manage`** (both re-attempted). | Producer sessions and missed fires remain unreadable. |
| Prior briefs | `~/scratchpad/lab_morning_briefs/`: **23 files**, 07-12 → 08-12. Missing **07-16/17/18, 07-24/25, 07-31, 08-01, 08-07/08, 08-13/14/15**. Weekday tally: Sun–Wed **20/20**, Thu **3/5**, Fri **0/5**, Sat **0/5**. | A missing file evidences a missing artifact, not a missing fire. |

## Cycle cards

### Card 1 — Movement (the only movement is verification-side, and it is now first-hand)

Nothing moved in the Lab this window: **0 commits, 0 PRs, 0 reviews**, four days of silence. The one
thing that did move is the **quality of the evidence** behind a claim this series has been carrying
second-hand. From a **fresh clone on a different machine**, the 08-10 audit lineage now checks out
end-to-end: **29/29** committed records pass the pinned reference verifier, and its generator, re-run
from a **detached non-base commit (`8fba524`)**, reproduces every file **byte-identically** — no runtime
`git rev-parse HEAD`, so `id == content_hash` is a property of the *record*, not of the *machine*. The
08-12 brief's own two candidate records also verify from a clean checkout (`6bd24be7…`, `50ddd908…`),
making cross-session hash stability true for two consecutive cycles. Net: the Lab has **one lineage that
is demonstrably reproducible anywhere** and **one that is not**, and that contrast is no longer
inherited — it is first-hand. This is verification of **form only**; it is **not admission** and says
nothing about whether the 15 findings are correctly judged.

### Card 2 — Blocker (carried, high, ninth consecutive cycle): the `mcp.devin.ai` bearer token is still on `main` of the org's only public repo

`DOCS/.devin/config.local.json` remains **tracked** and byte-identical (blob `fafe705`), carrying an
`Authorization` header for the Devin MCP control plane for **56 days**, since the repository's initial
commit, in the **only repo GitHub reports as `public`** (re-confirmed today). It violates the Lab's own
rule ("secrets never go into docs, prompts, candidate Acts, run reports, or screenshots") and its blast
radius is **outside** the Lab: that token addresses the control plane that runs these loops, while the
boundary rule says "no agent may expand its own permissions". Remediation still has two independent
parts: **rotate the credential** (the only step that ends exposure) and **untrack the file**
(`.gitignore` + `git rm --cached`; history rewrite separate and optional). This session did not print,
copy, rotate or delete anything. Routed to Dan for the **ninth** consecutive brief with no evidenced
change.

### Card 3 — Ghost sharpened into a testable one: the brief's absence on Fri/Sat is a pattern, not noise

Ten consecutive Friday and Saturday windows have produced **no artifact** (Fri **0/5**, Sat **0/5**),
against **20/20** on Sun–Wed and **3/5** on Thu — while the trigger reads `FREQ=DAILY`. A failure that
lands on exactly the same two weekdays for five weeks is **systematic**, and this window's total silence
(four days, no commit anywhere) is the same pattern extended by a missed Thursday. Two hypotheses remain
live and this brief can rule out neither: the automation **does not fire** on those days, or it **fires
and its sessions produce nothing**. The discriminating evidence is exactly the surface that is closed —
`org.sessions.view` is **403** and only the *last* invocation is exposed, so the loop cannot audit its own
cadence. Meanwhile the one loop that reports `succeeded` four times a day (**Lab Pulse**, last
2026-08-16T12:00:11Z) has produced **zero** artifacts in any repo across the whole silent stretch, so
"succeeded" and "did something the Lab can see" are demonstrably different properties here.

## Decisions for Dan (≤3, routed — none executed here)

1. **Rotate the Devin MCP bearer token and untrack `.devin/config.local.json` today.** Ninth cycle,
   **56 days**, public repo, control-plane scope. Rotation ends the exposure; untracking prevents
   recurrence. *No rotation, deletion, history rewrite or `.gitignore` change was performed by this
   session.*
2. **Adopt the 08-10 lineage as the canonical audit lineage and make the vendored verifier the org's
   first CI check.** It is now first-hand reproducible from any commit, while the 08-09 lineage's
   content addresses depend on the checkout. Concretely: keep `CORPUS/audit/runs/<date>/` + F-numbering,
   require the base commit to be a **pinned literal** (never runtime `git rev-parse HEAD`), and run
   `external/LogLine-Foundation/conformance/tools/verify-receipt.mjs` over `CORPUS/**/*.act.json` plus a
   re-run determinism check from a non-base commit. There is currently **no CI at all** in any repo.
   *No branch merged, no generator edited, no workflow added by this session.*
3. **State the intended operating mode, because the loops can no longer infer it.** Two things need a
   sentence each: (a) **cadence** — is the brief meant to run seven days a week (then the Fri/Sat/Thu
   misses are a real defect worth granting `org.sessions.view` to diagnose) or Sun–Thu (then change the
   `rrule` and stop registering the gap as a ghost); and (b) **the ledger** — restore
   `ipfbjwhnhgbxoynqmfxz` with read-scoped access wired into the brief, or declare it **intentionally
   cold**. "Cold ledger" and "weekday-only cadence" are both legitimate answers; ~23 cycles of silent
   degradation to git-only is not. *No automation, permission, schedule, MCP or Supabase change was
   performed by this session.*

## Candidate records for this brief

Emitted in **canon shape** (nine flat string slots + top-level AUX + `hashes`/`id`), hashes filled and
checked with the pinned reference verifier. These are candidate hashes, **not admitted ledger IDs**.

| Record | file |
|---|---|
| memory-register | `CORPUS/projections/candidate_acts/morning-brief-2026-08-16.memory-register.act.json` |
| evidence-closure | `CORPUS/projections/candidate_acts/morning-brief-2026-08-16.evidence-closure.act.json` |

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all four
repos; (3) PR review + CI state for DOCS #1–#56; (4) **the full invocation history** of
`auto-0ab89ae8…` for 2026-08-13/14/15 plus the per-session transcripts of any fires — the single piece of
evidence that would resolve the Fri/Sat cadence ghost; (5) per-session transcripts for the sessions that
produced the **2026-08-09 audit** and the **2026-08-10 weekly synthesis**, which still match no automation;
(6) any access log for the exposed `mcp.devin.ai` credential. No admission is claimed.
