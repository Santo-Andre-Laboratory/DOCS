---
trigger: model_decision
description: "Research method rules — activated when working on experiments or research tasks"
---

# Research Method

- Every experiment must have 5 fields: Question, Hypothesis, Method, Evidence Plan, Stop/Next Rule
- Create run folders under `runs/YYYY-MM-DD/<program>/<task-id>/`
- Verification is mandatory: outputs exist, hashes match, replay works, invariants pass, claims supported
- Critique is mandatory: check for unsupported claims, overfitting, projection lies, scope drift
- Autonomy budget: max 3 cycles, max 4h wall time, max 30 files changed
- Stop if: verifier fails twice, critic finds high severity, scope changes, missing research hashes
- After budget exhaustion, return to Dan
- Run folder is operational evidence, not the ledger
- candidate_acts/ are proposals, not admitted truth
