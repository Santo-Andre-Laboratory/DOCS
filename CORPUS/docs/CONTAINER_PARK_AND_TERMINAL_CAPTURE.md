Status: audited-addendum
Scope: Santo André Laboratory research method package v2
Owner: Dan / Santo André Laboratory
Last reviewed: 2026-06-14
Source of truth: material source, not semantic authority; admission requires LogLine Act/Gate


# Container Park and Terminal Capture

## Container Park purpose

The Container Park is the execution garden of the Laboratory. It may begin as a directory and terminal convention; it does not need to begin as Kubernetes, cloud orchestration, or a platform.

Initial shape:

```text
container_park/
  base-python-marimo/
    Dockerfile
    requirements.txt
    sandbox_profile.act.yaml
  base-node/
    Dockerfile
    package.json
    sandbox_profile.act.yaml
  base-rust/
    Dockerfile
    Cargo.toml
    sandbox_profile.act.yaml
  local-model/
```

## Sandbox profile

A sandbox profile declares what the agent can do in the run environment:

```text
allowed_commands
network
max_runtime_minutes
max_files_changed
required_outputs
```

A sandbox profile is not a security proof. It is a declared operational boundary. Runtime enforcement must be tested separately.

## Terminal Capture Wrapper

All agent commands should eventually run through:

```bash
./bin/agent-run <agent_id> <experiment_id> -- <command>
```

The wrapper records:

```text
agent_id
experiment_id
sandbox_id
command
start_time
end_time
exit_code
stdout path
stderr path
changed files
git diff hash
run folder path
```

Required outputs:

```text
run.log
terminal.json
command.act.yaml
```

## Boundary

The terminal does not become the ledger. The wrapper makes terminal activity observable.

## Preservation from PDF

This doc restores PDF sections 14-16 into first-class package material.
