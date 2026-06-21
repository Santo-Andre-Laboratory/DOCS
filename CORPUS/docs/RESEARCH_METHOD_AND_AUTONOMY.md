Status: audited-addendum
Scope: Santo André Laboratory research method package v2
Owner: Dan / Santo André Laboratory
Last reviewed: 2026-06-14
Source of truth: material source, not semantic authority; admission requires LogLine Act/Gate


# Research Method and Autonomous Cycles

## Five-field method

Every experiment must have:

```text
Question
Hypothesis
Method
Evidence Plan
Stop / Next Rule
```

Questions:

```text
What are we trying to learn?
What do we expect?
How will we test it?
What evidence proves the run?
When do we stop, repeat, escalate, or redirect?
```

This is the minimum scientific shape.

## Autonomous cycles

Agents may perform bounded autonomous cycles.

Example budget:

```yaml
autonomy_budget:
  max_cycles: 3
  max_wall_time_hours: 4
  max_cost_usd: 5
  max_files_changed: 30
must_stop_if:
  - verifier_fails_twice
  - critic_finds_high_severity_issue
  - experiment_changes_scope
  - missing_research_hashes
  - needs_human_decision
  - sandbox_boundary_exceeded
```

Allowed loop:

```text
run
verify
criticize
repair
rerun
verify
criticize
brief
```

After the autonomy budget is exhausted, the agent must return to Dan or the designated meeting surface.

## Preservation from PDF

This doc restores PDF sections 10 and 34-35 into first-class package material.
