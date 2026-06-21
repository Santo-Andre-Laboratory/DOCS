# MCP Tools for Lab Processes

This document maps Lab process contracts to MCP tool signatures. It is a design draft, not a running specification.

## Design principle

MCP tools expose Lab memory and process contracts to external agents. They do not bypass process contracts. They do not activate behavior without completeness checks.

## Proposed tools

### `lab.list_processes`

List all current process contracts from `PROCESS_CATALOG.md`.

**Input:** none  
**Output:** array of `{process_id, process_class, kind, status, wakes, requires_infra}`

### `lab.read_process_contract`

Read a single process contract by `process_id`.

**Input:** `{process_id}`  
**Output:** full Machine Contract YAML + Activation Rule + Does Not

### `lab.check_activation`

Check whether a registered record can activate a given process.

**Input:** `{record_hash, process_id}`  
**Output:** `{activatable: bool, missing_fields: [], next_status, reason}`

### `lab.explain_missing_fields`

Explain why a record is not activatable for a process.

**Input:** `{record_hash, process_id}`  
**Output:** `{missing_slots: [], missing_aux: [], field_completion_levels: {}, suggested_next_status}`

### `lab.read_composition`

Read the composition chain around a content hash.

**Input:** `{content_hash}`  
**Output:** `{content_record, envelope_records: [], evidence_records: [], effect_records: []}`

### `lab.register_anything`

Register material into Lab memory without requiring completeness.

**Input:** `{who, did, this, when, confirmed_by, if_ok, if_doubt, if_not, status, AUX}`  
**Output:** `{registered: true, record_hash, processable: false, next_status: registered}`

## Tool-to-process mapping

| MCP tool | Maps to process layer |
|---|---|
| `lab.list_processes` | `PROCESS_CATALOG.md` |
| `lab.read_process_contract` | `processes/*.v1.md` |
| `lab.check_activation` | `ACTIVATION_STATES.md` + `FIELD_COMPLETION_RULES.md` |
| `lab.explain_missing_fields` | `FIELD_COMPLETION_RULES.md` + process contract |
| `lab.read_composition` | `CONTENT_ADDRESSABLE_COMPOSITION.md` |
| `lab.register_anything` | `processes/memory-register.v1.md` |

## Open questions

- Should MCP tools be declared in `CORPUS/mcp/lab.mcp.json`?
- Should there be a tool for `lab.submit_evidence` (maps to `evidence-closure.v1`)?
- Should there be a tool for `lab.schedule_target` (maps to `schedule-target.v1`)?
