Status: audited-addendum
Scope: Santo André Laboratory research method package v2
Owner: Dan / Santo André Laboratory
Last reviewed: 2026-06-14
Source of truth: material source, not semantic authority; admission requires LogLine Act/Gate


# Clock, Ruler, and Dispatch

## Clock

The Clock defines cadence. It should initially be YAML, not a heavy daemon.

The Clock should not wake random agents. It should surface due Acts.

## Ruler

The Ruler detects work states:

```text
due work
overdue work
blocked work
stale candidate
missing verification
missing critic
missing Dan decision
open Ghost
unclosed experiment
idle block
```

Ruler outputs are not final truth. They are candidate Acts or projections.

## Dispatch

Dispatch turns due work into a work order. Dispatch must know:

```text
experiment card
agent contract
sandbox profile
required outputs
budget
stop rule
```

Dispatch does not create truth. Dispatch creates execution opportunity.

## Boundary

```text
Clock observes cadence.
Ruler detects state.
Dispatch creates work opportunity.
Worker executes.
Verifier checks.
Critic doubts.
Dan decides.
Lab admits.
```

## Preservation from PDF

This doc restores PDF sections 19-21 into first-class package material.
