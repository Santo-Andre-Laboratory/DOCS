---
trigger: always_on
description: "LogLine Canon and Lab boundary rules"
---

# Canon Boundary

- The LogLine Act has exactly 9 flat string slots: `who did this when confirmed_by if_ok if_doubt if_not status`
- Plus top-level AUX fields and 3 hashes: tuple_hash, content_hash (= id), envelope_hash
- Canonicalization: JCS (RFC 8785) + SHA-256
- No tenth slot — no hidden semantic field
- Rich structure goes in AUX fields, not inside slots as objects
- Canon is loaded, never restated — the pinned schema wins
- Devin output is always candidate until it passes the Gate
- Only the Gate admits consequence — no body, agent, or session admits
