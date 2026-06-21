# Santo André Lab Pack v0

> **Material / loaded interpretation, not authority.** This pack is not new
> Canon. It is a loaded interpretation over pinned LogLine Canon. Canon stays
> small; the Pack teaches a Space how to *use* Canon. If a line here disagrees
> with the pinned schema (`logline.receipt.v0`, canon `@2ebed9a`, conformance
> `@389a6b6`, `serde_jcs` / `jcs-rfc8785`), the schema wins.

```txt
Packs do not extend Canon.
Packs extend interpretation under Canon.

Canon defines the Act.
The Pack defines how this house reads, routes, qualifies, runs, and projects Acts.
```

## 0. What is pinned (loaded, never restated)

```txt
canon repo:        LogLine-Foundation/canon          @ 2ebed9a
conformance repo:  LogLine-Foundation/conformance    @ 389a6b6
receipt_version:   logline.receipt.v0
canonicalization:  jcs-rfc8785   (rust: serde_jcs)

tuple_hash    = sha256(jcs(pick 9 slots))
content_hash  = sha256(jcs(all except {id, hashes}))     # the Act's id
envelope_hash = sha256(jcs(envelope except {envelope_hash}))   # transport only
```

## 1. The four rings

### Ring 1 — Foundation Canon (always)

The LogLine Act is the sovereign minimum. Canon owns the nine slots
(`who did this when confirmed_by if_ok if_doubt if_not status` — **all strings**),
`receipt_version`, `json_canonicalization`, the three hashes, the conformance
vectors, the reference verifier, and the forbidden fields. Lab loads, pins,
verifies, and refuses drift.

```txt
No tenth slot. No hidden semantic field. No beautiful example that violates canon.
```

Rich structure does not go *inside* a slot as an object. It goes in additional
top-level/AUX fields, which are included in `content_hash` (the schema sets
`additionalProperties: true`; `content_hash` covers all content except `id` and
`hashes`). The Pack may add fields; it may not pretend they are Canon.

### Ring 2 — Envelope (transport)

The Act is semantic content; the Envelope is transport. **Destination/frequency
is transport, never the Act's body.**

```json
{
  "content": "<LogLine Act>",
  "transport": {
    "sent_by": "<entity / passport / node>",
    "sent_to": "<destination / frequency>",
    "sent_at": "<timestamp>",
    "channel": "<door / channel>"
  },
  "envelope_hash": "<hash>"
}
```

`sent_to` is the destination. It is not guessed by the LLM, not hidden in prose,
not inferred from `this`. The model may help author a candidate; it never secretly
decides the road. **Routing reads the envelope; the router tunes to `sent_to`.**

### Ring 3 — Santo André Pack obligations (when loaded)

The Pack adds no canon slot. It says: in this Space, a candidate is meaningful
only if its extra content fields and envelope satisfy the loaded Pack contract.
**Identity-bearing references are hashes, not floating names** — old Acts must stay
true to the exact Pack/Policy/Workflow they faced.

```json
{
  "pack": "<pack_declaration_hash>",
  "template": "0 | <template_hash>",
  "workflow": "0 | <workflow_hash>",
  "policy":   "0 | <policy_hash>",
  "qualifier":"0 | <qualifier_hash>",
  "runtime":  "0 | <runtime_hash>",
  "run":      "0 | <run_hash>"
}
```

To Canon these are additional content fields (in `content_hash`). To Santo André
they are obligations — part of the admitted Act's identity, not casual metadata.

```txt
qualifier = 0          register-only; no code runs (policy only)
qualifier = <hash>     run this pinned qualifier

runtime   = 0          only valid for register-only
runtime   = <hash>     the runtime that accepts the qualifier

run       = 0          no run yet (a request / pre-run candidate)
run       = <hash>     an execution trace exists (a result Act)

workflow  = <hash>     the envelope travels a declared reel
template  = <hash>     the candidate was produced from a known form
```

### Ring 4 — Free AUX

After Canon and Pack obligations, the author still has room — where people build
their own understanding. **Canon stays minimal, the Pack is opt-in discipline,
AUX stays expressive.**

## 2. Admission, in Santo André

```txt
An admitted LogLine Act is the result of a gated decision under a loaded policy,
optionally followed by a qualified run on a declared runtime.

Entity
→ submits Candidate
→ Candidate is wrapped in an Envelope (declares sent_to)
→ Gate applies policy
→ Runtime may run a qualifier
→ run/evidence hashes are produced when needed
→ Act is admitted, refused, or ghosted
```

