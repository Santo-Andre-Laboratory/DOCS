# Morning Brief — 2026-09-14 (projection candidate)

Window: **2026-09-13T13:00:00Z → 2026-09-14T13:00:00Z** (24h).

This is a **projection**, not evidence and not truth. It is a rebuildable function of the timeline;
if it diverges from `public.logline_acts`, this document is wrong. **No admission is claimed.**
Nothing outside this branch (plus one file in the shared automation scratchpad) was changed by the
session that produced it.

Produced under playbook `!lab_morning_brief` with skills `lab-read-first` and `lab-critic`
(read from `CORPUS/.agents/skills/` in the DOCS clone; the `CORPUS` repo itself is still 404).

## Playbook step 2 not executable from this session — ledger not measured by this brief

The single ledger is `public.logline_acts` in Supabase project `ipfbjwhnhgbxoynqmfxz`.

- `getent hosts ipfbjwhnhgbxoynqmfxz.supabase.co` → no result (exit 2);
  `curl …/rest/v1/logline_acts?select=id` → HTTP `000`. All six automations still carry
  `MCP servers: (none)`.
- **One other producer did measure it in this window**: the Sunday doc-drift audit
  (session `6b9a75f1…`) recorded `supabase.get_project(ipfbjwhnhgbxoynqmfxz) -> status INACTIVE
  @2026-09-13T23:05Z` in its evidence-closure candidate. That is the first fresh ledger reading
  since the 09-06 audit, and it says the same thing: **INACTIVE**.

In-window **Act** movement is therefore **zero by construction if the ledger is INACTIVE, otherwise
unknown** — this brief did not read a row. Everything below derives from git, the GitHub API and
the Devin automation API — material, not ledger.

## Verified state (this session, first-hand unless attributed)

