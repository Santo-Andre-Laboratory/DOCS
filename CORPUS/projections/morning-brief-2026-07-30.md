# Lab Morning Brief — 2026-07-30 13:00 UTC

```yaml
record: memory-register
process_class: content
kind: memory
status: candidate-only
admission: not-claimed
projection_window:
  start: 2026-07-29T13:00:00Z
  end: 2026-07-30T13:00:00Z
owner_for_decisions: Dan
produced_by: devin-session:devin-5271e0b9c550456190734f2d9a873ec2
skill: lab-read-first
playbook: lab-morning-brief
rebuildable: yes
```

> This brief is a **projection candidate**, not truth, evidence closure, or an admitted Act.
> No merge, publication, notification, admission, or other external consequence was created.
> `public.logline_acts` was **not** queried from this session. No admission is claimed.

## What changed vs the prior cycle

- **Quietest cycle in the series.** Exactly **1 in-window commit** (`01a4b94`, 07-29T13:07:19Z — the
  07-29 brief) and **1 in-window PR** (**#40**). No audit, synthesis, war room or run folder was due
  or produced. `main` is still `958b9ec` (06-21): **~39 days, 0 admissions.**
- **Backlog composition measured for the first time.** Of the **40 open** DOCS PRs: **16 morning
  briefs, 11 audits, 5 syntheses, 3 war rooms, 5 other** — i.e. **~88% of the open backlog is the
  Lab's own observation output**. The Lab is producing observations ~1 per day and admitting **0**.
  That reframes the backlog: it is not unreviewed feature work, it is an unread mirror.
- **Every platform-side finding from last cycle re-verified unchanged, not carried:** 6 enabled
  automations, all by `danvoulez`; three still filter `repository.full_name ==
  "Santo-Andre-Laboratory/CORPUS"` (a repo whose clone still fails "not found"); `PR Opened →
  Verification` **still last fired 2026-06-16T04:10:08Z**; `Lab Pulse` fired **in-window at
  2026-07-30T12:00:37Z ("succeeded")** while still instructing its session to clone the
  non-existent `lab-bootstrap`; all 6 automations still have **no MCP servers**.
- **Reviews re-counted: PRs #30–#40 → 0 reviews each**, including the brand-new #40. 40 PRs,
  0 reviews, all-time.
- **Doc drift confirmed live on `main` again (fresh grep, not carried):** `00_STRUCTURE.md` still
  opens as "Meu-Lab — Estrutura Geral / 309 arquivos úteis"; `13_DEVIN_WEB_LAB_INTEGRATION.md`
  still declares `public.lab_log` the "single ledger" at lines 10/16/21/62 and then contradicts
  itself at line 66 ("`lab_log` is now deprecated"). F1/F8-class findings are **unremediated**.
- **Ledger and session-view access unchanged:** no `lab`/`supabase`/`psql` binary, no ledger
  credentials in env; `devin_session_search` → **403 `org.sessions.view`**. The DA-001-origin and
  Lab-Pulse Ghosts therefore **cannot** be closed this cycle either.

## Source status

| Surface | Observation | Evidentiary limit |
|---|---|---|
| Structure & vision | Read `DOCS/00_STRUCTURE.md` + `DOCS/11_VISION.md`. Canon separations intact: registration permissive / activation contractual, projection ≠ authority, unknown ≠ false, Ghost preserved not coerced, attention field bounded to 1–3 cards. | `00_STRUCTURE.md` is itself a standing drift finding (still "Meu-Lab", still "309 arquivos"). |
| `lab-read-first` | Read from `DOCS/CORPUS/.agents/skills/lab-read-first/SKILL.md`; procedure followed (inspect state → smallest useful work → evidence + unknowns → candidate only, no admission). | — |
| `public.logline_acts` | **Not queried.** `which lab supabase psql` → all empty; no ledger credentials in env. Paused state of project `ipfbjwhnhgbxoynqmfxz` **carried, not re-verified** (4th consecutive cycle). | In-window Act-level movement is **unknown**, not empty. |
| Git activity | Fresh clones of DOCS / PROJECTIONS / AUTOMATION / ATLAS; standalone `CORPUS` clone **fails ("not found")**. `git log --all --since=2026-07-29T13:00Z`: **1 commit**, `01a4b94` (07-29T13:07:19Z, brief 07-29). Tips: DOCS `958b9ec` (06-21), PROJECTIONS `e12f6cb` (06-22), AUTOMATION `9b16775` (06-21), ATLAS `d3e1e57` (06-17). 41 commits all-time on DOCS across all branches. | Authoritative for git; silent about the ledger. |
| Pull requests | DOCS **40 open, 0 merged, 0 closed all-time**; #40 (brief 07-29) is the only in-window PR. Composition: 16 briefs / 11 audits / 5 syntheses / 3 war rooms / 5 other; oldest open 06-21T23:09Z. `pulls/N/reviews` for N=30..40 → **0 each**. PROJECTIONS 0, ATLAS 0, AUTOMATION 0 open / 1 merged (06-21). | Non-merge = deliberate deferral **or** stuck activation boundary; git cannot distinguish. |
| CI | **No `.github/workflows` in any of the 4 repos.** Commit status for `01a4b94`: `state=pending`, `total_count=0`. | No CI to report — **absent**, not green. |
| Automations | `devin_automation_manage list/get`: 6 enabled, all `danvoulez`. In-window fire evidenced: **Lab Pulse 2026-07-30T12:00:37Z (succeeded)**, cap 4/day ≤5 ACU. Weekly audit rule `FREQ=WEEKLY;BYDAY=MO;BYHOUR=17` → next due **Mon 2026-08-03 17:00Z**. `PR Opened → Verification` last fired 06-16. | "succeeded" is a **platform** outcome (a session ran), not a Lab outcome. Only the *last* invocation is exposed. |
| Sessions / schedules | `devin_session_search` → **403 (`org.sessions.view`)**. Per-fire session outputs unreadable. | This brief cannot say what any Lab Pulse session actually did. |
| Run folders | **None new in-window.** Inventory unchanged: `runs/2026-07-26/doc-drift-audit/DA-001/` (12 files: README, `output/findings.json`, 9 memory-register + 1 evidence-closure candidates) and `CORPUS/audit/runs/2026-07-27_doc_drift_audit/` (README, `gen_records.py`, `logs/audit_commands.md`, `manifest.json`, `records/` F1–F8), plus the 06-22/23/24 pre-ghost runs. | Artifact existence verified via `git ls-tree`; **no admission** performed or attempted. |
| Prior briefs | `~/scratchpad/lab_morning_briefs/`: 07-12..07-15, 07-19..07-23, 07-26..07-29 present; **cadence held**, this file makes 14. | A missing file evidences a missing artifact, not necessarily a missing fire. |

## Cycle cards

### Card 1 — Decision: the backlog is 88% self-observation, and nothing reads it

Measured this cycle: **35 of 40** open PRs are outputs of the Lab's own observation loops (16 briefs,
11 audits, 5 syntheses, 3 war rooms). Only **5** are anything else. Zero have ever been reviewed,
merged or closed, and `main` has not moved in **39 days**. The attention-field doctrine says the Lab
surfaces 1–3 cards per cycle so consequence stays small and *acted on*; instead each cycle mints a new
artifact onto a pile that grows monotonically. This is the load-bearing question of the whole series:
either observations are meant to be admitted (then the activation boundary is stuck), or they are
register-only by design (then say so, and stop opening PRs for them). Both are cheap. Ambiguity is not.