An Act is not true because JSON exists. It is true because it passed the gate.

## 3. Qualified runs mint new Acts (append-only)

A qualified run **never fills in or mutates** the original Act.

```txt
request Act:    qualifier=<q_hash>  runtime=<rt_hash>  run=0
result  Act:    cites the request Act
                qualifier=<q_hash>  runtime=<rt_hash>  run=<run_hash>
```

The request and the result have **different `content_hash` values**. A register-only
Act (`qualifier=0, runtime=0, run=0`) is admitted as itself. Any qualified
execution mints a new result/verdict/report Act.

```txt
SDK rule:  qualify() mints.  qualify() never mutates.
```

## 4. Proposed versus applied

A candidate may **propose** its template, workflow, policy, qualifier, runtime,
and destination. The gate records what was **applied**.

```txt
candidate proposes  →  gate validates  →  decision records applied reality
```

A candidate does not choose its own judge. It offers a route; the gate decides
whether that route is legal.

## 5. Register-only is first-class

Some Acts should just be remembered. `qualifier = 0` means register as-is: no
runtime execution, no script, no hidden validator — policy only, and
`runtime = 0`, `run = 0`. A bare `qualifier = 1` must not exist — "run something"
without naming what is the same sin as "the LLM will know."

```txt
qualifier = 0 | <qualifier_hash>     # zero or hash, nothing else
```

## 6. No mandatory type field

Type is inferred, never declared. An Act's kind comes from its path:
`template_hash · workflow_hash · policy_hash · qualifier_hash · runtime_hash ·
run_hash · transport.sent_to`. A card is a card because it was produced by a card
template, sent through a card workflow, addressed to a card frequency, judged by a
card policy — not because a field says `"type":"card"`. **Type is a projection,
never authority.**

## 7. Workflows are reels, not roads

Envelopes travel reels. A Workflow is declared Act material:

```json
{
  "workflow": "santo-andre.workflow.card-play.v0",
  "steps": [
    {
      "name": "draft_candidate",
      "accepts_template": "<template_hash>",
      "policy": "<policy_hash>",
      "qualifier": "0",
      "runtime": "0",
      "from_sent_to": "<card-table_hash>",
      "next_if_ok": "<gate-intake_hash>",
      "next_if_doubt": "<review_hash>",
      "next_if_not": "<refusal_hash>"
    }
  ]
}
```

The runtime does not ask "where should this go?" — it asks "what reel is this
envelope on, and what is the next legal `sent_to`?" Off-reel movement is refused
or ghosted. This is how Santo André prevents open-road agent chaos.

## 8. Templates make well-written Acts by construction

A template protects the author from missing wiring; it does not hide the Act.

```json
{
  "template_id": "<hash>",
  "slots": { "who":"…","did":"…","this":"…","when":"…","confirmed_by":"…",
             "if_ok":"…","if_doubt":"…","if_not":"…","status":"candidate" },
  "required_fields": {
    "pack": "<pack_declaration_hash>",
    "policy": "0 | <policy_hash>",
    "qualifier": "0 | <qualifier_hash>",
    "runtime": "0 | <runtime_hash>",
    "workflow": "<workflow_hash>"
  },
  "default_transport": { "sent_to": "<hash>", "channel": "<door>" }
}
```

Starter deck: `note · candidate · receipt · ghost · finding · visa · passport ·
register_entity · bind_auth_subject · run_opened · run_reported · run_closed ·
workflow_declared · workflow_step · card_registered · card_played ·
academy_observation · pack_imported · pack_enabled · conformance_report`.

## 9. Cards

A Card is not a primitive. A Card is `template + workflow + UI front + admitted play`.

```json
{
  "card_id": "<hash>",
  "front": { "title": "Open a ghost", "prompt": "Describe the unresolved doubt." },
  "back":  { "template": "<ghost-template_hash>", "workflow": "<ghost-workflow_hash>",
             "sent_to": "<ghost-intake_hash>", "policy": "<ghost-policy_hash>",
             "qualifier": "0", "runtime": "0" }
}
```

Playing: `card + human input → candidate → envelope → sent_to → policy → gate →
admitted / refused / ghosted`. The table shows a card as **played only after
admission**. No green UI without ledger truth.

