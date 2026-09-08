# Morning Brief — 2026-09-08 (projection candidate)

Window: **2026-09-07T13:00:00Z → 2026-09-08T13:00:00Z** (24h).

This is a **projection**, not evidence and not truth. It is a rebuildable function of the timeline;
if it diverges from `public.logline_acts`, this document is wrong. **No admission is claimed.**
Nothing outside this branch (plus one file in the shared automation scratchpad) was changed by the
session that produced it.

Produced under playbook `!lab_morning_brief` with skills `lab-read-first` and `lab-critic`, invoked
through the skill tool from `CORPUS/.agents/skills/` (DOCS clone root as project path).

## Playbook step 2 not executable from this session — ledger not measured this window

The single ledger is `public.logline_acts` in Supabase project `ipfbjwhnhgbxoynqmfxz`.

- `getent hosts ipfbjwhnhgbxoynqmfxz.supabase.co` → no result (exit 2);
  `curl …/rest/v1/logline_acts?select=id` → HTTP `000`. All six automations still carry
  `MCP servers: (none)`.
- Unlike last window, **no other producer measured the ledger in this window either**: the 09-07
  weekly audit states "Supabase not queried by choice". The last ledger reading anywhere remains
  the 09-06 audit's `INACTIVE`.

In-window **Act** movement is therefore **unknown, not zero**. Everything below derives from git,
the GitHub API and the Devin automation API — material, not ledger.

## Verified state (this session, first-hand unless attributed)

