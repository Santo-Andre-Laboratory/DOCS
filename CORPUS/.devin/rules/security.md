---
trigger: always_on
description: "Security rules for handling secrets, data, and trust surfaces"
---

# Security

- Secrets never go into docs, prompts, candidate Acts, run reports, or screenshots
- External AI sessions cannot receive unredacted sensitive corpus unless approved
- Desktop/IDE hooks must be visible in repo/config and reviewed
- MCP tools grouped as: read-only, local material, candidate-producing, privileged write
- Privileged write MCP tools must be off by default in Desktop sessions
- Approved extensions: language support, formatters, Dev Containers, GitHub Actions, official Devin
- Review required: shell hooks, MCP/agent plugins, cloud connectors, private-file indexers
