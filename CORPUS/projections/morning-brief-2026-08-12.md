# Lab Morning Brief — 2026-08-12 13:00 UTC

> **Projection candidate, not truth.** Not an admitted Act, not evidence closure.
> No merge, publication, notification, admission or other external consequence was created by
> this session. `public.logline_acts` was **not** queried from this session.

Window: `2026-08-11T13:00:00Z` → `2026-08-12T13:00:00Z`.
Produced under playbook `lab-morning-brief` with skill `lab-read-first`. Rebuildable.

## What changed vs the prior cycle

- **The window contains exactly one artifact — yesterday's own brief — and it is attributable.**
  `fa13741` (08-11T13:07:58Z, 3 files, +470) → **PR #55**, opened 13:08:36Z, **0 reviews**.
  The Morning Brief automation `auto-0ab89ae8…` (`FREQ=DAILY;BYHOUR=13`) fired **08-11T13:01:03Z**
  and the commit landed **6.9 minutes later**. That is the **second consecutive** cycle in which the
  in-window artifact traces end-to-end to a documented, budgeted, owned automation. Nothing else moved:
  **0** further commits on any branch of any of the four repos; PROJECTIONS `e12f6cb`, AUTOMATION
  `9b16775`, ATLAS `d3e1e57` untouched; `main` still `958b9ec` (**52 days**).
- **This session closed the outstanding rebuild item on the 08-09 audit lineage — with a negative
  result that is more useful than a clean one.** `CORPUS/audit/2026-08-09_doc_drift_audit/` **does**
  reproduce byte-identically: re-running `generate_records.py` regenerated **11/11 records + MANIFEST.json
  identical** — *but only when the checkout's `HEAD` equals the pinned base commit `958b9ec`.*
  The generator reads the commit at runtime (`git rev-parse HEAD`, `generate_records.py:44`) and writes it
  into every record, so re-running it **on its own audit branch** (`c18b4af`) mutated **all 11
  `content_hash` values and all 11 `id`s** while `tuple_hash` stayed stable. The 08-10 lineage's
  `gen_records.py` has **no `rev-parse`** — it carries the base commit as a literal, so it reproduces
  anywhere (confirmed clean yesterday). The two lineages therefore differ not only in **location** and
  **ID scheme** but in whether a record's **content address is a property of the record or of the
  machine that regenerated it**. Under the canon rule `id == content_hash`, the 08-09 lineage's ids are
  **environment-dependent**. Registered here as a **new ghost**, not as a verdict on the findings.
- **The pinned verifier is non-vacuous, and both lineages pass it.** All **11** committed 08-09 records
  pass `verify-receipt.mjs` (0 failures), so "canon-conformant as committed" now holds for **both**
  lineages. To check the claim is not empty, this session **tampered with a copy** (changed one `summary`
  string): the verifier failed it with `content_hash mismatch` **and** `id mismatch`. So the
  "verifier-clean" statements in this series carry real weight.
- **Yesterday's two candidate records were re-hashed by a second, independent implementation and match.**
  A python recomputation (sorted-key compact JSON over the record minus `hashes`/`id`) reproduced
  `1a23dd410d628e75…` and `8725d9461293c4f8…` exactly — cross-implementation agreement with the Node
  reference verifier, from a different session. Hash *stability across sessions* is now first-hand for
  this series, which is precisely what the 08-09 generator does not have.
- **The ledger was not read for the ~22nd consecutive cycle.** `mcp_tool list_servers` → **"No MCP servers
  found."**; all **6** automations still report `MCP servers: (none)`; Supabase MCP remains
  `is_installed: true, is_enabled: true, installation_scope: org` and attached to **0 of 6**. The
  `INACTIVE` project claim (`ipfbjwhnhgbxoynqmfxz`) remains **second-hand and unverified here**.
- **The bearer token is still on `main` of the org's only public repo — 52 days, byte-identical for an
  eighth consecutive brief.** `.devin/config.local.json` **tracked**, blob **`fafe705`**; `gh repo list`
  re-confirms **DOCS PUBLIC** (ATLAS / AUTOMATION / PROJECTIONS private). **No remediation evidenced.**