### Card 2 — Blocker (re-verified, not carried): the verification fleet is still aimed at a repo that does not exist

`CORPUS — PR Opened → Verification`, `CI Failure Investigation` and `Release Tag → Evidence Bundle` all
still filter `repository.full_name == "Santo-Andre-Laboratory/CORPUS"`; the standalone repo still does
not exist (clone fails; the org exposes ATLAS, AUTOMATION, DOCS, PROJECTIONS — `CORPUS/` is a *folder*
inside DOCS). Direct consequence measured again: verification has not fired since **2026-06-16**, and
PR **#40 opened yesterday with 0 reviews**, like the 39 before it. Meanwhile `Lab Pulse` fired again
**in-window (07-30T12:00:37Z, "succeeded")** on a prompt that clones the non-existent `lab-bootstrap`
— ~28 green invocations per week with **zero** registered artifact. Per *No Fake Green* that is **no
evidence**, not health. One field edit per automation fixes the first three.

### Card 3 — Ghost/risk: unremediated high-severity drift, in two lineages neither of which is admissible

Re-grepped on `main` today: `13_DEVIN_WEB_LAB_INTEGRATION.md` still calls `public.lab_log` the single
canonical ledger (lines 10/16/21/62) and deprecates it 4 lines later (66); `00_STRUCTURE.md` still
claims "309 arquivos". These are exactly F1/F8 from the 07-27 audit and F0x from DA-001 — found twice,
fixed zero times. And the two audit lineages remain **complementary but individually non-conformant**:
DA-001 has the standard `runs/<date>/<program>/<task-id>/` + `candidate_acts/` layout and machine-
readable findings but **no hashes**; the 07-27 run has `manifest.json` + per-record hashes + a
deterministic generator but a **non-standard path** and `records/` instead of `candidate_acts/`.
`ghost.da-001-origin.2026-07-26` and `ghost.lab-pulse-invisible-work` both stay **open**: session
listing is 403. Unknown ≠ false.

