# Santo Andre Laboratory — Process Documentation

This directory contains the human-readable, machine-verifiable process catalog for the Santo Andre Laboratory.

## Structure

| File | Purpose |
|------|---------|
| `REGISTER_DOCTRINE.md` | Universal slot shape and registration rules |
| `CONTENT_ADDRESSABLE_COMPOSITION.md` | Content vs envelope, hashes, and composition by reference |
| `FIELD_COMPLETION_RULES.md` | What counts as strong/weak field completion |
| `ACTIVATION_STATES.md` | Lifecycle states and transitions |
| `PROCESS_CATALOG.md` | Hyperlinked index of all processes by status group |
| `CURRENT_RUNNABLE_PROCESSES.md` | Generated snapshot of what can run now |
| `processes/TEMPLATE.md` | Canonical template for new process docs |
| `processes/*.v1.md` | Individual process contracts |
| `examples/` | Complete and incomplete record examples |

## Principle

Every process document is:

- **Human-readable** — Markdown prose explains intent, boundaries, and consequences.
- **Machine-verifiable** — A canonical `Machine Contract` YAML block defines the contract without ambiguity.
- **Linked** — The catalog links to processes; processes link to examples.
- **Versioned** — `v1`, `v2`, etc. Old versions remain for audit.

## Root Law

> A record may be registered by arrival.
> A record may only run by matching a current Lab process contract.
> Incomplete records are not rejected. They are remembered.
> Complete records wake the Lab.
> Composition is by content-addressed reference. No wrapper mutates the original.
