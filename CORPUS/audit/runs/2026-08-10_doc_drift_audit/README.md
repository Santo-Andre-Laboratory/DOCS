# Doc Drift Audit — 2026-08-10 (weekly)

Run folder = **operational evidence, not the ledger**. No record here is admitted.
Skill: `lab-doc-audit`. Read-first: `lab-read-first`. Playbook: `!lab_doc_drift_audit`.
Repo: `Santo-Andre-Laboratory/DOCS` @ `958b9ec`. **No auto-merge. No docs were changed.**

## Mission

Detect stale paths, invented wiring, claims without evidence, outdated commands, superseded
documents, and **status tags that disagree with reality** — comparing active docs against the
process layer (`09_processes/lab/`), the pinned canon (`external/LogLine-Foundation/`), the working
tree, and the actual `Santo-Andre-Laboratory` GitHub org. Findings are **registered, not fixed**.

## Where the corpus lives

The standalone `Santo-Andre-Laboratory/CORPUS` repo still returns HTTP 404; the corpus lives inside
**`Santo-Andre-Laboratory/DOCS`** as a top-level `CORPUS/` directory. The audit runs against DOCS.
See F6.

## Work summary

- Re-read the rules, `CORPUS/AGENTS.md`, the two skills, and **both** prior lineages:
  `CORPUS/audit/runs/2026-08-03_doc_drift_audit` (F1-F10, this lineage) and the parallel
  `CORPUS/audit/2026-08-09_doc_drift_audit` (DRIFT-001…009 + GHOST-001). Neither is merged.
- `origin/main` is still only `958b9ec`, so all prior line references resolve; **no carried finding
  could be retired** — the repo has not moved. Each F1-F10 was re-read at HEAD regardless.
- Re-ran the authenticated GitHub org cross-reference for every `ECOSYSTEM.md` status tag.
- **Reconciled the two lineages**: the four drifts the 2026-08-09 run found that this lineage had
  never registered were independently re-verified here and registered as **F11-F14** (plus **F15**),
  so this lineage is now a superset. Nothing was copied unverified.
- 15 findings: 14 confirmed (one `memory-register` + one `evidence-closure` each), 1 Ghost (F5,
  `memory-register` only). All 29 records pass the pinned reference verifier.

## Record shape changed this run (and it is itself finding F13)

Runs up to 2026-08-03 emitted records with a nested `when: {registered_at: …}` object, a nested
`AUX: {…}` map, and a `sha256:`-prefixed `content_hash` with no `hashes`/`receipt_version` — the
shape the process docs describe. That shape **fails** the pinned `logline.receipt.v0` schema and the
reference verifier (`canon-boundary.md`: "no tenth slot… the pinned schema wins"). From this run on
the lineage emits canon shape: nine flat string slots, AUX as top-level fields, `hashes` + `id`.
Earlier records are left untouched as historical material. **Hashes are not comparable across the
shape change; findings are.**

## Findings

| # | Severity | Type | Confirmed | Status | Records |
|---|----------|------|-----------|--------|---------|
| F1 | high | stale doc / contradiction | yes | carried, open | MR + EC |
| F2 | high | removed process as runnable | yes | carried, open | MR + EC |
| F3 | medium | metadata vs body contradiction | yes | carried, open | MR + EC |
| F4 | high | invented wiring / fake green | yes | carried, open | MR + EC |
| F5 | low | claim without in-repo evidence | no (**Ghost**) | carried, open | MR only |
| F6 | medium | stale status tag / repo-reality drift | yes | carried, open | MR + EC |
| F7 | medium | stale status tag / planned-as-verified | yes | carried, open | MR + EC |
| F8 | low | stale index / unverified inventory | yes | carried, open | MR + EC |
| F9 | medium | stale status tag / fake green | yes | carried, open | MR + EC |
| F10 | low | stale path / missing evidence | yes | carried, open | MR + EC |
| F11 | high | stale path / invented wiring | yes | **new** | MR + EC |
| F12 | medium | superseded document | yes | **new** | MR + EC |
| F13 | high | contradiction with pinned canon | yes | **new** | MR + EC |
| F14 | medium | outdated command / unrunnable wiring | yes | **new** | MR + EC |
| F15 | low | document structure defect | yes | **new** | MR + EC |