`if_doubt`: rebuild this projection from `logline_acts`, git history, PR review/CI state, run-folder
hashes, and per-invocation automation logs once ledger and session-view access exist.

## Movement

- **1 in-window commit:** `01a4b94` (07-29T13:07:19Z, "morning brief projection 2026-07-29"), author
  "Devin AI", on branch `devin/1785330000-lab-morning-brief-2026-07-29`.
- **1 in-window PR:** **#40** (07-29T13:07:56Z), the 07-29 brief. Backlog **39 → 40** open;
  **0 merged / 0 closed** all-time; `main` unchanged at `958b9ec`.
- **No new run folders, findings, syntheses or war rooms** — none was due (weekly audit is Mondays
  17:00Z; next 2026-08-03).
- **Automation fire evidenced in-window:** Lab Pulse **07-30T12:00:37Z** (succeeded). This brief's own
  automation fired at ~13:00Z.
- **New evidence produced by this session (no docs changed):** backlog composition by artifact type
  (35/40 self-observation); review counts for #30–#40 (all 0); re-verified non-existence of standalone
  `CORPUS`; re-verified automation targets, caps and last-fire times; live confirmation that the
  `lab_log`-vs-`logline_acts` and "309 arquivos" drifts persist on `main`.
- No commits in PROJECTIONS, AUTOMATION or ATLAS in-window.

## Blockers

1. **Activation boundary effectively closed:** 40 open PRs, 0 merged, 0 closed, 0 reviews ever;
   `main` frozen 39 days. No recorded Gate/backlog policy anywhere in the repos.
2. **Ledger unavailable / unverified (4th cycle carried).** No `lab` CLI, no credentials; the paused
   state of `ipfbjwhnhgbxoynqmfxz` is still unconfirmed. Without it: no registration, no activation,
   no evidence closure, no ledger-based brief.
3. **Three automations bound to a non-existent repo + one cloning a non-existent repo**, so no
   verification, CI-investigation or release-evidence loop can ever fire where work actually lands.
4. **Both audit lineages individually non-conformant** (DA-001: no `tuple_hash`/`content_hash`/
   `json_canonicalization`; 07-27: non-standard path, `records/` not `candidate_acts/`). Neither has
   `trace/`, scorecard, verifier/critic output, or `admission/`.
5. **Confirmed high-severity doc drift unremediated on `main`** (`lab_log` vs `logline_acts`
   contradiction, stale "309 arquivos" index, deprecated `devin-session` presented as active,
   invented MCP wiring, ACP tagged `[built]`).