## 10. Pack vectors (first-class, interpretation only)

Canon has conformance vectors; the Pack carries its own. **Pack vectors never
re-prove Canon** — canon violations (transport/result/evidence inside the resting
Act) belong to Foundation conformance, which the Pack *imports*, not duplicates.

```txt
packs/santo-andre-lab/
  pack.act.json
  templates/  workflows/  policies/  qualifiers/  projections/
  vectors/
    valid/    invalid/    ambiguous/
```

```txt
valid/
  register-only-act-has-qualifier-runtime-run-zero
  qualified-request-mints-separate-result-act
  envelope-routes-by-transport-sent_to
  workflow-next-sent_to-is-deterministic
  card-play-produces-envelope-and-candidate

invalid/
  qualifier-one-without-hash
  runtime-without-qualifier
  run-hash-on-original-request-act
  candidate-selects-unregistered-policy
  off-reel-envelope
  type-field-treated-as-authority
  card-without-sent_to
  workflow-with-floating-policy-name

ambiguous/
  unresolved-policy-hash
  conflicting-workflow-versions
  missing-runtime-evidence
  stale-pack-reference
```

The SDK must be forced to satisfy these vectors, the way Lab is forced to
satisfy canon vectors. That is how the Pack becomes survivable, not just
well-written.

## 11. Lenses

Raw ledger is the machine form; humans and agents read through lenses.

```txt
explain(hash) · timeline(entity) · inbox(sent_to) · workflow_run(run_hash)
card_table(workflow_hash) · passport(entity_hash) · pack_status(pack_hash)
academy_training_slice(criteria)
```

```txt
Storage stays hash-pure. Reading happens through lenses. Every lens rebuilds from raw.
Meaning lives in word slots; hashes carry wiring.
If an Act's human slots become hash soup, the template failed.
If the lens cannot make raw readable, the lens failed.
```

## 12. The MAP is a loop, not a pipeline

```txt
Entity
→ Candidate
→ Envelope (sent_to)
→ Gate (policy)
→ Runtime (qualifier → run_hash/evidence when needed)
→ Ledger
→ Projection
→ Lens
→ Academy
→ proposes next Card / Template / Workflow / Qualifier
→ Candidate
```

Every admitted Act may wake the next actor; the radio listens to
`transport.sent_to`. The Academy does not sit at the end — it proposes back into
the same gated loop.

```txt
Act is the only durable semantic truth.
Everything else is projection, index, cache, queue, blob, view, or operational materialization.
```

## 13. Locked law set

```txt
1.  Canon is external, pinned, and sovereign.
2.  Santo André Pack does not extend Canon; it extends interpretation under Canon.
3.  Additional Pack fields are content, not canon slots.
4.  Destination lives in the envelope as transport.sent_to.
5.  Transport is forbidden inside the resting Act.
6.  Evidence/result are forbidden inside the resting Act.
7.  No "the LLM will know" routing.
8.  No mandatory type field; type is inferred by template/workflow/policy/qualifier/runtime/run/sent_to.
9.  qualifier = 0 means register-only.
10. Register-only requires qualifier=0, runtime=0, run=0.
11. Any nonzero qualifier must be a hash.
12. A qualified run mints a new Act; it never mutates the request Act.
13. pack/policy/workflow/template cite hashes, not floating names.
14. A candidate may propose; the gate records what was applied.
15. Workflows are reels, not open roads.
16. Templates make well-written Acts by construction.
17. Pack vectors are first-class.
18. Pack vectors test interpretation, not Canon.
19. Raw is for machines; lenses are for readers.
20. No projection is authority.
21. No runtime writes truth directly.
22. Gate admits; CAS preserves; projections rebuild.
23. The ecosystem is a loop, not a pipeline.
```

## 14. Build order

```txt
LAB_PACK.md
pack-vectors/
SDK_CONTRACT.md
templates/
workflows/
ts-sdk/
python-sdk/
card-table/
academy-reader/
```

The first real proof:

```txt
A card is played through UI
→ candidate minted
→ envelope declares sent_to
→ workflow reel selected
→ gate applies policy
→ register-only admits as itself OR qualified run mints result Act
→ ledger stores admitted Act
→ lens renders
→ Academy reads the cycle
→ Academy proposes next card/template/workflow
→ back to Candidate
```

That is the hardened base. After that, the whole thing can grow without becoming fog.
