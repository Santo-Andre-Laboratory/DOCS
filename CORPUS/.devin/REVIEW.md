# Devin Review Rules — Santo André Laboratory

When reviewing PRs in this repo, check for:

## Mandatory checks

1. **No fake green** — Claims of success must have evidence. Status tags must match reality.
2. **No invented wiring** — Do not accept references to systems, connections, or names that don't exist in the repo. Cross-reference `ECOSYSTEM.md` for accurate naming.
3. **No secrets** — Reject any PR that introduces secrets, credentials, or API keys in docs, prompts, or code.
4. **No auto-admit** — Reject PRs that claim to admit Acts or bypass the Gate.
5. **Canon integrity** — The 9-slot LogLine Act structure must not be altered. No tenth slot, no hidden semantic field.

## Documentation PRs

- Status tags must be accurate: `[built]`, `[partial]`, `[missing]`
- References to files/commands must exist and work
- Superseded docs must be clearly marked
- Planned state must be separated from verified state

## Code PRs

- Must include rollback path and verification method
- Must not modify pinned canon
- Must not extend permissions without review
- Run commands must actually be run, not just claimed

## Research PRs

- Experiment cards must have: Question, Hypothesis, Method, Evidence Plan, Stop/Next Rule
- Run folders must follow `run_folder_standard/RUN_FOLDER_STANDARD.md`
- Candidate Acts must reference required research hashes
- Reports must not be stronger than evidence

## Key source docs

- `AGENTS.md` — Lab rules and forbidden actions
- `ECOSYSTEM.md` — System map with accurate status tags
- `LAB_PACK.md` — The four rings (Canon, Envelope, Pack obligations, Free AUX)
- `docs/security/SECURITY_AND_TRUST_POLICY.md` — Security rules
