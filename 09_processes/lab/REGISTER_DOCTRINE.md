# Register Doctrine

The Lab registers everything, but processes only complete records.

A record may be admitted into Lab memory even when it is vague, partial, contradictory, unconfirmed, or unfinished. Registration preserves reality.

Processing is different. A registered record may activate real infrastructure behavior only when it matches a current Lab process contract.

Therefore:

- Registration needs the Lab slot shape.
- Processing needs a process contract.

## Stable Lab Register Slots

```
who
did
this
when
confirmed_by
if_ok
if_doubt
if_not
status
AUX
```

Each process contract defines how those slots must be filled for that process to run.

A missing field does not make a record invalid as memory. It makes the record inert for the requested process.

## Registration Rule

A record may be registered by arrival.

No completeness check is required for registration. No authority is required for admission. The Lab preserves what arrives.

## Processing Rule

A registered record may activate real infrastructure behavior only when:

1. It matches a current Lab process contract.
2. All required slot rules pass.
3. All required AUX fields exist.
4. The target infrastructure is available.
5. The idempotency rule passes.

If these are not true, the record remains registered but inert.

## Content, Envelope, and Hash

The Lab distinguishes between **content** and **envelope**.

- **Content** defines the substantive object: an experiment, a worker request, evidence, a memory register.
- **Envelope** defines how that content is carried, scheduled, routed, retried, or notified.

A content record receives a `content_hash`.

An envelope record receives its own `envelope_hash` and cites the target content by `target_content_hash`.

Neither mutates the other.

## Composition Rule

The Lab composes by registering new records that cite prior records by hash.

Wrapping, scheduling, routing, retrying, notifying, or evidencing another record creates a new record. It does not mutate the original.

If the original content must be changed, the Lab registers a new content record with a new content hash.
