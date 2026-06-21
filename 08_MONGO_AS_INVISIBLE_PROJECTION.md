# MongoDB as Invisible Projection Store

## Thesis

MongoDB is an invisible projection store. It is rebuilt from Lab memory. It is not a gate. It is not truth.

## Rules

1. **Agents and human operators should not write MongoDB directly.** All durable writes return as Lab records or process contracts.
2. **LLMs may create temporary projection scaffolds** in MongoDB during experiments, but permanent projection changes must return as Lab records/contracts.
3. **If MongoDB diverges from Lab memory, MongoDB is wrong.** The projection must be rebuilt from the ledger, not the other way around.
4. **MongoDB is a satellite service.** It orbits Lab memory. It does not write truth. It does not decide consequence.

## Architecture

```text
Lab memory (registered records, admitted Acts, process contracts)
  ↓
Registry Projector (rebuilds views from Lab memory)
  ↓
MongoDB (projection store: queries, dashboards, indexes)
```

## Operational commands

```bash
# Backup projection
mongodump --db lab_projection --out ./dump
mongorestore ./dump

# Rebuild from ledger
lab projector rebuild --from 0
```

## See also

- `09_processes/lab/CONTENT_ADDRESSABLE_COMPOSITION.md` — content vs envelope
- `09_processes/lab/REGISTER_DOCTRINE.md` — registration vs activation
- `10_FORMAL_FOUNDATIONS_OF_LOGLINE.md` — projection invariants