6. **No CI in any repo**, so no independent check can gate any of the above.
7. **Partial platform read access:** `org.sessions.view` 403 (and previously `org.schedules.manage`),
   so per-fire logs and session outputs are unreadable from a brief session.

## Risks / ghosts

1. **`ghost.da-001-origin.2026-07-26`** — the weekly automation is capped at 1 fire/week and fired
   07-27T17:00:17Z, so DA-001 (07-26T23:00Z) came from some other surface: hand-run, Lab Pulse, or an
   unlisted session. **Still open** (403). Not coerced into "bug" or "intent".
2. **`ghost.lab-pulse-invisible-work.2026-06→07`** — Lab Pulse fired again in-window and reports
   "succeeded"; ~28 such fires/week produce no observable artifact. Useful work / silent failure /
   no-op are all still consistent with the evidence.
3. **`ghost.ledger-window-unreadable.2026-07-30`** — in-window Act movement is unknown, not zero.
4. **DA-001 F07 (high) and its 3 declared unknowns stand** (Devin platform state 403,
   `public.lab_log` existence, real `lab` CLI state). Absence of a record ≠ a deletion receipt.
5. **Fake green, two ways:** absent CI is not passing CI; "automation succeeded" is not "Lab healthy".
6. **New this cycle — observation as substitute for consequence.** 88% of the backlog is the Lab
   watching itself. There is a real risk the brief series *is* the Lab's output rather than its
   instrument. This brief is complicit in that risk and names it rather than resolving it.
7. **Decision-loop fatigue.** Ledger access, Gate policy and the mis-targeted automations have now
   recurred across ~14 briefs with no recorded decision. If Dan already decided off-ledger, that
   intent is recorded nowhere observable.
8. **Briefs citing briefs.** Claims that originated in projections were re-verified directly this
   cycle wherever cheap (automations, reviews, drift greps, run inventory); the ledger pause is the
   one significant claim still carried.
9. **Candidate misuse.** This file must not become a hidden source of truth or be read as admission.

## Decisions for Dan (≤3)

1. **Declare the backlog policy — admit, retire, or stop opening PRs.** 35 of 40 open PRs are the
   Lab's own briefs/audits/syntheses. Pick one: (a) admit/merge selected observation artifacts, (b)
   keep them register-only and have the loops write to `runs/` without opening PRs, or (c) triage-close
   the pile with a stated rule. Any of the three ends a 39-day monotonic growth; ambiguity does not.
   *No merge, close or admission was performed by this session.*
2. **Repoint or disable the four mis-targeted automations** — change `repository.full_name` from
   `Santo-Andre-Laboratory/CORPUS` to `Santo-Andre-Laboratory/DOCS` (or disable) on `PR Opened →
   Verification`, `CI Failure Investigation`, `Release Tag → Evidence Bundle`; fix or pause `Lab Pulse`
   (clones non-existent `lab-bootstrap`). Still the cheapest act with the largest effect: it is why
   40 PRs carry 0 reviews. Note none of the 6 automations has MCP servers attached.
3. **Resume (or formally retire) ledger project `ipfbjwhnhgbxoynqmfxz` and grant sessions a read path
   plus `org.sessions.view`.** Carried, unchanged, still highest-leverage: while unavailable every loop
   terminates in a repo-side candidate and no brief can be ledger-based; `org.sessions.view` would also
   close the DA-001-origin and Lab-Pulse Ghosts. If the pause is intentional, record it so briefs stop
   reporting it as a blocker.

## Rebuild request

Rebuild the same UTC window from: (1) last-24h `public.logline_acts` rows; (2) git history across all
four repos; (3) PR review + CI state for DOCS #1–#40; (4) run-folder artifact existence, hash presence
and idempotency for `runs/2026-07-26/doc-drift-audit/DA-001` and
`CORPUS/audit/runs/2026-07-27_doc_drift_audit`; (5) per-invocation automation logs and session outputs
for `auto-8b82c1aa…` (Lab Pulse) and `auto-c702967b…` (PR verification), which required permissions
this session did not have. No admission is claimed.
