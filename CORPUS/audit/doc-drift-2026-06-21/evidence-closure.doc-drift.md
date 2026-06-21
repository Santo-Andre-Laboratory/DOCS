# Evidence Closure — Doc Drift Audit 2026-06-21

who: devin-ca8ad2d3b46e407080fbc9425757c2ac
did: close_evidence
this: doc-drift-audit-2026-06-21
when: 2026-06-21T23:00:00Z
confirmed_by: devin-session
if_ok: register_corrective_candidates
if_doubt: escalate_to_dan
if_not: keep_as_ghost
status: evidence_attached

process: activate.evidence_closure.v1

---

## D1 — ActGraph-era term in active (non-archive) docs

**Verdict: confirmed drift.**

Per `12_TERMINOLOGY_TRANSITION.md`, "ActGraph" should only appear in historical
references or the transition doc itself. The following active docs use "ActGraph"
as if current or without marking it as legacy:

| File | Line | Context |
|------|------|---------|
| `15_LAB_CLOCK.md` | 11 | "inherited from the ActGraph Clock (`ubl-ops/ActGraph/crates/actgraph-clock`)" — acceptable historical reference |
| `15_LAB_CLOCK.md` | 217 | "`UtcInstant` from ActGraph Clock" — no "legacy" qualifier |
| `15_LAB_CLOCK.md` | 229 | "Port `UtcInstant` from ActGraph Clock" — phase plan uses old name without "legacy" |
| `HANDOFF.md` | 10 | "ported from ActGraph" — acceptable historical reference |
| `13_DEVIN_WEB_LAB_INTEGRATION.md` | 43 | "19 notes currently exist, mostly ActGraph-era" — acceptable |
| `13_DEVIN_WEB_LAB_INTEGRATION.md` | 84 | "LogLine receipts from the ActGraph era" — acceptable |
| `13_DEVIN_WEB_LAB_INTEGRATION.md` | 301 | "mostly ActGraph-era" — acceptable |

**Actionable drift:** `15_LAB_CLOCK.md` lines 217 and 229 reference "ActGraph
Clock" without marking it as legacy. Should read "legacy ActGraph Clock" or "Lab
Clock (ported from legacy ActGraph)".

---

## D2 — Deprecated `devin_session.v1` listed as active/runnable

**Verdict: confirmed drift. High severity.**

`09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md` line 17 lists:

```
| `activate.devin_session.v1` | Start Devin Session | external_execution | devin_mcp | active |
```

This contradicts:
- `09_processes/lab/PROCESS_CATALOG.md` lines 65-71 which marks `devin_session.v1` as **Deprecated**.
- `09_processes/lab/processes/devin-session.v1.md` line 19 which says *"(Deprecated)"*.
- `12_TERMINOLOGY_TRANSITION.md` line 38 which maps "Devin Session" → "route-to-devin".

The generated snapshot lists a deprecated process as active and runnable.
`route_to_devin.v1` is the current replacement but is absent from the "Runnable Now" table.

---

## D3 — Deprecated `lab_log` table referenced as current ledger

**Verdict: confirmed drift. High severity.**

Per `00_STRUCTURE.md` line 138 and `06_CLI_FOUNDERS_GUIDE.md` line 282, the
single ledger is `public.logline_acts` and `lab_log` is deprecated. However,
the following active docs still reference `lab_log` as the current ledger:

| File | Lines | Issue |
|------|-------|-------|
| `01_UNIVERSAL_INBOX_V1.md` | 75, 87, 91, 107-110, 177, 223 | Entire doc uses `lab_log` as the bus/ledger without deprecation note |
| `02_UNIVERSAL_INBOX_V2.md` | 79, 109-112, 232 | Same as V1 — `lab_log` as primary ledger |
| `03_UNIVERSAL_INBOX_V3.md` | 7, 68-69, 98, 144, 224, 231 | Ledger header says `lab_log`; trigger on `lab_log`; no deprecation note |
| `04_DYNAMIC_PROJECTIONS.md` | 7 | Ledger header says `lab_log` |
| `05_ATTENTION_FIELD.md` | 7 | Ledger header says `lab_log` |
| `13_DEVIN_WEB_LAB_INTEGRATION.md` | 10, 16, 21 | Section 1 summary says ledger is `lab_log`; Section 2 rule says "consult `lab_log`"; contradicts Section 2.5 which says `lab_log` is deprecated |

Docs 01-05 were written before the migration to `logline_acts` and never updated.
Doc 13 contradicts itself — summary says `lab_log` is the ledger, but Section 2.5
correctly says it's deprecated.

---

## D4 — "Gate" used as current concept in 14+ CORPUS docs

