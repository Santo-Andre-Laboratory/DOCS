# Lab Clock

## The single sentence

> The Lab Clock is a UTC-synchronized ruler that slides over `public.logline_acts` and, at every tick, places the acts whose scheduled time has arrived into a local execution queue. It never executes them itself; it only guarantees admission to the queue at the chosen instant.

## Why this matters

Devin Web Automations and Scheduled Sessions are expensive because they run on cloud time: a session or automation is always awake, polling external services, waiting for events. The Lab Clock reverses this: the schedule is stored in our own ledger as ordinary LogLine acts, and a small local process (`lab clock`) wakes only to advance the ruler. Execution happens on the local machine, on demand, in the cheapest Devin surface (Devin Desktop / CLI headless).

This design is inherited from the ActGraph Clock (`ubl-ops/ActGraph/crates/actgraph-clock`), which treated the clock as a deterministic metronome that emits *beats* (LogLine candidates) without ever admitting them as truth. The Lab Clock does the same: it reads scheduled acts from the ledger and emits them into a local queue. Truth is still produced by the executor and written back to the ledger.

## Metaphor: the ruler

Imagine a transparent ruler engraved with UTC seconds. It lies flat over the Supabase table. Every second, the ruler advances one tick. Where the ruler touches an act whose `when` field equals the current UTC instant, that act is picked up and placed in the execution queue.

The ruler does not:

- execute the act;
- wait for the act to finish;
- retry or reschedule the act;
- mutate the act.

The ruler only:

- observes the current UTC instant;
- selects acts whose `when` is at or before that instant and whose status is `scheduled`;
- marks them as `queued` (a new act, not a mutation);
- leaves them for an executor to consume.

## What a scheduled act looks like

A scheduled act is a normal LogLine receipt with a future `when`:

```json
{
  "who": "lab-256",
  "did": "schedule_target",
  "this": "daily-morning-brief-2026-06-22",
  "when": "2026-06-22T09:00:00Z",
  "confirmed_by": "lab-clock",
  "if_ok": "route to execution queue; executor will run playbook",
  "if_doubt": "queue as ghost if target is incomplete",
  "if_not": "missed beat; open missed-beat ghost",
  "status": "scheduled",
  "aux": {
    "target_content_hash": "...",
    "target_process": "activate.projection_build.v1",
    "playbook_macro": "!lab_morning_brief",
    "idempotency_key": "lab-256/morning-brief/2026-06-22",
    "acu_limit": 2.0,
    "box": "lab-256"
  }
}
```

The `did` can be:

- `schedule_target` — a temporal envelope over an existing content record;
- `github_event`, `linear_event`, `slack_event`, `webhook_event` — external events registered as memory;
- `route_to_devin` — an envelope already ready to execute;
- `memory_register` — a raw observation that may become scheduled later.

## The execution queue

The queue is local to the machine. It is a simple ordered list kept in `~/.lab/queue/`. Each entry is a copy of the queued act plus a `queued_at` timestamp and the current UTC instant at which it was admitted.

```text
~/.lab/queue/
  2026-06-22T09:00:00Z-<content_hash>.json
  2026-06-22T09:00:00Z-<content_hash>.json
```

The queue is not truth. It is a local projection. If the machine dies, the queue can be rebuilt from the ledger by re-running the ruler over past `when` values.

## The executor

The executor is a separate process that consumes from the queue. It can be:

- `devin -p "..."` (headless CLI session);
- `lab worker run --hash <hash>` (a local worker);
- `lab-acp` (a custom ACP agent running inside Devin Desktop).

The executor:

1. Pops the next item from the queue.
2. Reads the target act from `logline_acts`.
3. Checks completeness (field rules, process contract, required AUX).
4. If complete, runs the playbook/process.
5. Writes the result back to `logline_acts` as `evidence-closure` or `memory-register`.
6. If incomplete, writes a Ghost record and marks the original act as `ghost`.
7. If the executor fails or the budget is exhausted, leaves the act in the queue for retry with backoff.

