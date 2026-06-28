# Doc Drift Audit — 2026-06-28

> **Status:** candidate material, not admitted truth.
> **Process:** `activate.memory_register.v1` (registration) + `activate.evidence_closure.v1` (closure).
> **Authority:** None. This is Devin output. Only the Gate admits consequence.

---

## Summary

Audited all active docs (excluding `_archive/`) against:
- `00_STRUCTURE.md` (structural rules)
- `12_TERMINOLOGY_TRANSITION.md` (term map)
- `09_processes/lab/PROCESS_CATALOG.md` (current process catalog)

**Findings:** 5 confirmed drift items, 1 borderline, 1 acceptable-with-note.

---

## Confirmed Drift

### DRIFT-001: `13_DEVIN_WEB_LAB_INTEGRATION.md` — `lab_log` as canonical ledger

**Location:** Lines 10, 16, 21, 348–357
**Evidence:**
- Line 10: "table `public.lab_log`. It is the canonical memory"
- Line 16: "Supabase `lab_log` table remains the single source of Lab memory"
- Line 21: "Before any Lab process is activated, consult `lab_log`"
- Lines 348–357: All MCP tool descriptions reference `lab_log`

**Contradiction:**
- `00_STRUCTURE.md` rule 10: "O ledger único é `public.logline_acts`"
- Same document, line 64: "The CLI `lab` was migrated to write exclusively to `logline_acts`. `lab_log` is now deprecated and will be removed."
- `migrations/2026-06-21_drop_legacy_lab_log.sql` exists to drop `lab_log`

**Classification:** Stale reference to deprecated table. Self-contradictory within the same document.

---

### DRIFT-002: `03_UNIVERSAL_INBOX_V3.md` — `public.lab_log` as ledger

**Location:** Lines 7, 68
**Evidence:**
- Line 7: "Ledger: Supabase project `ipfbjwhnhgbxoynqmfxz`, table `public.lab_log`."
- Line 68: "lab write lab_log '<json>'"

**Contradiction:**
- `00_STRUCTURE.md` rule 10: canonical ledger is `public.logline_acts`
- Lab Doctrine knowledge: "The canonical memory... is `public.logline_acts`"

**Classification:** Stale ledger reference. Written before CLI migration.

---

### DRIFT-003: `09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md` — deprecated process listed as active

**Location:** Line 17
**Evidence:**
- Line 17: `activate.devin_session.v1` | Status: `active`

**Contradiction:**
- `PROCESS_CATALOG.md`: Lists `activate.devin_session.v1` under "Deprecated"
- `devin-session.v1.md` line 25: "Do not activate new records against `activate.devin_session.v1`"
- Current active equivalent: `activate.route_to_devin.v1`

**Classification:** Generated snapshot is stale relative to PROCESS_CATALOG (the authoritative source).

---

### DRIFT-004: `09_processes/lab/examples/research-experiment.route-to-devin.md` — uses deprecated process

**Location:** Lines 63, 70
**Evidence:**
- Line 63: `process: activate.devin_session.v1` in the "Route to Devin" envelope example
- Line 70: "In a future version, this envelope may be classified as `process_class: envelope`"

**Contradiction:**
- `route-to-devin.v1.md` already exists as `class: envelope`
- The title says "Route to Devin" but the AUX cites the deprecated process
- `PROCESS_CATALOG.md` has `activate.route_to_devin.v1` as the active envelope process

**Classification:** Example contradicts its own title. Cites deprecated process where the replacement already exists.

---

### DRIFT-005: `09_processes/lab/examples/devin-session.complete.md` — shows deprecated process as activatable

**Location:** Lines 21, 53
**Evidence:**
- Line 21: `process: activate.devin_session.v1`
- Line 19: `status: activatable`
- Line 53: `"requested_process": "activate.devin_session.v1"`

**Contradiction:**
- `devin-session.v1.md` line 25: "Do not activate new records against `activate.devin_session.v1`"
- `PROCESS_CATALOG.md`: Deprecated section

**Classification:** Example encourages use of deprecated process. Should carry deprecation notice or redirect to `route-to-devin` examples.

---

## Borderline

### DRIFT-006: `16_LAB_PRODUCTION_RUNBOOK.md` line 177 — "admission gate"

**Evidence:**
- Line 177: "lab-8gb (capital) runs the canonical clock and admission gate"

**Analysis:**
- `12_TERMINOLOGY_TRANSITION.md`: "Gate" → "activation boundary / process contract evaluator"
- However, `CORPUS/ECOSYSTEM.md` and `canon-boundary` rule still use "The Gate" as current vocabulary
- "admission gate" is closer to the old "heavy gate admission" concept

**Classification:** Borderline. "Gate" is current; "admission gate" echoes old semantics. Not urgent but worth noting.

---

## Acceptable (historical provenance)

### NOTE-001: `15_LAB_CLOCK.md` and `HANDOFF.md` — ActGraph provenance references

**Evidence:**
- `15_LAB_CLOCK.md` line 11: "inherited from the ActGraph Clock"
- `HANDOFF.md` line 10: "ported from ActGraph"

**Analysis:**
- Per `12_TERMINOLOGY_TRANSITION.md` line 90: "Documents marked legacy, stored in _archive/, or explicitly dated as ActGraph-era research keep their original terminology."
- These are provenance statements, not active usage of ActGraph as current name.

**Classification:** Acceptable. Historical provenance is permitted.

---

## Unknowns / Ghosts

1. **CORPUS/ECOSYSTEM.md claims `[built]` for Bell, Clock, Gate** — Cannot verify from docs alone whether these are fully operational. `CURRENT_RUNNABLE_PROCESSES.md` shows most infra-dependent processes are not runnable, but the Bell could be working via Supabase Realtime natively.

2. **`13_DEVIN_WEB_LAB_INTEGRATION.md` proposes MCP tools** — No evidence these tools exist beyond the HANDOFF.md `lab mcp --read-only` (which only has `lab.read`, `lab.tail`, `lab.clock_now`, `lab.budget`, `lab.queue`). The full tool list in section 9 may be invented wiring.

---

## Evidence sources used

| Source | Purpose |
|--------|---------|
| `00_STRUCTURE.md` | Structural rules, canonical ledger definition |
| `12_TERMINOLOGY_TRANSITION.md` | Term map, era definitions |
| `09_processes/lab/PROCESS_CATALOG.md` | Current process catalog |
| `09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md` | Runtime status snapshot |
| `09_processes/lab/processes/devin-session.v1.md` | Deprecation notice |
| `09_processes/lab/processes/route-to-devin.v1.md` | Active replacement |
| `migrations/2026-06-21_drop_legacy_lab_log.sql` | Evidence of lab_log removal |
| `HANDOFF.md` | Implementation status evidence |
| `CORPUS/ECOSYSTEM.md` | Claims of [built] status |
| `grep` scan of all non-archive docs | Term occurrence evidence |

---

## Next action

Each confirmed drift is registered below as a `memory-register` candidate. Evidence-closure follows.
