# Security and Trust Policy for the AI Code Lab

Status: security policy draft.

## High-risk surfaces

- Devin MCP access;
- Devin Web sessions;
- Devin Desktop / VS Code extensions;
- local MCP servers;
- ACP agents;
- shell hooks;
- model tools;
- run folders containing private data;
- screenshots and UI captures;
- embedding/training pipelines;
- qualifier execution;
- cloud schedules and automations.

## Rules

1. Secrets never go into docs, prompts, candidate Acts, run reports or screenshots.
2. MCP servers are privileged tools, not harmless context.
3. Extensions/plugins may run code; install only reviewed ones.
4. Automation must have budget, scope, owner and kill switch.
5. External AI sessions cannot receive unredacted sensitive corpus unless explicitly approved.
6. Desktop/IDE hooks must be visible in repo/config and reviewed.
7. No schedule may create external consequences without explicit review.
8. No agent may expand its own permissions.

## Extension policy

Approved by default:

- language support extensions needed for Rust, Python, TypeScript, Markdown, YAML;
- formatters/linters;
- Dev Containers;
- GitHub Actions visibility;
- official Devin extension where installed by the operator.

Review required:

- any extension with shell hooks;
- any MCP/agent plugin;
- any cloud connector;
- any extension that indexes private files;
- any extension that transmits source code externally.

## MCP policy

MCP tools should be grouped as:

- read-only context;
- local material operation;
- candidate-producing operation;
- privileged write operation.

Privileged write tools must be off by default in Desktop sessions unless the task explicitly requires them.
