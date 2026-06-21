# Lab Production Runbook — From First Week to Always On

This document answers two questions that naturally follow the Lab Clock design:

1. Where do experiments live permanently? (GitHub.)
2. How do we move from a one-week setup sprint to a clock and executor that never stop?

## 1. Experiments and GitHub

### The permanent home

The canonical source of truth for the Lab is `logline_acts` in Supabase. But the **repositories, code, playbooks, documentation, and experiment artifacts** are stored in GitHub under the `Santo-Andre-Laboratory` organization.

Every experiment run by the executor should, at minimum, produce:

- A `memory-register` or `evidence-closure` act in `logline_acts`.
- A commit or PR in the relevant GitHub repository (if the experiment touched code, docs, or data).
- A run folder under `~/.lab/runs/<act-hash>/` with logs, outputs, and intermediate artifacts.

### Do we need a GitHub App?

Short answer: **not for the MVP**. A GitHub App is useful, but it is not a hard dependency.

| Approach | Cost | Complexity | Best for |
|---|---|---|---|
| GitHub App with webhooks | Free tier exists | Medium | High-volume, real-time events |
| Repository webhook pointing to local tunnel | Free | Low-Medium | Lab box has public IP/tunnel |
| Local bridge polling GitHub API | Free | Low | MVP, low volume |
| GitHub Actions cron job that emits Lab acts | Free (public repos) | Low | Scheduled external triggers |
| Manual `git push` from executor | Free | Lowest | First experiments |

For the first week and the first "always-on" phase, we recommend:

1. **Manual `git push` from the executor** — the Devin session ends by committing any file changes and pushing to GitHub.
2. **Local GitHub bridge polling the API** — every few minutes, read PRs/issues for the watched repos and write `memory_register` acts to the ledger.
3. **Delay a GitHub App until volume justifies it** — when the Lab is processing more than ~50 GitHub events per hour, a GitHub App becomes cheaper than polling.

### GitHub storage policy

- **One repo per experiment lineage** when an experiment produces reusable code or data.
- **The `Meu-Lab` repo** holds the ontology, documentation, processes, and the `lab` CLI source.
- **The `LogLine-Foundation` fork** holds the canon and conformance schema.
- **Experiment repos** are created only when an experiment graduates from a single act to a long-running research object.
- **Never commit secrets** — only the `lab` CLI holds Supabase credentials; bridges hold their own tokens in `~/.lab/bridge.env`.

### GitHub App design (future)

When we do create a GitHub App:

- Name: `lab-ingress` or `santo-andre-lab-bot`.
- Permissions: `Issues` (read), `Pull requests` (read), `Actions` (read), `Contents` (read), `Metadata` (read).
- No write permissions initially. The App only registers events; the executor commits via local `git` using the box's own credentials.
- Webhook URL: either a public endpoint (e.g., Cloudflare tunnel to the Lab box) or a small cloud relay that writes to a queue the Lab box polls.
- Webhook events: `pull_request`, `issues`, `issue_comment`, `pull_request_review_comment`, `workflow_run`.
- Each event becomes a `memory_register` act with `did=github_event` and a link to the payload.

## 2. First Week → Always On

### The dream

> Week 1: we build the calendar for week 2. When week 2 starts, the Lab executes it automatically. The clock and executor run day and night.

This is the goal. The path is staged.

### Phase 0: Today (current state)

- `lab clock tick|daemon|backfill` works.
- `lab executor run|daemon` works in MVP form.
- The `queued` act is written to the ledger.
- The executor invokes `devin -p`.

### Phase 1: Harden the clock (week 1, day 1-2)

Make the clock run as a system service that survives reboot and sleep.

On macOS, use a `launchd` LaunchAgent:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.minilab.lab-clock</string>
    <key>ProgramArguments</key>
    <array>
        <string>/Users/ubl-ops/.cargo/bin/lab</string>
        <string>clock</string>
        <string>daemon</string>
        <string>60</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
    <key>StandardOutPath</key>
    <string>/Users/ubl-ops/.lab/logs/lab-clock.log</string>
    <key>StandardErrorPath</key>
    <string>/Users/ubl-ops/.lab/logs/lab-clock.log</string>
</dict>
</plist>
```

Load it:

```bash
launchctl load ~/Library/LaunchAgents/com.minilab.lab-clock.plist
```

The clock should:

- Use `tick_seconds=60` by default.
- Write its own `heartbeat` act every hour.
- Detect long sleeps (laptop closed) and backfill missed beats on wake.

### Phase 2: Harden the executor (week 1, day 3-4)

Make the executor run as a separate LaunchAgent:

```xml
<!-- com.minilab.lab-executor.plist -->
<array>
    <string>/Users/ubl-ops/.cargo/bin/lab</string>
    <string>executor</string>
    <string>daemon</string>
    <string>10</string>