| Item | Result |
|---|---|
| In-window commits (all branches, 4 repos) | **2** — `48e7a32` 2026-09-07T13:08:35Z (brief 09-07, PR #75), `176853e` 2026-09-07T17:09:39Z (weekly doc-drift audit 09-07, PR #76) |
| In-window PRs opened | **2** — #75 (13:09:15Z), #76 (17:10:12Z); reviews **0 / 0**; comments: one `devin-ai-integration[bot]` boilerplate each |
| In-window run folders | **1** — `CORPUS/audit/runs/2026-09-07_doc_drift_audit/` (README, `gen_records.py`, `manifest.json`, `logs/`, `records/` with 72 receipts) |
| Candidate Acts in window | **74** (38 memory-register + 34 evidence-closure in the audit; 2 brief candidates) |
| Pinned verifier over the 72 audit receipts | **72 / 72** `✓ receipt OK` (stdout read, not exit code) |
| Pinned verifier over the 09-07 brief's 2 candidates | **2 / 2** |
| `gen_records.py` re-run (fresh dir, python3) | **72 / 72 records byte-identical** (`diff -rq` → 0 differences); `manifest.json` identical except `created_at` |
| Audit manifest | 38 findings: 34 confirmed, **4 ghosts** (F5, F20, F21, F29); F37, F38 new; F34 (tracked credential) still open |
| DOCS PRs all-time | **76 open / 0 merged / 0 closed** |
| `main` HEAD | `958b9ec`, unchanged since 2026-06-21 (**79 days**), one commit; **77** remote heads; repo **public** |
| PROJECTIONS / AUTOMATION / ATLAS | `e12f6cb` / `9b16775` / `d3e1e57` — untouched since June |
| CI | `check-runs` on `176853e` → **0**; **0** Actions workflows; `repos/…/CORPUS` → **404** (still the wired target of three GitHub-event automations) |
| `node` on this box | **absent**; Node 22 fetched into the session home to run the verifier (third consecutive cycle) |
| `.devin/config.local.json` on `main` | still tracked, blob `fafe705` **byte-identical, nineteenth consecutive brief**; `.gitignore` unchanged |
| Morning Brief automation | `auto-0ab89ae8`, last invocation **2026-09-08T13:01:17Z succeeded** (this session), MCP none |
| Weekly audit automation | `auto-ea47f2ec`, last invocation **2026-09-07T17:00:20Z succeeded** — 9 min before commit `176853e` |
| Lab Pulse | `auto-8b82c1aa`, last invocation **2026-09-08T12:00:15Z succeeded**, still **0** artifacts ever |
| Session visibility | `devin_session_interact get` on the audit's session `f742df85…` → **403** `Unauthorized` |

---

## Card 1 — Movement: the Monday weekly audit fired on schedule and its lineage is now fully reproducible

Two artifacts, both Monday:

1. **13:08:35Z** — the 09-07 morning brief (`48e7a32`, PR #75), 2/2 candidates verifier-clean.
2. **17:09:39Z** — the weekly doc-drift audit (`176853e`, PR #76): 72 receipts, 38 findings, all
   36 carried findings re-verified (176/176 anchors re-resolved, per its README), two new confirmed
   findings **F37** (`evidence_store` required by two process contracts, defined nowhere — this
   session confirmed the string appears only in `TEMPLATE.md`, `evidence-closure.v1.md`,
   `research-experiment.v1.md`) and **F38** (belief-layer docs describe the Gate as the *current*
   admitter against `12_TERMINOLOGY_TRANSITION.md`). Four ghosts preserved, not coerced.

What is genuinely new versus the 09-06 daily audit lineage: **`gen_records.py` reproduces all 72
records byte-for-byte, hashes and `id` included.** Last cycle's gap ("reproducible up to an
uncommitted fill step") does not exist in this lineage — the weekly audit is reproducible end to
end from one committed script. That is the first fully closed regeneration loop this brief has been
able to measure.

Last cycle's open prediction (c) — "09-08…09-12 silent apart from the daily brief" — becomes
testable from tomorrow.

## Card 2 — Blocker: 76 open PRs, 0 merged, and the audit now cites itself as its own precondition failure

The window's 74 candidate Acts pass the reference verifier and none is reachable from `main`:

- **0 merged / 0 reviewed out of 76 PRs**, 79 days. Both in-window PRs carry only bot boilerplate.
- **0 check-runs, 0 workflows.** The verifier ran only because this session fetched its own Node
  runtime — third consecutive cycle.
- **F37 turns inward.** The audit's own 34 `evidence-closure` records are instances of
  `activate.evidence_closure.v1`, which declares `requires_infra: evidence_store` — undefined
  anywhere in the tree. So every evidence-closure record in every lineage (including this brief's
  own, below) names an activation precondition that cannot currently be met. They are correctly
  register-only, but the catalog listing `evidence_closure` under plain "Active" is now
  contradicted by the audit that uses it.
- **Four unmerged audit lineages / ID schemes** are now live (F-numbers weekly, DA-numbers daily,
  DRIFT-AUDIT-001, plus the 08-30 run folder) — the audit itself flags picking one as an owner
  decision. Run-folder conventions: still three, none matching `RUN_FOLDER_STANDARD.md`.

Carried: `.devin/config.local.json` tracked on public `main`, blob `fafe705`, **19th consecutive
brief**, registered independently as F34 (critical) and DA-09 (high). *No value was printed, copied,
rotated or deleted by this session.*

## Card 3 — Ghost: Monday's audit is attributable; Sunday's still is not

Partial resolution of last cycle's Card 3. `auto-ea47f2ec` last fired **2026-09-07T17:00:20Z**;
commit `176853e` landed at 17:09:39Z; PR #76 names session `f742df857dd147728a55bbd6d67c512b`. The
Monday 17:00Z weekly lineage therefore **has an owner: the weekly automation** — inferred from
timing (9 min gap) and the automation's own last-invocation field, not from the session body, which
is 403 to this session. Marked *attributed by inference*, not confirmed.

What remains a Ghost, unchanged: the **Sunday ~23:0x audit lineage** (ten occurrences, last 09-06,
session `43ee7fc9…` 403) is produced by something not in the automation list. Two audit lineages,
two dispatchers, one identifiable. The **Monday 09:0x weekly research synthesis** did not appear for
the second week (last 08-31); still unattributed, still unknown-not-false.

Carried Ghost: **two memory surfaces, neither canonical.** git holds brief artifacts for **36**
dates; the shared scratchpad holds **31** files. The 09-07 cycle wrote to both.

---

## Carried state (verified where possible)

- **Credential on public `main`, 79 days, 19th brief.** Still tracked.
- **Ledger cold in every cycle that has measured it; not measured by anyone this window.**
- **Control-plane addressing unchanged**: three GitHub-event automations filter on the 404 `CORPUS`
  repo; `auto-ea47f2ec`'s prompt calls `!lab_doc_audit` (live macro `!lab_doc_drift_audit`) — yet
  the session evidently resolved it (F32 is a mismatch, not a failure); `auto-8b82c1aa` (`!war_room`,
  `lab-bootstrap` 404 via proxy) has produced 0 artifacts ever (only its last invocation is exposed; count not measurable).
- **`lab` CLI still absent**; DA-06 ghost unchanged.

## Decisions for Dan (≤3, routed — none executed here)

1. **Pick one audit lineage and ID scheme, or explicitly keep two.** The weekly F-lineage is now
   the strongest artifact the Lab has (72/72 verifier-clean, byte-reproducible from one script);
   the daily DA-lineage duplicates F37/F38 as DA-07/DA-04 with a different hash shape. Naming the
   weekly lineage canonical and retiring or subordinating the others is a one-line decision that
   removes a fork the audits themselves keep re-registering.
2. **Define `evidence_store` or move `evidence_closure` to "Infra-Dependent" in
   `PROCESS_CATALOG.md`** (F37). Until then every evidence-closure record — 34 this window plus this
   brief's own — cites an unmet precondition and cannot be more than register-only even if the Gate
   existed. Companion, unchanged: resume Supabase `ipfbjwhnhgbxoynqmfxz` or declare the ledger
   intentionally cold, and attach the read-only Supabase MCP to `auto-0ab89ae8`/`auto-ea47f2ec`.
3. **Decide what a merge means here** (carried, 76/0/0): declare unmerged branches the material
   surface and bulk-close, or land a weekly batch. Bundled, unchanged: one workflow file
   (`setup-node` + `verify-receipt.mjs` over `**/*.act.json`) as the first check-run in org
   history; rotate the `mcp.devin.ai` bearer token and untrack `.devin/config.local.json` (19th
   cycle); grant `org.sessions.view` so Card 3 can be confirmed rather than inferred.

*No CI added, no branch merged, no PR closed or reviewed, no automation, schedule or playbook
changed, no Supabase project resumed, no MCP server attached, no doc on `main` modified, no
candidate admitted, no rotation or deletion performed by this session. Node was installed only
under this session's home directory.*

## Candidate records for this brief

Emitted in canon shape (`logline.receipt.v0`, nine flat string slots + AUX, `hashes` + `id`), filled
and checked with the pinned reference verifier (stdout `✓ receipt OK` confirmed). These are
**candidate hashes, not admitted ledger IDs**. Per F37, the evidence-closure record names a process
whose `requires_infra` is undefined; it is register-only and claims no activation.

| Record | file |
|---|---|
| memory-register | `CORPUS/projections/candidate_acts/morning-brief-2026-09-08.memory-register.act.json` |
| evidence-closure | `CORPUS/projections/candidate_acts/morning-brief-2026-09-08.evidence-closure.act.json` |

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across
all four repos; (3) PR review + CI state for DOCS #1–#76; (4) the body of session `f742df85…` to
confirm (not infer) that `auto-ea47f2ec` produced `176853e`; (5) what dispatches the Sunday ~23:0x
lineage (`43ee7fc9…` and nine prior dates); (6) whether 09-08…09-12 are silent apart from the daily
brief; (7) whether the Monday research synthesis lineage has an owner; (8) any access log for the
exposed `mcp.devin.ai` credential. No admission is claimed.