**Verdict: confirmed drift. Medium severity.**

Per `12_TERMINOLOGY_TRANSITION.md`, "Gate" → "activation boundary / process
contract evaluator". The following CORPUS docs use "Gate" as if it is a current
concept, not a historical reference:

**Boilerplate header pattern** (14 files):
```
Source of truth: material source, not semantic authority; admission requires LogLine Act/Gate
```
Files: `CORPUS/audit/PDF_COVERAGE_MATRIX.md`, `CORPUS/audit/BOOTSTRAP_AND_INTERNATIONAL_COVERAGE.md`,
`CORPUS/audit/SOURCE_PRESERVATION.md`, `CORPUS/docs/AGENT_ACADEMY_AND_CONTRACTS.md`,
`CORPUS/docs/PROJECTIONS_HEATMAP_REBUILD.md`, `CORPUS/docs/VERIFICATION_CRITIQUE_BRIEF_DECISION.md`,
`CORPUS/docs/DAILY_WEEKLY_MONTHLY_CYCLES.md`, `CORPUS/docs/OCIOSITY_CONTROL.md`,
`CORPUS/docs/VALID_CHAIN_AND_BUILD_ORDER.md`, `CORPUS/docs/RESEARCH_BENCH_AND_FILES.md`,
`CORPUS/docs/CLOCK_RULER_DISPATCH.md`, `CORPUS/docs/RESEARCH_METHOD_AND_AUTONOMY.md`,
`CORPUS/docs/CONTAINER_PARK_AND_TERMINAL_CAPTURE.md`, `CORPUS/docs/RUN_FOLDER_AND_TRACE_BOUNDARY.md`.

**Active concept usage:**
- `CORPUS/ECOSYSTEM.md` line 30: "**The Gate** — the one path that turns a candidate into an admitted Act"
- `CORPUS/LAB_PACK.md` lines 122, 128, 316, 359: "Gate applies policy", "it passed the gate"
- `CORPUS/docs/quality/LAB_QUALITY_MANUAL.md` line 30: "Gate Liaison" role
- `CORPUS/docs/RESEARCH_NATION_OPERATING_MODEL.md` line 61: "no repeated finding becomes law without Gate"
- `CORPUS/docs/AGENT_ACADEMY_AND_CONTRACTS.md` line 35: "Bypass scorecards or Gate"
- `CORPUS/docs/OCIOSITY_CONTROL.md` line 45: "permission to bypass ... Gate"

**Note:** `10_FORMAL_FOUNDATIONS_OF_LOGLINE.md` uses "Gate" in Axiom A15 — this
is formal/foundational and may be intentionally preserved as formal terminology
rather than operational doctrine.

---

## D5 — "Bell" used as current concept in ECOSYSTEM.md

**Verdict: confirmed drift. Low severity.**

`CORPUS/ECOSYSTEM.md` line 38:
```
- **The Bell** — every admitted Act broadcasts live; listeners wake. **[built]** (Realtime, migration 0007)
```

Per `12_TERMINOLOGY_TRANSITION.md`, "Bell / Antenna" → "wake/signal layer".
This doc uses "Bell" as a live system component name without noting the
terminology transition. Also line 133: "a bell that announces them".

---

## D6 — Examples use deprecated `devin_session.v1` in AUX

**Verdict: confirmed drift. Medium severity.**

| File | Line | Issue |
|------|------|-------|
| `09_processes/lab/examples/research-experiment.route-to-devin.md` | 63 | `process: activate.devin_session.v1` in AUX — should be `activate.route_to_devin.v1` |
| `09_processes/lab/examples/research-experiment.route-to-devin.md` | 70 | Note says "In a future version, this envelope may be classified as `process_class: envelope`" — this future is now; `route-to-devin.v1` already exists as `envelope` class |
| `09_processes/lab/examples/composition-by-hash.md` | 138 | `if_ok: start_devin_session` — uses deprecated action verb |
| `09_processes/lab/examples/composition-by-hash.md` | 155 | `<ref_file>` points to `/Users/ubl-ops/Meu-Lab/...` — absolute local path, not repo-relative |
| `09_processes/lab/examples/composition-by-hash.md` | 262 | Note says "In a future version, `devin-session.v1` may become `route-to-devin.v1`" — this has already happened |

---

## D7 — `13_DEVIN_WEB_LAB_INTEGRATION.md` internal contradiction

**Verdict: confirmed drift. High severity.**