</array>
```

The executor should:

- Respect a daily ACU budget stored in `~/.lab/budget.json`.
- Refuse to run if budget is exhausted, writing a `budget_exhausted` Ghost record.
- Retry failed items with exponential backoff (leave them in queue, move to `~/.lab/retries/`).
- Write a `done` or `ghost` act after each run.
- Use `devin --print` with a timeout; kill sessions that exceed `aux.timeout_minutes`.

### Phase 3: Build the first calendar (week 1, day 5-7)

Create scheduled acts for week 2:

```bash
lab emit schedule_target "morning-brief-2026-06-30" \
  '{"target_process":"activate.projection_build.v1","playbook_macro":"!lab_morning_brief","idempotency_key":"lab-256/morning-brief/2026-06-30","box":"lab-256","acu_limit":2.0,"status":"scheduled"}' \
  --status scheduled
```

Then set the correct `when`:

```bash
lab send schedule_target "morning-brief-2026-06-30" \
  --to lab-256 --status scheduled
# (or emit with a future when via a small helper)
```

A helper will be needed:

```bash
lab schedule --at "2026-06-30T09:00:00Z" --process activate.projection_build.v1 --playbook "!lab_morning_brief" --this "morning-brief-2026-06-30"
```

This writes a `schedule_target` act with the correct future `when`.

### Phase 4: First always-on week (week 2)

- Clock and executor LaunchAgents are loaded.
- The calendar is fully populated.
- Every morning at 09:00 UTC, the Lab produces a morning brief.
- Every Sunday at 18:00 UTC, the Lab produces a weekly synthesis.
- Every PR or issue event creates a `memory_register` act, which may or may not trigger a Devin session depending on completeness and budget.
- Humans review the ledger, not the automations.

### Phase 5: Scale to multiple boxes

- `lab-256` (bench) runs experiments and development.
- `lab-512` (engine) runs heavier executor loads.
- `lab-8gb` (capital) runs the canonical clock and admission gate.
- Each box's clock only enqueues acts whose `aux.box` matches it.
- The capital clock writes a `heartbeat` act that other boxes use to detect authority.

## 3. Safety rules for 24/7 operation

### Budget ceiling

Every scheduled act must declare `aux.acu_limit` (estimated ACU cost). The executor refuses to run if the remaining daily budget would be exceeded. The default daily budget is stored in `~/.lab/budget.json`:

```json
{
  "daily_acu_max": 50.0,
  "reset_hour_utc": 0,
  "spent_today": 0.0,
  "last_reset": "2026-06-21T00:00:00Z"
}
```

### Rate limiting

- No more than one Devin session per minute per box by default.
- No more than `aux.max_per_day` executions of the same `idempotency_key` pattern.
- Backpressure: if the queue exceeds 100 items, the clock writes a `backpressure` act and stops enqueuing until the queue shrinks.

### Ghost records

Any failure that prevents an act from being honored must produce a Ghost record:

- `missed_beat` — box offline or clock failure.
- `incomplete_target` — target act missing required fields.
- `budget_exhausted` — ACU budget exceeded.
- `executor_failed` — Devin session failed or timed out.
- `queue_overflow` — backpressure limit reached.

### Human kill switch

A file `~/.lab/PAUSE` stops the executor from starting new Devin sessions. The clock continues running. When removed, the executor resumes. This is a local, human-controlled circuit breaker.

```bash
touch ~/.lab/PAUSE   # pause all execution
rm ~/.lab/PAUSE      # resume
```

### Idempotency

Every scheduled act must have a stable `aux.idempotency_key`. The clock uses this to avoid duplicate queue entries. The executor uses it to avoid duplicate runs.

## 4. Monitoring the always-on Lab

Use these commands for daily checks:

```bash
lab clock now                    # verify clock time
lab queue                        # see pending work
lab tail 20                      # last ledger activity
lab read logline_acts?did=eq.heartbeat&order=inserted_at.desc&limit=5
lab read logline_acts?did=eq.ghost&order=inserted_at.desc&limit=20
```

A simple dashboard can be built from these queries in the future.

## 5. GitHub integration evolution

| Week | GitHub integration |
|---|---|
| 1 | Executor commits/pushes manually at the end of each session. |
| 2 | Local `github-bridge` polls API every 5 minutes. |
| 3 | GitHub webhook via Cloudflare tunnel or small relay. |
| 4+ | GitHub App for high-volume, fine-grained events. |

The rule is: **never let GitHub become the scheduler**. GitHub only emits events that the Lab registers as memory. The clock decides when (and if) to act on them.

## Summary

- Experiments live in GitHub repos, but truth lives in `logline_acts`.
- A GitHub App is optional; polling and manual pushes are enough for a long time.
- The first week is about building the calendar and hardening the services.
- After that, the clock and executor run continuously, with budgets, rate limits, Ghost records, and a human pause switch as safeguards.
- The dream is achievable: a self-running Lab whose calendar is prepared one week in advance and executed without interruption.
