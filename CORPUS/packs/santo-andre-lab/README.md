# packs/santo-andre-lab — the Lab Pack and its vectors

Contract: [`../../LAB_PACK.md`](../../LAB_PACK.md). This directory holds the pack
declaration, its templates/workflows/policies/qualifiers/projections, and — first
and most important — its **vectors**.

## Why vectors first (before any SDK)

Canon is survivable because it ships conformance vectors: any engine claiming to
obey canon must judge them correctly. The Lab Pack copies that discipline one
level up. **The SDK does not define the pack; the vectors do. The SDK is whatever
passes them** — exactly as Lab is whatever passes canon's vectors.

```txt
Pack vectors prove interpretation under Canon. They never re-prove Canon.
Canon violations (transport/result/evidence inside the resting Act, bad hashes,
nested slots) belong to LogLine-Foundation/conformance, which this pack IMPORTS,
not duplicates.
```

So judging a fixture is two stages:

1. **Canon stage** — run it through the pinned foundation verifier. Must pass
   canon *before* the pack has any opinion. (Imported, not restated here.)
2. **Pack stage** — apply the pack's interpretation laws (LAB_PACK §13). The
   vectors below assert the pack-stage verdict only.

## Vector format

One JSON file per vector, in `valid/`, `invalid/`, or `ambiguous/`:

```json
{
  "vector": "<name matching the filename>",
  "expect": "valid | invalid | ambiguous",
  "tests": "<which LAB_PACK law(s) — e.g. 'law 10, 12'>",
  "reason": "<one line: why this verdict>",
  "envelope": { "transport": { "sent_to": "…", "channel": "…" } },
  "act":  { "<nine canon slots + pack fields + free AUX>" },
  "acts": [ "<optional: multiple acts for relational tests, e.g. request+result>" ]
}
```

Notes:
- A vector carries `act` (single) **or** `acts` (a list, for relational laws like
  request→result).
- Fixtures use placeholder 64-hex hashes; the pack-stage check is about
  *interpretation* (zeros, hash-vs-name, request-vs-result, on-reel), not about
  recomputing canon hashes.
- `expect: ambiguous` means the honest verdict is a **ghost**, never a false green.

## The seed set

`valid/` register-only zeros · qualified request mints a separate result ·
(envelope routing, workflow determinism — to add with the workflow fixtures).
`invalid/` bare `qualifier=1` · runtime without qualifier · run-hash on a request
Act · (off-reel, type-as-authority, card-without-sent_to, floating names — to add).
`ambiguous/` missing runtime evidence.

This is a seed, not the full suite. Every new pack law earns a vector before it
earns code.
