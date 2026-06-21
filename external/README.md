# External Dependencies

This directory contains shallow clones of external normative repositories used by the Lab.

## Contents

```text
LogLine-Foundation/
├── canon/         ← logline.receipt.v0 — the canonical receipt mold
└── conformance/   ← schemas, vectors, fixtures, reference verifier
```

## Rule

Do not edit these files directly. They are read-only mirrors for offline reference and conformance testing. To update, re-clone from upstream.

```bash
cd external/LogLine-Foundation
rm -rf canon conformance
git clone --depth 1 https://github.com/LogLine-Foundation/canon.git canon
git clone --depth 1 https://github.com/LogLine-Foundation/conformance.git conformance
rm -rf canon/.git conformance/.git
```

## Relation to Lab

The Lab process contracts in `09_processes/lab/` should be compatible with `logline.receipt.v0` where they define receipt-like records. The conformance suite can be used to verify Lab implementations.
