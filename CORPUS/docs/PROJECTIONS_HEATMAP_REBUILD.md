Status: audited-addendum
Scope: Santo André Laboratory research method package v2
Owner: Dan / Santo André Laboratory
Last reviewed: 2026-06-14
Source of truth: material source, not semantic authority; admission requires LogLine Act/Gate


# Projections, Calendar Heatmap, and Rebuild Rule

## Calendar Heatmap

The first important projection is the calendar heatmap. It shows whether the Laboratory is alive.

Fields:

```text
date
experiments_started
experiments_completed
verifier_passed
critic_failed
ghosts_created
pre_ghosts_detected
brief_sent
dan_decisions
idle_blocks
```

Color semantics:

```text
green  = verified run
yellow = open doubt / Ghost
red    = critical failure
gray   = ociosity
blue   = Dan decision
```

## Research dashboard projection

Minimal views:

```text
Today
This Week
Open Experiments
Doubted Experiments
Waiting for Dan
Open Ghosts
Idle Blocks
Recent Admissions
Recent Rejections
Front Progress
```

This projection should never become truth. It is a way of seeing.

## Projection rebuild rule

Every projection must be rebuildable and declare:

```text
source Acts
source run folders
builder version
last built at
input hash
output hash
rebuild command
```

If it cannot be rebuilt, it is not a projection. It is an unmanaged artifact.

## Preservation from PDF

This doc restores PDF sections 26-28 into first-class package material.
