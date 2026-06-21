# Devin Extension and Environment Policy

Status: environment hardening policy.

## Principle

The development environment should be comfortable, fast, and predictable, but not magical.

## Sources of environment truth

Priority order:

1. repo scripts and lockfiles;
2. Devin blueprint;
3. devcontainer;
4. `.vscode/` workspace settings;
5. documented manual setup;
6. user machine quirks.

## Required environment files

- `AGENTS.md` at repo root;
- `.agents/skills/**/SKILL.md`;
- `devin/blueprints/santo-andre-lab.blueprint.yaml`;
- `.vscode/extensions.json`;
- `.vscode/settings.json`;
- `.devcontainer/devcontainer.json`;
- `mcp/lab.mcp.json`;
- `devin/schedules/*.json` or YAML draft.

## Extension install rule

Recommendations may be committed. Installation remains an operator act unless the environment is sandboxed.

## Hooks rule

No shell hook may be hidden. Hooks must be in reviewed config and should write run evidence.