The clock never waits for the executor. The clock advances on UTC time. If the executor is slow, the queue grows; if the executor is fast, the queue stays empty. The clock is the metronome, not the musician.

## Clock process: `lab clock`

### Commands

```bash
lab clock tick          # one tick: read ledger, queue due acts
lab clock daemon        # run tick every second, forever
lab clock run --hash <hash>   # manually queue a specific act
lab clock backfill --from <time> --to <time>  # rebuild queue from past
lab clock now           # print current UTC instant in RFC3339
```

### Configuration

```bash
~/.lab/clock.env
  SUPABASE_URL=
  SUPABASE_SERVICE_KEY=
  LAB_BOX_ID=lab-256
  TICK_SECONDS=1
  QUEUE_DIR=~/.lab/queue
  MAX_FUTURE_SECONDS=86400
```

### Algorithm per tick

```text
now = utc_now_rfc3339()
due = SELECT * FROM logline_acts
      WHERE did IN ('schedule_target', 'route_to_devin', 'github_event', 'linear_event', 'slack_event', 'webhook_event')
        AND when <= now
        AND aux.status = 'scheduled'
        AND (aux.box IS NULL OR aux.box = LAB_BOX_ID)
      ORDER BY when ASC

for each act in due:
    if act.aux.idempotency_key already in queue or already executed:
        continue
    write a new 'queued' act to logline_acts:
        who=LAB_BOX_ID
        did=queued
        this=act.content_hash
        when=now
        status=queued
        aux={original_hash, original_when, executor, queue_path}
    append act to local queue file
```

### Guarantees

- **UTC synchronization:** the clock uses `SystemTime` and the Howard Hinnant civil-date math (already in `lab` CLI). It never sleeps more than one tick.
- **No mutation:** every state change is a new LogLine act (`scheduled` → `queued` → `executing` → `done`/`ghost`).
- **Idempotency:** an act is queued only once per `idempotency_key`.
- **Honest drift:** if the clock is late, it catches up by reading all `when <= now` acts, not just the current instant.
- **No execution:** the clock does not call Devin, run workers, or write files. It only enqueues.

## Clock vs. scheduler

In the old design, the scheduler both decided *when* and *who* would execute. In the Lab Clock, these are split:

| Responsibility | Clock | Executor |
|---|---|---|
| Track UTC time | yes | no |
| Read ledger | yes | yes |
| Select due acts | yes | no |
| Mark acts as queued | yes | no |
| Run playbooks | no | yes |
| Write results back | no | yes |
| Check completeness | no | yes |
| Handle budget | no | yes |

This separation is what keeps the clock synchronized with UTC. It does not wait for slow playbooks.

## Relation to the Lab ACP agent

The Lab ACP agent is one possible executor. When the clock enqueues an act, the executor can be:

```bash
# Simplest
lab clock daemon &
lab executor daemon &   # consumes queue and runs `devin -p`

# Or, with ACP
lab clock daemon &
lab-acp executor        # consumes queue and runs as ACP agent inside Devin Desktop
```

The ACP agent is the richer executor because it can stream progress back to the Devin Desktop UI. The clock is the same regardless.

## Honest drift and missed beats

If a box is offline when beats are due, the clock catches up on restart by reading all `when <= now` acts. The executor then processes them. For each missed beat that cannot be honored, the executor writes a `memory-register` Ghost record:

```json
{
  "who": "lab-256",
  "did": "missed_beat",
  "this": "<original_hash>",
  "when": "<utc_now>",
  "status": "ghost",
  "aux": {
    "reason": "box offline",
    "original_when": "<original_when>"
  }
}
```

The clock never silently drops beats. The ledger always knows what happened.

## Backpressure

If the queue grows faster than the executor can consume, two limits apply:

1. **Queue size limit:** after `MAX_QUEUE_SIZE` items, the clock stops enqueuing new due acts and writes a `memory-register` backpressure record.
2. **ACU budget:** the executor refuses to start a Devin session if `aux.acu_limit` would exceed the remaining daily budget.

Both are material records, not silent failures.

## Files

- `crates/lab-clock/src/lib.rs` — deterministic UTC time and ruler logic.
- `crates/lab-clock/src/time.rs` — `UtcInstant` from ActGraph Clock.
- `crates/lab-clock/src/ruler.rs` — selects due acts and emits queue entries.
- `cli/src/commands/clock.rs` — `lab clock` CLI commands.
- `cli/src/commands/executor.rs` — `lab executor` commands.
- `CORPUS/configs/lab-clock.env.template`
- `CORPUS/configs/launchd/com.minilab.lab-clock.plist`
- `CORPUS/configs/launchd/com.minilab.lab-executor.plist`

## Phases

### Phase 1: Clock MVP

- Port `UtcInstant` from ActGraph Clock.
- Implement `lab clock tick` and `lab clock daemon`.
- Queue due acts as local files.
- Write `queued` records to `logline_acts`.

### Phase 2: Executor MVP

- Implement `lab executor run` (one-shot) and `lab executor daemon`.
- Consume queue and invoke `devin -p` with the right playbook.
- Write results back to `logline_acts`.

### Phase 3: Bridges

- `lab github-bridge` writes GitHub events to the ledger as `memory_register`.
- `lab linear-bridge` writes Linear events.
- `lab slack-bridge` writes Slack messages.
- `lab webhook` listens on port 7000.
- None of these execute; they only register.

### Phase 4: ACP agent

- Build `lab-acp` as an ACP agent.
- Register in Devin Desktop registry.
- Use it as an executor for interactive sessions.

## Success criteria

1. `lab clock daemon` keeps a local UTC ruler synchronized.
2. Every act whose `when` is due enters `~/.lab/queue/` exactly once.
3. The executor runs the act and writes a result act back to `logline_acts`.
4. No Devin Web Automation or Scheduled Session is needed for routine Lab work.
5. The system survives offline periods: missed beats are caught up or Ghost-recorded.

## Current implementation status

Implemented in the `lab` CLI (`cli/src/main.rs`):

- `lab clock now` — print current UTC RFC3339 time.
- `lab clock tick` — one-shot ruler pass; read due scheduled acts from `logline_acts`, write `queued` records, populate `~/.lab/queue/`.
- `lab clock daemon [tick_seconds]` — background loop (default 60s).
- `lab clock backfill --from <RFC3339> --to <RFC3339>` — recover missed beats from a window.
- `lab queue [n]` — list local queue files.
- `lab executor run` — pop one queue item and run `devin -p <prompt>`.
- `lab executor daemon [poll_seconds]` — background loop consuming the queue.

The `clock` module is a zero-dependency port of `actgraph-clock` UTC time utilities.

### Known limitations

- `lab executor` currently passes the playbook macro literally in the `devin -p` prompt. Macros like `!lab_read_first` only expand inside Devin Web; for headless Devin CLI or ACP, the executor should resolve the playbook content locally or use a direct prompt. This is acceptable for the MVP and will be fixed when the ACP agent is built.
- The clock stores local state in `~/.lab/clock.state.json`. This is a projection, not truth, and can be rebuilt by backfilling.
- The executor does not yet write a `done` or `ghost` record itself; it relies on the Devin session to write the result act.

## Open decisions

1. Should the clock run on every box, or only on a designated scheduler box?
2. Should the executor be a single process, or one per box?
3. How do we prevent two boxes from queueing the same act? (Use `aux.box` or a distributed lock?)
4. Should the queue be in files, SQLite, or a small local db?
5. How do we express repeating schedules: RRULE in `aux`, or pre-expanded acts?