Carried findings F1-F10 are described in
`CORPUS/audit/runs/2026-08-03_doc_drift_audit/README.md`; their full text lives in this run's
records. Only the new ones are expanded below.

### F11 — automations and the ACP bridge are wired to a repository that does not exist (new)
`13_DEVIN_WEB_LAB_INTEGRATION.md:251-253` defines three ingress automations triggered by GitHub
events "on `Santo-Andre-Laboratory/Meu-Lab`" (and `:210` keys one on "repo = Meu-Lab");
`14_LAB_ACP_AGENT_PLAN.md:185,197` has the local GitHub bridge watch that repo and hard-codes it in
the envelope payload; `16_LAB_PRODUCTION_RUNBOOK.md:41` says it "holds the ontology, documentation,
processes, and the `lab` CLI source". Authenticated `GET /repos/Santo-Andre-Laboratory/Meu-Lab`
returns **404**; the org has ATLAS, AUTOMATION, DOCS, PROJECTIONS. An automation created literally
from `:251-253` can never fire. The era name (`12:8`) and the local checkout path `~/Meu-Lab`
(`17:893-894`) are **not** drift and are excluded from the finding.

### F12 — worked examples still instantiate the deprecated `devin_session` contract (new)
`examples/devin-session.complete.md:11,21`, `examples/devin-session.missing-evidence.md:11,21` and
even `examples/research-experiment.route-to-devin.md:58,63` author records against
`activate.devin_session.v1`, which `PROCESS_CATALOG.md:68-71` marks Deprecated ("Do not activate new
records against these"). Two examples still describe route-to-devin as hypothetical — "In a future
version, `devin-session.v1` may become `route-to-devin.v1`" (`composition-by-hash.md:262`,
`research-experiment.route-to-devin.md:70`) — but `processes/route-to-devin.v1.md` already exists and
is Active. Examples are the operator's copy-paste surface, so this is the same failure as F2/F3 on a
third surface.

### F13 — the documented record shape is not a conformant receipt (new)
`memory-register.v1.md:44-51` specifies `when:` as an object with `required_modes`, and
`REGISTER_DOCTRINE.md:14-27` lists `AUX` as a tenth stable slot. The pinned schema
(`logline.receipt.v0.schema.json:33-41,50-62`) types all nine slots as **strings**, treats any other
top-level field as AUX, requires `receipt_version`/`json_canonicalization`/`hashes`/`id`, and
**forbids** top-level `result`/`evidence`/`transport`. A record authored literally from the process
docs fails the vendored reference verifier. Self-implicating — see the shape-change note above.

### F14 — schedule JSONs disagree with the doc they implement (new)
`CORPUS/devin/schedules/weekly_doc_drift_audit.schedule.json:4-6` declares cron `0 10 * * 1`,
timezone Europe/Lisbon, playbook `!lab-doc-audit`; the doc
(`13_DEVIN_WEB_LAB_INTEGRATION.md:239-241,291-295`) specifies Sunday 23:00 **UTC** on
`!lab_doc_drift_audit`. Same for the morning brief (`30 8 * * *` Lisbon / `!lab-morning-brief` vs
`0 9 * * *` UTC / `!lab_morning_brief`). Macro spelling, day, hour and timezone all differ, and both
files carry `"max_acu_budget": "TODO"` while `devin-boundary.md` requires every automation to have a
budget. Both are `"status": "draft_not_created"`, so nothing mis-fires **today** — the drift is that
whichever description gets instantiated first silently wins. This audit does not assert which is
correct.