- **Everything else re-verified unchanged:** DOCS **55 open / 0 merged / 0 closed** all-time;
  `commits/main/check-runs` → **0**; no `.github/workflows` in any repo; **57** remote branches;
  standalone `CORPUS` repo still **404** while three automations still filter on it (`PR Opened →
  Verification` last fired **2026-06-16**, the day it was created); `00_STRUCTURE.md` still titled
  `Meu-Lab`; `org.sessions.view` and `org.schedules.manage` both still **403**.

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `00_STRUCTURE.md` + `11_VISION.md` on `main`. Canon separations intact (registration permissive / activation contractual; projection ≠ authority; unknown ≠ false; 1–3 cards per cycle). | `00_STRUCTURE.md` is itself a standing drift finding (F8). |
| `lab-read-first` | Read from `DOCS/CORPUS/.agents/skills/lab-read-first/SKILL.md`; procedure followed (inspect state → identify evidence → smallest useful work → result with unknowns → candidate, no admission). | — |
| `public.logline_acts` | **Not queried by this session**: `mcp_tool list_servers` → none; no `lab`/`supabase`/`psql` on PATH; no ledger credentials in env; the Morning Brief automation attaches no MCP server. | In-window Act movement is **unknown, not zero**. |
| Ledger project state | Still **second-hand**: three sibling artifacts report project `ipfbjwhnhgbxoynqmfxz` `INACTIVE`. Nothing new this cycle. | Repetition across sibling artifacts is **not** independent confirmation. |
| Git | Fresh clones of DOCS / PROJECTIONS / AUTOMATION / ATLAS (standalone `CORPUS` → not found). `git log --all --since=2026-08-11T13:00Z` → **1 commit** (`fa13741`, DOCS, brief branch); **0** in the other three. `main` unchanged `958b9ec`. Remote branches **57**. | Authoritative for git; silent about the ledger. |
| Pull requests | DOCS **55 open / 0 merged / 0 closed** all-time; **1 opened in-window** (#55, 08-11T13:08:36Z); `reviews` length **0**. | Review absence is observable; off-platform review is not. |
| CI | `commits/main/check-runs` → `total_count: 0`; no `.github/workflows` in any of the 4 repos. | Absent CI ≠ passing CI. |
| Automations | 6 enabled, all `danvoulez`, **all `MCP servers: (none)`**. In-window fires: Morning Brief **08-11T13:01:03Z** (per yesterday's brief) and **08-12T13:00:56Z** (this session, 10 ACU, 1/day); Lab Pulse **08-12T12:00:21Z** (succeeded, 5 ACU, 4/day); weekly audit last **08-10T17:00:43Z**, next due Mon 08-17T17:00Z. | Only the *last* invocation is exposed. "succeeded" is a platform outcome, not a Lab one. |
| Audit lineage 08-09 | Worktree at `c18b4af`. Committed records: **11/11 pass** the pinned verifier. Generator re-run **at `HEAD=958b9ec`** → 11 records + MANIFEST **byte-identical**; re-run **at `HEAD=c18b4af`** → **12 files modified**, all `content_hash`/`id` changed, `tuple_hash` unchanged. Cause: `generate_records.py:44` `git rev-parse HEAD`. | Verifies form and reproducibility conditions, **not** the truth of the 9 drifts + 1 ghost. |
| Audit lineage 08-10 | `gen_records.py` contains **no** `rev-parse`/runtime-HEAD read (grep); base commit is a literal. Consistent with yesterday's clean 29/29 re-run on its own branch. | Not re-run again this cycle; yesterday's result stands as the evidence. |
| Verifier soundness | Deliberately tampered copy of `drift-001` (one `summary` string) → `✗ receipt FAILED`, `content_hash mismatch` + `id mismatch`, exit 1. Tamper file was created outside the repo and not committed. | Shows the verifier detects content edits; says nothing about semantic correctness. |
| 08-11 candidate records | Both re-verified (`✓ receipt OK`) **and** independently re-hashed in python: stored `content_hash` == `id` == recomputed, for both records. | Confirms hashing is reproducible across implementations and sessions; **not** admission. |
| Secret on `main` | `git ls-files -s .devin/config.local.json` → tracked, blob `fafe705…`; `gh repo list` → DOCS **PUBLIC**. | Validity, and whether it was ever fetched, remain **unknown** — no access-log surface. |
| Sessions / schedules | `devin_session_search(created_after=1786539600)` → **403 `org.sessions.view`**; `devin_schedule_manage list` → **403 `org.schedules.manage`** (both re-attempted). | Producer sessions and missed fires remain unreadable. |
| Prior briefs | `~/scratchpad/lab_morning_briefs/`: **22 files**, 07-12 → 08-11. Missing **07-16/17/18, 07-24/25, 07-31, 08-01, 08-07, 08-08**. Weekday tally: Sun–Thu **22/24**, Fri **0/4**, Sat **0/4**. | A missing file evidences a missing artifact, not a missing fire. |

## Cycle cards

### Card 1 — Movement (new, verified this session): one audit lineage's content addresses depend on the machine that rebuilds them

Yesterday's brief left one item open: recompute hashes for the **other** audit lineage. Done, and the
answer is split. The 08-09 run folder **is** byte-reproducible — 11 records and its MANIFEST regenerate
identically — but **only if the checkout sits on the base commit `958b9ec`**. Its generator reads
`git rev-parse HEAD` at run time and stamps that value into every record and into the
`idempotency_key`, so re-running it on the branch where it actually lives changed **all 11 `content_hash`
values and all 11 `id`s**, leaving `tuple_hash` untouched. Under the canon rule `id == content_hash`,
that makes a finding's **content address a function of the working tree**, not of the finding — the exact
failure mode content addressing exists to prevent, and it also breaks the record's own idempotency key.
The 08-10 lineage does not have this defect (base commit is a literal; no runtime HEAD read). Two
supporting checks landed with it: the pinned verifier is **not** vacuous (a one-string tamper is caught
as `content_hash mismatch` + `id mismatch`), and yesterday's two brief records re-hash identically under
a **second, independent implementation** in a different session. So the Lab now has first-hand evidence
of *both* what stable content addressing looks like and where it is currently unstable. This is
verification of **form**; it is **not admission**, and it says nothing about whether the 9 drifts are
correctly judged.

### Card 2 — Blocker (carried, high, eighth consecutive cycle): the `mcp.devin.ai` bearer token is still on `main` of the org's only public repo

`DOCS/.devin/config.local.json` remains **tracked** and byte-identical (blob `fafe705`), carrying an
`Authorization` header for the Devin MCP control plane for **52 days**, since the repository's initial
commit, in the **only repo the org reports as PUBLIC** (re-confirmed today). It violates the Lab's own
rule ("secrets never go into docs, prompts, candidate Acts, run reports, or screenshots") and its blast
radius is **outside** the Lab: that token addresses the control plane that runs these loops, while the
boundary rule says "no agent may expand its own permissions". Remediation still has two independent
parts: **rotate the credential** (the only step that ends exposure) and **untrack the file**
(`.gitignore` + `git rm --cached`; history rewrite separate and optional). This session did not print,
copy, rotate or delete anything. Routed to Dan for the **eighth** consecutive brief with no evidenced
change.

### Card 3 — Blocker (carried, sharpening): the loops are now idle *and* nothing has been admitted

This window produced **one** artifact — the brief that reports on the previous window. Strip that out and
the Lab moved **zero** commits, **zero** reviews, **zero** merges. That is not a quiet day inside a
working system: it is the steady state of a system whose only consumers are its own reporters.
**55 open PRs, 0 ever merged, closed or reviewed**, `main` frozen **52 days**, **57** remote branches,
**no CI**, and **no recorded Gate or backlog policy anywhere in the repos**. Three of the six automations
still watch a repository that does not exist (`Santo-Andre-Laboratory/CORPUS`), which is why
`PR Opened → Verification` has not fired since the day it was created despite 55 PRs. The one input the
whole design depends on — `public.logline_acts` — has been unreadable for ~22 cycles. The failure mode
named yesterday holds and tightens: **the Lab produces well-formed evidence that nothing consumes**, and
this cycle it barely produced even that.

## Decisions for Dan (≤3, routed — none executed here)

1. **Rotate the Devin MCP bearer token and untrack `.devin/config.local.json` today.** Eighth cycle,
   52 days, public repo, control-plane scope. Rotation ends the exposure; untracking prevents recurrence.
   *No rotation, deletion, history rewrite or `.gitignore` change was performed by this session.*
2. **Pick one audit lineage and fix the hash rule in the same decision.** Choose the location and ID
   scheme (`CORPUS/audit/runs/<date>/` + F-numbering vs `CORPUS/audit/<date>/` + DRIFT-/GHOST-), and
   adopt the 08-10 lineage's convention that the base commit is a **pinned literal**, never a runtime
   `git rev-parse HEAD` — otherwise `id == content_hash` is not reproducible off the base commit. The
   cheapest enforcement already sits vendored in the repo: run `verify-receipt.mjs` over
   `CORPUS/**/*.act.json` as the org's **first** CI check (there is currently none), plus a re-run
   determinism check from a non-base commit. *No branch was merged, no generator edited, no CI added.*
3. **Decide the ledger: restore `ipfbjwhnhgbxoynqmfxz` (with read-scoped access wired to the brief) or
   declare it intentionally cold.** ~22 cycles of degrading to git-only is now the normal operating mode
   of three loops (brief, weekly synthesis, `lab clock`). "Cold ledger" is a legitimate answer, but it
   must be **stated**. Optionally grant `org.sessions.view` / `org.schedules.manage` so the brief can
   close its own attribution ghosts. *No restore, resume, permission or automation change was performed
   by this session.*

## Candidate records for this brief

Emitted in **canon shape** (nine flat string slots + top-level AUX + `hashes`/`id`), hashes filled and
checked with the pinned reference verifier. These are candidate hashes, **not admitted ledger IDs**, and
they are **not comparable** with briefs before 2026-08-11, which carried no `hashes` block.

| Record | file |
|---|---|
| memory-register | `CORPUS/projections/candidate_acts/morning-brief-2026-08-12.memory-register.act.json` |
| evidence-closure | `CORPUS/projections/candidate_acts/morning-brief-2026-08-12.evidence-closure.act.json` |

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all four
repos; (3) PR review + CI state for DOCS #1–#55; (4) hash recomputation across both audit lineages —
**now done for both** (08-10: 29/29 byte-identical, environment-independent; 08-09: 11/11 byte-identical
**only at base commit `958b9ec`**); (5) the full org schedule/automation inventory **plus any trigger
surface outside the six known automations**, and per-session transcripts for the sessions that produced
the **2026-08-09 audit** and the **2026-08-10 weekly synthesis**, and for the missing **2026-08-07** and
**2026-08-08** Morning Brief fires; (6) any access log for the exposed `mcp.devin.ai` credential.
No admission is claimed.
