# PDF Conformance Correction

## Issue

The preferred PDF uses examples shaped as:

```yaml
logline:
  who: ...
  did: ...
envelope:
  ...
aux:
  ...
```

This is a useful explanatory shape, but it is not the current Lab canon
shape for candidate Acts.

## Current package rule

Candidate Acts in this pack use:

```json
{
  "who": "...",
  "did": "...",
  "this": "...",
  "when": "...",
  "confirmed_by": "...",
  "if_ok": "...",
  "if_doubt": "...",
  "if_not": "...",
  "status": "candidate",
  "research": {},
  "law": {},
  "evidence": {}
}
```

The nine slots are top-level strings. Rich structure lives in AUX top-level
fields such as `research`, `law`, `evidence`, `agent`, `sandbox`, `experiment`,
`registration`, and `externalization`.

## Handling the PDF

- register the PDF as source material by sha256;
- never admit its inline examples as-is;
- derive conforming flat candidate Acts from it;
- if a future canon changes, supersede this correction by Act, not silent edit.