### F15 — two sections numbered 2.5 in doc 13 (new)
`### 2.5 Sessions` at `:47` (followed by 2.6, 2.7) and a top-level `## 2.5 Single Ledger` at `:62`,
placed after 2.7. Cosmetic, except that `:62` is the section that corrects the document's own
`lab_log` claims (F1) — the collision hides the correction.

## Evidence used

In-repo file:line contradictions (F1-F4, F7-F10, F12-F15), the pinned schema and reference verifier
vendored under `external/LogLine-Foundation/` (F13), the authenticated GitHub org listing (F6, F11;
corroborating F5), and the working-tree listings (F8, F10). Full command trace in
`logs/audit_commands.md`. Nothing external was fabricated; no command is claimed that was not run.

## Risks / unknowns

- **F5** still needs the `lab` CLI repo to confirm or refute; not reachable from this org token.
- **F6/F11** residual unknown: whether CORPUS/Meu-Lab were deleted, renamed, or merely hidden from
  this token. Absence is meaningful (the token sees the private peers) but is not a deletion receipt.
- **F7/F9** residual unknown: an ACP agent or write-capable MCP build may exist outside this repo.
  Both are scoped to "no in-repo evidence for a `[built]` tag"; an external receipt closes either.
- **Ledger state not inspected.** No Supabase query was run this session, so every ledger claim in
  the corpus (including whether `lab_log` still exists and whether
  `migrations/2026-06-21_drop_legacy_lab_log.sql` has run) is **unknown, not false**. The parallel
  2026-08-09 lineage reports the project `INACTIVE`; reactivating a paused production database is an
  external effect requiring review, so it was deliberately not attempted.
- **Two audit lineages still exist** (`CORPUS/audit/runs/…` here, `CORPUS/audit/<date>…` on
  `devin/1786316993-doc-drift-audit`) with different finding IDs. This run reconciles the *content*
  in one direction; picking one location and one ID scheme is an owner decision, not something this
  audit resolves. Neither branch is merged, so `main` is unaffected.
- `14_LAB_ACP_AGENT_PLAN.md:264` plans a runbook named `15_LAB_SCHEDULER_OPERATIONS.md` while slot
  `15_` is taken by `15_LAB_CLOCK.md`. Not registered — planned state, correctly labelled. Noted so a
  future doc creation does not collide.
- Line numbers are pinned to `958b9ec`; re-verify if the repo moves.

## Next action (NOT taken here — register first, per playbook; NO auto-merge)

- Route the confirmed findings for doc-correction **under review** (e.g. a `route-to-devin` envelope
  citing these content hashes). Do not fix docs silently.
- F2 needs the snapshot **regenerated** from `PROCESS_CATALOG.md` after F3 is fixed; there is no
  generator in the repo, so the "generated snapshot" claim is itself unbacked.
- F6/F7/F9/F11: correct the repo names to `ATLAS, AUTOMATION, DOCS, PROJECTIONS`, downgrade the
  ACP/door tags to `[partial]`/`[missing]`, or attach an external receipt.
- F13 is the highest-leverage fix: express completion modes as AUX over a flat `when` slot, and add
  the vendored verifier to CI over `CORPUS/contracts/*.json` and audit run folders.
- F14: reconcile macro spelling, cron and timezone in one direction and set a real ACU budget before
  either schedule is created.
- F5: check the CLI repo; close the Ghost only with real evidence.
- Nothing here is admitted; nothing was fixed; **do not merge this branch automatically.**

## Content addressing

`logline.receipt.v0`: `tuple_hash = sha256(JCS(nine slots))`,
`content_hash = id = sha256(JCS(record without id/hashes))`, JCS = RFC 8785. Regenerate with
`python3 gen_records.py`; verify with
`node external/LogLine-Foundation/conformance/tools/verify-receipt.mjs <file>`.
See `manifest.json` for every hash. These are run-folder hashes, **not** admitted ledger IDs.