| Item | Result |
|---|---|
| In-window commits (all branches, 4 repos) | **2**, both DOCS, both by Devin: `9dff752` 13:05Z (brief 09-13, PR #78) and `ed8815d` 23:08Z (doc drift audit, PR #79) |
| In-window PRs opened / reviews / comments | **2 / 0 / 0** (`issues/comments?since=2026-09-13T13:00Z` → 0; `pulls/78,79/reviews` → 0) |
| In-window run folders | **1**: `runs/2026-09-13/doc-audit/lab-doc-drift-audit-001/` (14 files, on PR #79 only) |
| Pinned verifier over PR #79's 10 candidates | **10 / 10** `✓ receipt OK`; PR #78's 2 candidates **2 / 2** (Node 22 fetched into session home; system `node` absent, fifth consecutive cycle) |
| DOCS PRs all-time | **79 open / 0 merged / 0 closed** |
| `main` HEAD | `958b9ec`, unchanged since 2026-06-21 (**85 days**), one commit; **81** remote heads; repo **public**; `pushed_at` 2026-09-13T23:08:06Z |
| PROJECTIONS / AUTOMATION / ATLAS | `e12f6cb` / `9b16775` / `d3e1e57` — untouched since June |
| CI | `check-runs` on `ed8815d` → **0**; **0** Actions workflows; `repos/…/CORPUS` → **404**; `lab-bootstrap` clone through the git proxy → **not found** (Lab Pulse's prompt says "Clone lab-bootstrap") |
| `.devin/config.local.json` on `main` | still tracked, blob `fafe705` **byte-identical, twenty-first consecutive brief** |
| Morning Brief automation | `auto-0ab89ae8`, last invocation **2026-09-14T13:01:15Z succeeded** (this session), MCP none |
| Weekly audit automation | `auto-ea47f2ec`, last invocation **2026-09-07T17:00:20Z**, prompt still names `!lab_doc_audit`; due **today 17:00Z** |
| Lab Pulse | `auto-8b82c1aa`, last invocation **2026-09-14T12:00:13Z succeeded**, prompt targets `!war_room` + `lab-bootstrap`; still **0** artifacts ever in git |
| Session visibility | `devin_session_search` → **403** `org.sessions.view`; `devin_session_interact get devin-6b9a75f1…` → **403 Unauthorized** |
| Brief artifacts | git: **38** morning-brief branches; shared scratchpad: **33** files; both now end at 09-13 |

---

## Card 1 — Movement: the Sunday audit lineage fired and left a real run folder

Last cycle's first testable event was "whether the Sunday ~23:0x lineage fires on 09-13". **It did**:
`ed8815d` at 23:08:05Z, PR #79, session `6b9a75f1…`. It is the eleventh occurrence of that lineage
and the first since 08-30 to ship a full run folder (`runs/2026-09-13/doc-audit/lab-doc-drift-audit-001/`:
README, 9 `memory-register` candidates, 1 `evidence-closure` in `pending_completion`,
`logs/commands.md`, `output/findings_index.json`, `tools/gen_candidates.py`). All 10 candidates
re-verify clean under the pinned verifier from this session.

Content of the audit (attributed to PR #79, not re-verified line-by-line here): DRIFT-001…009,
three `high` — deprecated `activate.devin_session.v1` still listed as "Runnable Now"
(`CURRENT_RUNNABLE_PROCESSES.md:17`), gold examples still route through it, and the "Runnable Now"
infra claims contradicted by the INACTIVE ledger. It also names `Santo-Andre-Laboratory/Meu-Lab` as
an unresolvable automation target (DRIFT-007) — consistent with this brief's `CORPUS` 404.

Its `evidence-closure` is honestly `pending_completion` for three stated reasons: `who` is a Devin
session, not an authenticated principal; `evidence_store` unreachable; no human confirmation. That
is the correct state and it is the same wall this brief hits (F37).

Second movement: the 09-13 morning brief itself landed (PR #78), closing the 09-09…09-12 hole in the
artifact trail going forward — but not explaining it (Card 3).

## Card 2 — Blocker: 79 open / 0 merged; the audit's findings can only be acted on by a human

- **79 open / 0 merged / 0 reviewed**, `main` at one commit for **85 days**. PRs #78 and #79 joined
  the queue with no reaction. The audit's next action #2 ("human review of DRIFT-001/002/009") is
  routed to the same queue that has never produced a review.
- **0 check-runs, 0 workflows.** 12 candidate receipts verified this cycle only because this session
  fetched Node again.
- **F37 still open**: `activate.evidence_closure.v1` requires `evidence_store`, defined only in its
  own contract; PR #79's closure and this brief's closure are both register-only by construction.
- **Credential on public `main`**: `.devin/config.local.json`, blob `fafe705`, **21st consecutive
  brief**. *No value was printed, copied, rotated or deleted by this session.*
- **Control-plane addressing**: three GitHub-event automations target the 404 `CORPUS` repo;
  `auto-ea47f2ec` still calls `!lab_doc_audit` and fires **today 17:00Z**; Lab Pulse's prompt
  clones `lab-bootstrap`, which the git proxy reports as not found — and Lab Pulse has reported
  "succeeded" every 6h with zero artifacts ever.

## Card 3 — Ghosts: an audit that reached Supabase from a session no automation owns

1. **Who dispatches the Sunday audit?** Session `6b9a75f1…` read Supabase project status
   (`INACTIVE @23:05Z`) — so it had a Supabase MCP or credential. None of the six listed automations
   has any MCP server, and the weekly audit automation fires Mondays 17:00Z, not Sundays 23:0x. The
   session is 403 to this identity. Not asserted as "someone ran it by hand"; not asserted as "a
   hidden automation". Unknown.
2. **Daily brief 09-09…09-12** — still four expected artifacts, zero present, cause still not
   measurable (API exposes only the last invocation; sessions 403). The lineage resumed on 09-13
   and 09-14; the hole remains unexplained.
3. **Monday 09:0x weekly research synthesis** — absent for the third consecutive Monday (last
   08-31): no commit anywhere between 23:08Z and 13:00Z today.
4. **Lab Pulse "succeeded" × ~4/day vs. 0 artifacts** and a clone target that does not resolve —
   whether it succeeds at nothing or fails silently is unknown.

Carried Ghost: **two memory surfaces, neither canonical** — git **38** brief branches, scratchpad
**33** files; DRIFT-006/007 may resolve outside this repo (the audit says so too).

---

## Carried state (verified where possible)

- **Credential on public `main`, 85 days, 21st brief.** Still tracked.
- **Ledger INACTIVE per the 09-13 audit; not reachable from this brief.**
- **`lab` CLI still absent** (the audit repeats it); DA-06 ghost unchanged.
- **Five audit lineages / ID schemes** now: F-, DA-, DRIFT-AUDIT-001 (08-30), DRIFT-001…009
  (09-13, run folder), plus the 09-07 weekly audit branch (0 run files). Unreconciled.

## Decisions for Dan (≤3, routed — none executed here)

1. **Act on PR #79 or say it will not be acted on.** It is the first complete run folder in two
   weeks and its three `high` findings are one-file fixes (`CURRENT_RUNNABLE_PROCESSES.md`, two
   examples). Either review/merge it — the first merge in org history — or state that unmerged
   branches are the material surface, so the next audit does not re-discover the same nine drifts.
2. **Name the owner of the Sunday 23:0x audit and of Lab Pulse.** Both report "succeeded"; one
   reaches Supabase with credentials no listed automation has, the other clones a repo that does
   not resolve. Granting `org.sessions.view` to the automation identity turns both Ghosts (and the
   09-09…09-12 hole) into facts in one step.
3. **Rotate the `mcp.devin.ai` bearer token and untrack `.devin/config.local.json`** (21st cycle,
   F34 critical / DA-09 high). Bundled, unchanged: resume Supabase `ipfbjwhnhgbxoynqmfxz` or
   declare the ledger intentionally cold; define `evidence_store` (or move `evidence_closure` to
   infra-dependent) so PR #79's closure and this brief's can leave `pending_completion` /
   register-only honestly.

*No CI added, no branch merged, no PR closed or reviewed, no automation, schedule or playbook
changed, no Supabase project resumed, no MCP server attached, no doc on `main` modified, no
candidate admitted, no rotation or deletion performed by this session. Node was installed only
under this session's home directory.*

## Candidate records for this brief

Emitted in canon shape (`logline.receipt.v0`, nine flat string slots + AUX, `hashes` + `id`), filled
and checked with the pinned reference verifier (stdout `✓ receipt OK`). These are **candidate hashes,
not admitted ledger IDs**. Per F37, the evidence-closure record names a process whose
`requires_infra` is unreachable; it is register-only and claims no activation.

| Record | file |
|---|---|
| memory-register | `CORPUS/projections/candidate_acts/morning-brief-2026-09-14.memory-register.act.json` |
| evidence-closure | `CORPUS/projections/candidate_acts/morning-brief-2026-09-14.evidence-closure.act.json` |

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows (or the project's status
if INACTIVE); (2) git history across all four repos; (3) PR review + CI state for DOCS #1–#79;
(4) the dispatcher and credentials of session `6b9a75f1dd6b4ddbab0ff03dd10fe089`; (5) invocation
history of `auto-0ab89ae8` for 09-09…09-12 and of `auto-8b82c1aa` (what each "succeeded" run
produced); (6) whether `auto-ea47f2ec` fires at 17:00Z today and what `!lab_doc_audit` resolves to;
(7) any access log for the exposed `mcp.devin.ai` credential. No admission is claimed.
