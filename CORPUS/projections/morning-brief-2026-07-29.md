# Lab Morning Brief — 2026-07-29 13:00 UTC

```yaml
record: memory-register
process_class: content
kind: memory
status: candidate-only
admission: not-claimed
projection_window:
  start: 2026-07-28T13:00:00Z
  end: 2026-07-29T13:00:00Z
owner_for_decisions: Dan
produced_by: devin-session:devin-26e62e8a35054fe1b94a46e779e578e7
skill: lab-read-first
playbook: lab-morning-brief
rebuildable: yes
```

> This brief is a **projection candidate**, not truth, evidence closure, or an admitted Act.
> No merge, publication, notification, admission, or other external consequence was created.
> The `logline_acts` ledger was **not** queried from this session. No admission is claimed.

## What changed vs the prior cycle

- **The automation layer became observable for the first time in this brief series.** Previous briefs
  recorded "the schedule's own configuration and fire log are unreadable here" and preserved a Ghost
  for the double audit fire. This session could read it: **6 enabled automations**, all created by
  `danvoulez` on 2026-06-13/16, with per-automation trigger rules, ACU caps, invocation limits and
  **last-invocation timestamps**. That changes several carried claims from unknown to evidenced.
- **Three of the six automations are wired to a repository that does not exist.** `CORPUS — PR Opened
  → Verification`, `CORPUS — CI Failure Investigation` and `CORPUS — Release Tag → Evidence Bundle`
  all filter `repository.full_name == "Santo-Andre-Laboratory/CORPUS"`. The org exposes only ATLAS,
  AUTOMATION, DOCS, PROJECTIONS; a clone of standalone `CORPUS` fails ("not found"). They are enabled
  and can never fire on real Lab activity. This is the **platform-side confirmation** of the
  repeatedly-registered "invented wiring / automations pointing at a nonexistent repo" drift finding,
  and it explains a fact this brief also measured: **0 reviews on every one of DOCS PRs #1–#39**.
- **The audit double-fire Ghost narrowed (not closed).** The weekly automation's rule is
  `FREQ=WEEKLY;BYDAY=MO;BYHOUR=17`, capped at **1 invocation per 604800s**, and its last invocation was
  **2026-07-27T17:00:17Z (succeeded)** — matching commit `17d440a` at 17:04Z. So the 07-27 run *is* the
  scheduled weekly fire, and **DA-001 (07-26T23:00Z) did not come from that automation**. Which surface
  produced DA-001 is still unknown: session listing returned **403 (`org.sessions.view`)**.
- **A fourth automation is firing invisibly.** `Santo André — Lab Pulse (every 6h)` is enabled,
  `FREQ=HOURLY;INTERVAL=6`, up to 4 invocations/day at ≤5 ACU, last invocation **2026-07-29T12:00:33Z
  (succeeded)** — inside this window. Its prompt tells the session to clone **`lab-bootstrap`** and run
  `loglinecanon` under a `!war_room` playbook. `lab-bootstrap` **does not exist** in the org, and no
  Lab Pulse artifact exists in any repo. Up to ~28 "succeeded" invocations/week leave **zero evidence**.
- **DA-001 was re-verified this cycle and it carries no hashes at all.** Prior cycle verified only the
  07-27 folder. `grep -rl 'content_hash|tuple_hash|json_canonicalization'` over
  `runs/2026-07-26/doc-drift-audit/DA-001/` returns **0 files** of 12. Per Lab Doctrine every Act needs
  `tuple_hash`, `content_hash` and `json_canonicalization: jcs-rfc8785`, so DA-001's 10 candidate Acts
  are **unverifiable and not ledger-shaped** — while the 07-27 run (which verified byte-identical last
  cycle) uses the **wrong folder convention**. The two lineages are **complementary, not redundant**.
