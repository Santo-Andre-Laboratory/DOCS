# Example: Memory Register — Raw Import

## Context

A raw log line arrives from an external system. No process is requested.

## Record

```yaml
who: unknown
did: observed
this: "User reported timeout on checkout page at 14:03 UTC"
when:
  registered_at: 2026-06-21T14:05:00Z
confirmed_by: none
if_ok:
if_doubt:
if_not:
status: registered
AUX:
  source: external_support_ticket
  raw_payload: "Ticket #48291: checkout timeout, 14:03 UTC, user agent Mozilla/5.0..."
  tags:
    - timeout
    - checkout
    - production
```

## Evaluation

- `who`: weak — unknown source.
- `did`: descriptive — `observed` is any verb.
- `this`: descriptive — plain text, not a hash or path.
- `when`: `registered_at` present.
- `confirmed_by`: none.
- `if_ok`, `if_doubt`, `if_not`: empty (allowed for memory).
- `status`: registered.
- `AUX`: no required fields for memory register.

## Result

```json
{
  "registered": true,
  "processable": true,
  "requested_process": "activate.memory_register.v1",
  "missing_fields": [],
  "next_status": "registered"
}
```

## Note

This record is inert for all other processes. It may be linked to later when a human operator opens a repair task or a worker investigates the timeout.
