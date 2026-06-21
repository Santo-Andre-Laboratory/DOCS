# Devin MCP / ACP / Desktop Agent Policy

Status: interface policy.

## MCP

MCP gives compatible agents/IDEs access to tools, resources and prompts. Treat MCP servers as privileged interfaces.

Allowed first MCP surfaces:

- read-only repo/docs search;
- Lab read-only timeline/projection queries;
- run folder browsing;
- scorecard schema lookup;
- source digest lookup.

Review-required MCP surfaces:

- candidate creation;
- gate submission;
- filesystem writes;
- shell execution;
- external APIs;
- credential-backed services.

## ACP

ACP connects coding agents to editor surfaces. Use it to let Lab-native agents operate inside Devin Desktop, but do not let ACP bypass Lab admission.

## Desktop rule

Desktop agent output is material until reviewed. It can become:

- patch proposal;
- report;
- candidate Act;
- evidence reference;
- Ghost candidate;
- no_candidate.

It never becomes admitted consequence by being visible in the IDE.