- **Quiet cycle otherwise:** 1 commit, 1 PR (yesterday's brief), backlog **38 → 39** open, still
  **0 merged / 0 closed all-time**, `main` still `958b9ec` (06-21) — **~38 days with 0 admissions**.

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `DOCS/00_STRUCTURE.md` + `DOCS/11_VISION.md`. Canon separations intact: registration permissive / activation contractual, projection ≠ authority, unknown ≠ false, Ghost preserved not coerced, 1–3 cards per cycle. | `00_STRUCTURE.md` is itself a standing drift finding (still opens as "Meu-Lab", still claims 309 files). |
| `lab-read-first` | Read from `DOCS/CORPUS/.agents/skills/lab-read-first/SKILL.md`; procedure followed (inspect state, smallest useful work, evidence + unknowns, candidate only). | — |
| `public.logline_acts` | **Not queried.** `which lab` → empty; no Supabase/ledger credentials in env. The paused state of `ipfbjwhnhgbxoynqmfxz` is **carried, not re-verified**, for the 3rd consecutive cycle. | In-window Act-level movement is **unknown**, not empty. |
| Git activity | Fresh clones of DOCS / PROJECTIONS / AUTOMATION / ATLAS; `git log --all --since=2026-07-28T13:00Z`. **1 in-window commit:** `decc1fc` (07-28T13:05:05Z, brief 07-28, 3 files, +354/−0). Tips unchanged: DOCS `958b9ec`, PROJECTIONS `e12f6cb`, AUTOMATION `9b16775`, ATLAS `d3e1e57`. | Authoritative for git; says nothing about the ledger. |
| Pull requests | DOCS **39 open**, **0 merged / 0 closed all-time**; #39 (brief 07-28) is the only in-window PR: `mergeable_state: clean`, +354/−0, 1 comment (the Devin bot's own boilerplate), **0 review comments**. PROJECTIONS / ATLAS 0 open; AUTOMATION 0 open / 1 merged (06-21). **`gh api .../pulls/N/reviews` for N=1..39 → 0 for every PR.** | Non-merge = deferral **or** stuck Gate; git cannot distinguish. |
| Human touch | Commit authorship all-time: 25 "Devin AI", 8 "unknown", 6 "Devin", **1 `danvoulez`**. No human review, comment or merge anywhere. | Absence of recorded human action ≠ absence of human decision (Dan may have decided off-ledger). |
| CI | No `.github/workflows` in any of the 4 repos; commit status for `decc1fc` is `pending` with **0 statuses**. | No CI to report — **absent**, not green. |
| Automations | `devin_automation_manage list/get`: **6 enabled**, all by `danvoulez`. In-window fires evidenced: Morning Brief 07-29T13:00:50Z, Lab Pulse 07-29T12:00:33Z (both "succeeded"). Weekly audit last fired 07-27T17:00:17Z. `PR Opened → Verification` last fired **2026-06-16T04:10:08Z**, the day it was created — never since. | "succeeded" is a **platform** outcome (session ran), not a Lab outcome. Only *last* invocation is exposed, so earlier in-window fires are inferred from the rule, not observed. All 6 automations have **no MCP servers**, so triggered sessions get no MCP tools. |
| Schedules API | `devin_schedule_manage list` → **403, missing `org.schedules.manage`**; `devin_session_search` → **403, missing `org.sessions.view`**. | Per-invocation logs and session outputs remain unreadable; this brief cannot say what Lab Pulse sessions actually did. |
| Run folders | **None new in-window.** Full inventory across all branches: `CORPUS/audit/runs/2026-07-19|20|27_doc_drift_audit`, `runs/2026-06-22|23|24/pre-ghost-immune-recognition/`, `runs/2026-07-26/doc-drift-audit/DA-001`. DA-001 re-inspected: `README.md`, `output/findings.json` (9 findings — 4 high, 4 medium, 1 low; F07 ghost; 3 declared unknowns), `candidate_acts/` (9 memory-register + 1 evidence-closure). **No hashes, no manifest, no `logs/`, no `trace/`, no `admission/`.** | Artifact existence verified; **no admission** performed or attempted. |
| Prior briefs | `~/scratchpad/lab_morning_briefs/` holds 07-12..07-15, 07-19..07-23, 07-26..07-28; **cadence held**. | A missing file evidences a missing artifact, not necessarily a missing fire. |

## Cycle cards

### Card 1 — Blocker: half the automation fleet is aimed at repositories that do not exist

Three enabled GitHub-triggered automations filter on `Santo-Andre-Laboratory/CORPUS` and one scheduled
automation (Lab Pulse, 4×/day) instructs its session to clone `lab-bootstrap`. Neither repository
exists; the org exposes ATLAS, AUTOMATION, DOCS, PROJECTIONS. Consequences now measured rather than
suspected: `PR Opened → Verification` has not fired since **2026-06-16**, and **all 39 DOCS PRs carry
0 reviews** — the verification loop the Lab believes it has was never connected to the repo where the
work lands. Cheap fix (repoint `repository.full_name` to `DOCS`, or disable), high value: it is the
difference between a critic loop and the appearance of one.

### Card 2 — Risk / fake green: Lab Pulse reports "succeeded" while producing no evidence

Lab Pulse fired at **07-29T12:00:33Z** inside this window and is capped at 4 fires/day, ≤5 ACU each.
Its prompt asks for a clone that cannot succeed, and no pulse artifact, record or candidate Act exists
in any repo or run folder. So the platform's "succeeded" and the Lab's "health status" have decoupled:
a green invocation history over ~6 weeks with zero registered output. Per *No Fake Green*, this must be
read as **no evidence**, not as a healthy Lab. It cannot be diagnosed further from here — session
listing is 403 — so the spend is real and the result is unobservable.

### Card 3 — Ghost/decision: the two audit lineages are complementary, so "pick one" is the wrong fix

Verified this cycle: DA-001 (07-26, F01–F09) sits at the **standard** path with `candidate_acts/` and a
machine-readable `output/findings.json`, but **0 of its 12 files carry `content_hash`, `tuple_hash` or
`json_canonicalization`** — by doctrine its Acts cannot be admitted or even verified. The 07-27 run
(F1–F8) has a `manifest.json`, a deterministic generator, a command log and per-record hashes that
reproduced byte-identically, but lives at a **nonstandard** path with `records/` instead of
`candidate_acts/`. Each holds exactly what the other lacks. The double-fire question narrowed — the
weekly automation fired **once**, on 07-27 — but the origin of DA-001 stays a **Ghost** (session list
403). Unknown ≠ false.

`if_doubt`: rebuild this projection from `logline_acts`, git history, PR review/CI state, run-folder
hashes, and per-invocation automation logs once ledger and session-view access exist.

## Movement

- **1 in-window commit / 1 new PR:** `decc1fc` (07-28T13:05:05Z) → PR **#39**, morning brief 07-28,
  3 files, +354/−0, `mergeable_state: clean`, 0 review comments.
- **Backlog 38 → 39** open PRs; **0 merged, 0 closed** all-time; `main` unchanged at `958b9ec` (06-21).
- **No new run folders**, no new findings, no new audit or synthesis — none was due (weekly audit rule
  is Monday 17:00Z; today is Wednesday).
- **Automation fires evidenced in-window:** Morning Brief 07-29T13:00:50Z, Lab Pulse 07-29T12:00:33Z.
- **New evidence produced by this session (no docs changed):** full automation inventory with trigger
  rules and last-fire times; PR review count for #1–#39 (all zero); non-existence of standalone
  `CORPUS` and of `lab-bootstrap`; DA-001 hash audit (0/12 files hashed) and its findings/unknowns.
- No commits in PROJECTIONS, AUTOMATION or ATLAS in-window.

## Blockers

1. **Automations aimed at non-existent repos.** 3 GitHub triggers on `Santo-Andre-Laboratory/CORPUS`
   + Lab Pulse cloning `lab-bootstrap`. No verification, CI-investigation or release-evidence loop can
   ever fire on the repos the Lab actually uses.
2. **Ledger unavailable / unverified (3rd cycle carried).** No `lab` CLI, no credentials; the paused
   state of `ipfbjwhnhgbxoynqmfxz` remains unconfirmed. Without it: no registration, no admission, no
   evidence closure, no ledger-based brief.
3. **39 open PRs, 0 admitted (~38 days), 0 reviews ever.** `main` frozen since the initial commit; no
   recorded Gate/backlog policy.
4. **Both audit lineages are individually non-conformant:** DA-001 carries no hashes (cannot be
   admitted); the 07-20/07-27 line uses a non-standard folder layout. Neither has `trace/`, scorecard,
   verifier or critic output, or `admission/`.
5. **Confirmed high-severity doc drift still unremediated** in both lineages (deprecated
   `devin_session` listed runnable, `lab_log` vs `logline_acts` contradiction, invented MCP wiring,
   ACP tagged `[built]`).
6. **No CI in any repo**, so no independent check can gate any of the above.
7. **Platform read access is partial:** `org.schedules.manage` and `org.sessions.view` both 403, so
   per-fire logs and session outputs are unreadable from a brief session.

## Risks / ghosts

1. **Ghost `ghost.da-001-origin.2026-07-26`** (supersedes `ghost.audit-double-fire`) — the weekly
   automation demonstrably fired once (07-27T17:00:17Z, cap 1/week), so DA-001 came from another
   surface: a hand-run, the Lab Pulse, or an unlisted session. Not coerced into "bug" or "intent".
2. **Ghost `ghost.lab-pulse-invisible-work.2026-06→07`** — ~28 "succeeded" invocations/week with no
   observable artifact. Whether they did useful work, failed silently, or no-oped is **unknown**.
3. **Ghost `ghost.ledger-window-unreadable.2026-07-29`** — in-window Act movement is unknown, not zero.
4. **Ghost: DA-001 F07 (high) stands**, as do its 3 declared unknowns (Devin platform state 403,
   `public.lab_log` existence, real `lab` CLI state). Absence ≠ deletion receipt.
5. **Fake green, two ways.** Absent CI is not passing CI; and "automation succeeded" is not "the Lab
   is healthy" — this cycle shows a green invocation history sitting on an impossible clone.
6. **Decision-loop fatigue.** Ledger access and Gate policy have now recurred across the whole brief
   series with no recorded decision. If Dan already decided, that intent is recorded nowhere observable.
7. **Briefs citing briefs.** Several carried claims (ledger paused, "first run folder") originated in
   projections, not evidence. Two were narrowed or corrected only when re-checked directly.
8. **Candidate misuse.** This file must not become a hidden source of truth or be read as admission.

## Decisions for Dan (≤3)

1. **Repoint or disable the four mis-targeted automations.** Change
   `repository.full_name` from `Santo-Andre-Laboratory/CORPUS` to `Santo-Andre-Laboratory/DOCS` (or
   disable) on `PR Opened → Verification`, `CI Failure Investigation` and `Release Tag → Evidence
   Bundle`; fix or pause `Lab Pulse` (clones non-existent `lab-bootstrap`). This is the cheapest act
   with the largest effect: it is why 39 PRs have 0 reviews. Note the automations also have **no MCP
   servers** attached, so their sessions run without MCP tools. *No change was made by this session.*
2. **Resume (or formally retire) ledger Supabase project `ipfbjwhnhgbxoynqmfxz` and give sessions a
   read path** — carried, still the highest-leverage structural act: while unavailable, every loop
   terminates in a repo-side candidate and no brief can be ledger-based. If the pause is intentional,
   record that so briefs stop reporting it as a blocker. Granting `org.sessions.view` would also close
   the DA-001-origin and Lab-Pulse Ghosts.
3. **Set a Gate/backlog policy for the 39 open PRs, and merge the two audit conventions into one**:
   standard path `runs/<date>/<program>/<task-id>/` + `candidate_acts/` (from DA-001) **plus**
   `manifest.json` with per-record hashes and a deterministic generator (from the 07-27 run). Confirm
   whether candidates are admitted, kept register-only by design, or triaged — the confirmed cheap
   high-severity doc fixes are waiting on this alone.

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all
repos; (3) PR review + CI state for DOCS #1–#39; (4) run-folder artifact existence, hash presence and
idempotency for `runs/2026-07-26/doc-drift-audit/DA-001` and
`CORPUS/audit/runs/2026-07-27_doc_drift_audit`; (5) per-invocation automation logs and session outputs
for `auto-8b82c1aa…` (Lab Pulse) and `auto-c702967b…` (PR verification), which required permissions
this session did not have. No admission is claimed.
