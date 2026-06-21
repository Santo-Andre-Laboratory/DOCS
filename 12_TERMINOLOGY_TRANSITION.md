# Terminology Transition

This document maps terms across three eras of the Santo André Laboratory.

## Three eras

```text
ActGraph era          → Lab Pack / professional corpus era → Meu-Lab era (current)
heavy gate admission   → pack/canonical vectors              → permissive registration + contractual activation
```

Current root doctrine lives in:

- Root docs (`00–11`)
- `09_processes/lab/` — process contracts, activation states, composition rules
- `10_FORMAL_FOUNDATIONS_OF_LOGLINE.md` — formal framework

CORPUS and older docs are professional library/context. They remain valid where they describe hashing, register-only behavior, no mutation, no authoritative type field, and envelope routing. Current Lab terminology supersedes ActGraph as top-level name.

---

## Term map

| Old term / era | Current term | Notes |
|---|---|---|
| ActGraph | **Lab** | The institutional substrate, runtime, and memory system. Use "Lab" when speaking of the current root. Use "ActGraph" only for historical references to the old implementation/repository. |
| ActGraph (as repo) | `danvoulez/ActGraph` (legacy) | Historical repository name. New work uses `lab` CLI and `09_processes/lab` contracts. |
| Gate | **activation boundary** / **process contract evaluator** | The Gate was a heavy admission door. The current system has a permissive registration boundary and a contractual activation boundary. |
| Candidate | **candidate** / **registered record** | A candidate may be registered as memory even when incomplete or vague. It does not need to pass a Gate to enter memory. It needs completeness to activate. |
| Act (admitted) | **Act** / **admitted Act** / **registered record** | An Act is still the stable LogLine-shaped unit. But now there is a distinction between "registered" (in memory) and "admitted" (satisfies contract). |
| Candidate → Gate → Act | **register → evaluate → activate** | Old path: candidate enters, Gate decides, Act is born. New path: everything registers; activation happens later by contract. |
| ActGraph substrate | **Lab substrate** / **Lab memory** / **Lab causal graph** | The underlying structure over which selectors, projections, and reactors operate. |
| ActGraph kernel | **Lab core** | Gate + Ledger + Antenna/Bell as components of Lab, not as a separate brand. |
| Satellite Companies | **projection services** / **effect services** | Services that orbit Lab memory: MongoDB registry, GitHub checks, notifications, schedulers. They read; they do not write truth directly. |
| MongoDB projection | **invisible projection store** | Rebuilt from Lab memory. Not a gate. Not truth. |
| Bell / Antenna | **wake/signal layer** | Not truth. Wakes services; services re-fetch from ledger. |
| Schedule | **envelope** | Temporal envelope over content. Cites target by hash. |
| Devin Session | **route-to-devin** (open decision) | Devin is a route/backend, not the substantive content. The content is the experiment, run, or task. |
| process_class: content/memory | **process_class: content**, kind: memory | Normalized to pure enum. |
| process_class: content/execution | **process_class: content**, kind: execution | Normalized to pure enum. |
| `actgraph explain <hash>` | `lab explain <hash>` (open) | CLI command transition. |
| `actgraph-cas` | **legacy CAS component** | Compare-and-swap mechanism. Being extracted and adapted for `lab`. |
| ActGraph projection | **Lab projection** / `lab_projection` | Database name and concept. |
| `actgraph_new_event` | `lab_new_event` | PostgreSQL NOTIFY channel. |
| `actgraph_reader_token` | `lab_reader_token` | Token name. |

---

## Ontological shift

### Before

```text
Candidate entra
Gate admite ou rejeita
ActGraph é o substrato causal
Act admitido vira verdade semântica
```

### Now

```text
Tudo pode registrar
Registro incompleto permanece memória/inércia
Processo rodável depende de contrato de ativação
Composição acontece por content_hash / envelope_hash / target_content_hash
Lab é o corpo institucional
```

---

## Core phrases

### Old implicit phrase

> Act is the only durable semantic truth.

### New careful phrase

> The Lab may durably remember incomplete material. Only complete records under a current process contract may activate real behavior or claim scoped consequence.

### Root law

> Registration is open. Activation is contractual. Composition is by content-addressed reference.

---

## What stays in historical documents

Documents marked `legacy`, stored in `_archive/`, or explicitly dated as ActGraph-era research keep their original terminology. They should be read through the current lens:

- `08_Pesquisa sobre MongoDB.md` → moved to `_archive/actgraph-era/`; contains long historical readings of ActGraph repo, CLI commands, and architecture notes.
- `CORPUS/docs/*` → professional library; valid where it describes pack discipline, vectors, and no-mutation rules.
- `CORPUS/LAB_PACK.md` → valid as pack doctrine; current Lab terminology supersedes ActGraph as top-level name.

---

## Process classes (normalized)

```yaml
process_class:
  - content        # substantive object or request
  - envelope       # wraps another record by hash
  - effect         # crosses into external consequence
  - evidence       # attaches, verifies, or closes evidence
  - projection     # builds a read model from registered memory

kind:              # subtype, free but documented
  - memory
  - execution
  - research
  - schedule
  - external_effect
  - notification
  - evidence
```

See `09_processes/lab/PROCESS_CATALOG.md` for current catalog.