The document contradicts itself:
- Line 10: "table `public.lab_log`" — states `lab_log` as the single ledger.
- Line 16: "Supabase `lab_log` table remains the single source of Lab memory" — doubles down.
- Line 21: "Before any Lab process is activated, consult `lab_log`" — active instruction to use deprecated table.
- Line 62: Section header "Single Ledger — Supabase `lab_log`" — heading uses deprecated name.
- Line 64: "canonical memory ... is the `public.logline_acts` table" — correct.
- Line 66: "`lab_log` ... is now deprecated and will be removed" — correct but contradicts lines 10, 16, 21.

The summary/introduction was written before the migration and never updated.
Readers following lines 10-21 would use the wrong table.

---

## D8 — Research front profiles use "Gate" (deprecated term)

**Verdict: confirmed drift. Low severity.**

All 10 research front profiles in both `CORPUS/research/fronts/*/profile.md`
and `10_research/fronts/*/profile.md` contain:
```
- This front does not admit findings without Dan/Gate.
```

The term "Gate" here could be read as the user "Dan" acting as the human
admission gate, which is semantically valid. However, per the terminology
transition, the concept should be expressed as "Dan / activation boundary"
or simply "Dan". This is low severity since "Gate" here is used as a
role/human concept more than a software component.

---

## D9 — Claims without evidence (ECOSYSTEM.md status tags)

**Verdict: confirmed drift. Medium severity.**

`CORPUS/ECOSYSTEM.md` uses status tags like `[built]`, `[partial]`, `[missing]`
throughout. While the document disclaims itself as "Material, not authority — a
map, not canon", several `[built]` claims lack evidence:

| Claim | Line | Issue |
|-------|------|-------|
| "Passport — `registered.*` Act ... **[built]**" | 54 | No evidence hash or ledger reference |
| "Visa — `issued.visa` Act ... **[built]**" | 55 | No evidence hash or ledger reference |
| "Auth binding — `bound.auth_subject` ... **[built]**" | 56-57 | No evidence hash or ledger reference |
| "CLI / HTTP / MCP / ACP — all converge on the one gate ... **[built]**" | 84 | ACP convergence not evidenced |
| "Devin (ACP) — installed and proven. **[built]**" | 85 | No evidence hash |
| "Research Profile + 10 fronts ... admitted (`c0551d65…`). **[built]**" | 90 | Has partial hash — good |

The document correctly says it is "material, not authority", but the `[built]`
tags could mislead readers into treating claims as verified without consulting
the ledger.

---

## Summary

| Finding | Severity | Confirmed |
|---------|----------|-----------|
| D1: ActGraph term without legacy qualifier | medium | yes (2 actionable lines in `15_LAB_CLOCK.md`) |
| D2: Deprecated process listed as active | high | yes |
| D3: Deprecated `lab_log` as current ledger | high | yes (5 active docs) |
| D4: "Gate" in 14+ CORPUS doc headers/body | medium | yes |
| D5: "Bell" in ECOSYSTEM.md | low | yes |
| D6: Examples cite deprecated process | medium | yes (2 example files) |
| D7: Doc 13 internal contradiction | high | yes |
| D8: Research profiles use "Gate" | low | yes (10 files x2) |
| D9: Claims without evidence hashes | medium | yes |

## Unknowns

- Whether `CORPUS/ECOSYSTEM.md` `[built]` items have ledger evidence (would require Supabase query).
- Whether `CORPUS/LAB_PACK.md` "Gate" usage is intentionally preserved as pack-level terminology or should be transitioned.
- Whether the boilerplate header "admission requires LogLine Act/Gate" in 14 CORPUS docs was intended to preserve "Gate" as shorthand.
- Whether `10_FORMAL_FOUNDATIONS_OF_LOGLINE.md` Axiom A15 "Gate" is protected as formal terminology.

## Recommended corrective actions

1. **D2 (high):** Update `CURRENT_RUNNABLE_PROCESSES.md` to remove `devin_session.v1` from "Runnable Now" and add `route_to_devin.v1`.
2. **D3 (high):** Add deprecation banner to docs 01-05 header: "This doc references `lab_log`. The current ledger is `public.logline_acts`."
3. **D7 (high):** Fix `13_DEVIN_WEB_LAB_INTEGRATION.md` lines 10, 16, 21 to reference `logline_acts` instead of `lab_log`.
4. **D4 (medium):** Update the CORPUS boilerplate header from "LogLine Act/Gate" to "LogLine Act / activation boundary".
5. **D6 (medium):** Update example AUX to use `activate.route_to_devin.v1` and remove "future version" notes.
6. **D1 (medium):** Add "legacy" qualifier to `15_LAB_CLOCK.md` ActGraph references.
7. **D5, D8 (low):** Update terminology when docs are next revised.

**This document does not fix any docs. It registers findings for review.**
