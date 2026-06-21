# Activation States

This document defines the canonical lifecycle states a Lab record may occupy, and the transitions between them.

## States

```
registered
incompleto
completável
ativável
processando
fechado
```

## Definitions

### registered

The record has been admitted into Lab memory. No evaluation has occurred.

- Can transition to: `incompleto`, `completável`, `inert`

### incompleto

The record has been evaluated against a process contract and found to be missing required fields.

- It remains in memory.
- It does not activate infrastructure.
- It may be completed later.

- Can transition to: `completável`, `inert`

### completável

The record has all required fields for at least one process contract, but has not yet been checked for infrastructure availability.

- Can transition to: `ativável`, `incompleto`, `inert`

### ativável

The record is complete and all required infrastructure is available.

- It is ready to wake infrastructure.
- It has not yet been dispatched.

- Can transition to: `processando`, `inert`, `fechado`

### processando

The record has triggered infrastructure. A worker, session, or external effect is in flight.

- Can transition to: `fechado`, `doubted`, `inert`

### fechado

The record has reached terminal state. Evidence has been attached or the record has been explicitly closed.

- Terminal state.

## Inert

`inert` is not a lifecycle state. It is a property. A record may be `registered` and `inert`, or `completável` and `inert` if the operator has marked it as frozen.

## State Transitions

```
registered -> incompleto     (evaluation finds missing fields)
registered -> completável      (evaluation finds all fields present)
registered -> inert          (operator freeze or explicit inert marking)

incompleto -> completável    (missing fields supplied)
incompleto -> inert          (abandoned or frozen)

completável -> ativável      (infra check passes)
completável -> incompleto    (re-evaluation finds new missing fields)
completável -> inert         (frozen)

ativável -> processando      (dispatched to infrastructure)
ativável -> inert            (frozen before dispatch)

processando -> fechado       (success with evidence)
processando -> doubted       (uncertainty raised)
processando -> inert         (cancelled or failed)

doubted -> processando       (doubt resolved, resume)
doubted -> incompleto        (doubt reveals missing fields)
doubted -> inert             (doubt unresolved, frozen)
```
