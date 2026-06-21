# Devin Desktop / VS Code Customization

Status: Desktop and IDE customization plan.

## Purpose

Make Devin Desktop feel like a purpose-built Santo Andre Lab cockpit, while remaining a safe code editor and agent surface.

## Workspace customizations

This pack includes:

```text
.vscode/extensions.json
.vscode/settings.json
.vscode/tasks.json
.vscode/launch.json
.devcontainer/devcontainer.json
mcp/lab.mcp.json
configs/agent-plugin/plugin.json
```

## Recommended panels

Pin or keep visible:

- Explorer;
- Source Control;
- Problems;
- Testing;
- Terminal;
- Devin tab;
- MCP/Agent tools where available.

## Extension groups

| Group | Why |
|---|---|
| Rust | Lab core |
| Python | audit, scripts, notebooks |
| TypeScript/React | Places/App Park/passport |
| YAML/TOML/JSON | candidate Acts, configs, scorecards |
| Markdown | docs and playbooks |
| Dev Containers | repeatable environment |
| GitHub Actions | CI review |
| Docker | sandbox/container work |
| DVC/Jupyter optional | data/model workflows |

## Agent plugin posture

If Devin Desktop supports VS Code-style agent plugin locations, use `configs/agent-plugin/plugin.json` as the local plugin package. If not, use the same content as the repo source for Skills/MCP/Playbooks.

## Do not install blindly

Extensions, MCP servers and hooks can execute code or send data out. Install/recommend them as workspace configuration, then review before activation.
