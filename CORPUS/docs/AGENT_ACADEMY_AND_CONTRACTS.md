Status: audited-addendum
Scope: Santo André Laboratory research method package v2
Owner: Dan / Santo André Laboratory
Last reviewed: 2026-06-14
Source of truth: material source, not semantic authority; admission requires LogLine Act/Gate


# Agent Academy and Contracts

## Purpose

The Agent Academy is the formation system for agent contracts. It is not a prompt library.

Every agent that works inside the Laboratory must have:

- role;
- mission;
- inputs;
- outputs;
- allowed actions;
- forbidden actions;
- sandbox profile;
- scorecard;
- handoff format;
- failure behavior.

## Initial roles

| Role | Function | Must not do |
|---|---|---|
| Dan | Principal Investigator, admission/direction holder | Become the task queue. |
| Chief of Staff | Converts direction into executable research cards | Execute work before cards exist. |
| Research Agent | Defines question, hypothesis, method, variables | Treat vague curiosity as an experiment. |
| Builder Agent | Implements or runs the bounded experiment | Admit truth or expand scope silently. |
| Local Model Agent | Performs cheap bounded inference | Bypass scorecards or Gate. |
| Verifier Agent | Checks run folder, hashes, invariants, evidence | Close the experiment. |
| Critic Agent | Attacks unsupported claims, projection lies, drift | Replace Dan's decision. |
| Reporter Agent | Produces Daily Brief from verified/criticized material | Treat the brief as evidence. |
| Archivist Agent | Closes run folders and references | Rename traces as ledger. |

## Contract rule

An agent contract is a LogLine candidate Act with rich contract details in AUX. The contract does not become active because a file exists. It becomes active only if admitted.

## Minimum contract fields

```text
role
mission
inputs
outputs
allowed_actions
forbidden_actions
sandbox_profile
scorecard
handoff_format
failure_behavior
expiry_or_review_rule
```

## Preservation from PDF

This doc restores PDF sections 11-13 into first-class package material.
