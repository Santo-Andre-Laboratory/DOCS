# Morning Brief — 2026-08-17 (projection candidate)

Window: **2026-08-16T13:00:00Z → 2026-08-17T13:00:00Z** (24h).

This is a **projection**, not evidence and not truth. It is a rebuildable function of the timeline;
if it diverges from `public.logline_acts`, this document is wrong. **No admission is claimed.** Nothing
outside this branch was changed by the session that produced it.

## Playbook step 2 could not be executed — ledger unreachable (first-hand)

The single ledger is `public.logline_acts` in Supabase project `ipfbjwhnhgbxoynqmfxz`. This session
verified its unreachability itself rather than carrying the claim:

- `getent hosts ipfbjwhnhgbxoynqmfxz.supabase.co` → no result (NXDOMAIN).
- `curl https://ipfbjwhnhgbxoynqmfxz.supabase.co/rest/v1/logline_acts?select=id` → HTTP `000`.
- No MCP server, no `lab` binary and no ledger credential are available to this session.

Therefore **every statement below is derived from git, the GitHub API and the Devin automation API
only** — material, not ledger. In-window Act movement is **unknown, not zero**.

## Verified state (this session, first-hand)

| Item | Result |
|---|---|
| In-window commits (all branches, 4 repos) | **3** — all produced by Lab loops, all in DOCS |
| In-window PRs opened | **3** (#57, #58, #59) |
| DOCS PRs all-time | **59 open / 0 merged / 0 closed**; `reviews` empty on all 59 |
| `main` HEAD | `958b9ec`, unchanged since 2026-06-21 (57 days); 61 remote branches |
| PROJECTIONS / AUTOMATION / ATLAS | `e12f6cb` / `9b16775` / `d3e1e57` — untouched since June |
| CI | `check-runs` on `main` → `total_count 0`; no `.github/workflows` in any repo |
| Ledger | unreachable (above) |
| Candidate Acts produced in-window | **12**, of which **0** pass the pinned reference verifier |
| `Santo-Andre-Laboratory/CORPUS` as a repo | **404** (`gh api` and `git clone`); the corpus is the `CORPUS/` directory inside DOCS |

In-window artifacts:

| When (UTC) | Commit | Artifact |
|---|---|---|
| 08-16 13:07 | `8340afc` | morning brief projection 2026-08-16 (2 candidate Acts) |
| 08-16 23:09 | `cdf5f38` | doc drift audit `DDA-2026-08-16-01` (10 candidate Acts, run folder) |
| 08-17 09:06 | `28febee` | weekly research synthesis (2 candidate Acts, 1 Ghost) |

---

## Card 1 — Blocker, new and mechanical: the Lab's whole event-driven ring is bound to a repository that does not exist

Three of the six automations filter on `repository.full_name == Santo-Andre-Laboratory/CORPUS`:

- `auto-c702967b` **PR Opened → Verification** — last invocation **2026-06-16T04:10:08Z**
- `auto-81f4d931` **CI Failure Investigation** — no invocation reported
- `auto-cb850409` **Release Tag → Evidence Bundle** — no invocation reported

`Santo-Andre-Laboratory/CORPUS` returns **404**; `gh repo list` returns exactly DOCS, PROJECTIONS,
AUTOMATION, ATLAS. The Lab's corpus is a *directory* in DOCS, not a repository. So the PR verification
loop has fired **zero** times against the **59** PRs opened in DOCS since 2026-06-16, which is exactly
what the PR surface shows: `reviews` empty on 59 of 59, `review_comments: 0` on #57, #58 and #59.

This matters beyond bookkeeping. `Lab Verification & Critique` places verification and critique between
execution and any Dan decision, and the doctrine's operating chain is
`run folder → execution trace → verification → critique → daily brief → Dan decision → admission`.
The **verification link of that chain has never executed once** — not because it failed, but because its
trigger addresses a repository name that has never existed in this org. Every "0 admitted" number in
23 previous briefs sits downstream of this one string. The fix is a one-line change per automation
(`CORPUS` → `DOCS`), or creating the repo the loops were designed for; both are configuration changes
with review implications, so they are **routed, not executed** — no automation, trigger or permission
was modified by this session.

## Card 2 — Blocker: the window is not empty, but 12 of 12 candidate Acts produced in it cannot be content-addressed

The four-day silence reported on 08-16 ended: three loops produced artifacts in this window. But the
records they emitted do not satisfy the canon the Lab pins in its own tree. Running the vendored
reference verifier `external/LogLine-Foundation/conformance/tools/verify-receipt.mjs` over every
`*.act.json` committed in the window:

| Producer | Records | Verifier |
|---|---|---|
| morning brief 08-16 (`8340afc`) | 2 | **2 pass** (`✓ receipt OK`) |
| doc drift audit `DDA-2026-08-16-01` (`cdf5f38`) | 10 | **10 fail** — `missing required field "id"` |
| weekly synthesis 08-17 (`28febee`) | 2 | **2 fail** — `missing required field "id"` |

The failing records carry the nine slots plus AUX but omit `receipt_version`,
`json_canonicalization`, `hashes` and `id`. Under `Lab Doctrine` every Act is a `logline.receipt.v0`
with `tuple_hash`, `content_hash` and `jcs-rfc8785`, and under `Lab Formal Foundations` `id ==
content_hash`. A record with no `id` has **no content address**, so it cannot be cited by
`target_content_hash`, cannot be composed, and cannot be admitted — *even if the ledger were restored
this afternoon*. Note what this is not: it is not a claim that the audit's or synthesis's findings are
wrong. Only **form** was checked. Registration is permissive, so these records are legitimately
`registered`; but they are structurally stuck at `pending_completion` and only the brief lineage
currently emits admissible shape.

## Card 3 — Ghost, now demonstrated rather than suspected: the 59-PR backlog makes the loops lie to each other

Both new commits are parented directly on `958b9ec` — `main` is still a **single-commit** branch from
2026-06-21, and nothing has ever merged. Consequence, observed in this window: the 08-17 synthesis
asserts

> "No `runs/YYYY-MM-DD/...` run folders exist anywhere in the repo, so the Run Folder Standard has no
> instances to verify."

Ten hours earlier, on a sibling branch, the audit loop created
`runs/2026-08-16/doc-drift-audit/DDA-2026-08-16-01/`. Across all branches there are **five** such run
folders (`2026-06-22`, `2026-06-23`, `2026-06-24`, `2026-07-26`, `2026-08-16`). The statement is false
against the remote and true against the only tree its author could see. This is not carelessness; it is
the structural outcome of 59 unmerged PRs: each loop's "the repo" means `main`, i.e. June 21. The Lab
has a research front for exactly this failure mode (`projection-lies-and-rebuild-tests`, lane C, M08) —
this window produced a free instance of it in production.

The **Ghost that remains**, and that this brief cannot close: which run-folder convention is intended.
Two live conventions exist, five folders each — `CORPUS/audit/runs/<date>_doc_drift_audit/` with
F-numbering (07-19 → 08-10) and `runs/<date>/<program>/<task-id>/` (06-22 → 08-16). The
`Lab Run Folder Standard` specifies the **second**, which means the 08-16 audit *corrected* itself
toward canon and the 08-16 brief's recommendation to canonise the first was pointing away from the
standard. Whether the switch was a deliberate correction or accidental drift is **unknown, not
decided** — the discriminating evidence is the producing session's transcript, and `org.sessions.view`
is `403`. (The 08-16 run folder is also only partially conformant: `README.md`, `input/`, `output/`,
`logs/`, `candidate_acts/`, `admission/` exist; `trace/trace.logline.jsonl`, `artifacts/`,
`experiment_card.act.json`, `agent_assignment.act.json` and `sandbox_provision.act.json` do not.)

---

## Carried state (unchanged this cycle, verified where possible)

- **Credential on public `main`, 57 days.** `.devin/config.local.json` is still tracked on `main`,
  blob `fafe705`, byte-identical for a **tenth** consecutive brief; DOCS visibility is `public`;
  `.gitignore` contains no `.devin` entry. The token addresses `mcp.devin.ai` — the control plane that
  runs these loops. *No value was printed, copied, rotated or deleted by this session.*
- **No CI anywhere.** Zero check-runs, zero workflows, in all four repos.
- **Cadence.** 26 brief artifacts exist (2026-06-22 → 2026-08-16). Weekday coverage over the series:
  Sun 6, Mon 7, Tue 6, Wed 3, Thu 3, **Fri 0, Sat 0**, against `FREQ=DAILY;BYHOUR=13`. Fri/Sat absence
  is unbroken. Still not discriminable: non-fire vs. fire-with-no-artifact — only the last invocation is
  exposed and `org.sessions.view` → **403**, `org.schedules.manage` → **403**.
- **Unattributed producers.** The 08-16 audit (23:09Z) and the 08-17 synthesis (09:06Z) match no
  automation in this org: the weekly audit (`auto-ea47f2ec`, `BYDAY=MO;BYHOUR=17`) last fired
  2026-08-10T17:00:43Z, and no automation has a 09:00 or 23:00 trigger. A production surface the loops
  cannot enumerate keeps writing to the corpus.
- **Lab Pulse still invisible.** `auto-8b82c1aa` reports `succeeded` at 2026-08-17T12:00:10Z and its
  prompt still clones `lab-bootstrap`; it has produced no observable artifact in any repo.

## Decisions for Dan (≤3, routed — none executed here)

1. **Rebind the three event-driven automations from `Santo-Andre-Laboratory/CORPUS` to
   `Santo-Andre-Laboratory/DOCS`** (or create the `CORPUS` repo they were written for). This is the
   single highest-leverage change available: it is one string per automation and it restores the
   verification/critique link that has been absent for 62 days and 59 PRs.
   *No automation, trigger, permission or MCP configuration was changed by this session.*
2. **Rotate the `mcp.devin.ai` bearer token and untrack `.devin/config.local.json`** (`.gitignore` +
   `git rm --cached`; history rewrite is separate and optional). Tenth cycle, 57 days, public repo,
   control-plane scope. Rotation is the only step that ends the exposure.
   *No rotation, deletion or `.gitignore` change was performed by this session.*
3. **Fix shape and destination before adding more producers.** Concretely: (a) make
   `verify-receipt.mjs` over `**/*.act.json` the org's first CI check, so a record without `id` cannot
   be committed — 12 of 12 records this window would have been caught; (b) declare
   `runs/YYYY-MM-DD/<program>/<task-id>/` canonical (it is what the Run Folder Standard already says)
   and retire the `CORPUS/audit/runs/` variant, superseding the 08-16 brief's opposite recommendation;
   (c) merge or close the 59-PR backlog so loops stop reasoning about a June `main`; and (d) either
   restore `ipfbjwhnhgbxoynqmfxz` with read-scoped access wired into the loops, or declare the ledger
   **intentionally cold** — ~24 cycles of silent degradation to git-only is the one answer that is not
   legitimate. *No CI added, no branch merged, no PR closed, no Supabase project restored.*

## Candidate records for this brief

Emitted in canon shape (`logline.receipt.v0`, nine flat slots + AUX, `hashes` + `id`), filled and
checked with the pinned reference verifier. These are **candidate hashes, not admitted ledger IDs**.

| Record | file |
|---|---|
| memory-register | `CORPUS/projections/candidate_acts/morning-brief-2026-08-17.memory-register.act.json` |
| evidence-closure | `CORPUS/projections/candidate_acts/morning-brief-2026-08-17.evidence-closure.act.json` |

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all
four repos; (3) PR review + CI state for DOCS #1–#59; (4) the **full invocation history** of
`auto-0ab89ae8…` for 2026-08-14/15 and of `auto-ea47f2ec…`, plus per-session transcripts for the
sessions that produced `cdf5f38` and `28febee` — the evidence that would attribute the unlisted
producers and close the run-folder-convention Ghost; (5) any access log for the exposed `mcp.devin.ai`
credential. No admission is claimed.
