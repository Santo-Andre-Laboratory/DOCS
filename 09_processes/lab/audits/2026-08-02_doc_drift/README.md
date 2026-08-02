# Doc Drift Audit — 2026-08-02

Audit of `Santo-Andre-Laboratory/DOCS` @ `958b9ec` against the current process layer
(`00_STRUCTURE.md`, `12_TERMINOLOGY_TRANSITION.md`, `09_processes/lab/PROCESS_CATALOG.md`).

**No documentation was modified.** Every finding is registered as a `activate.memory_register.v1`
record here first, per `REGISTER_DOCTRINE.md`. One `activate.evidence_closure.v1` record attaches
the evidence for the confirmed subset.

## Findings

| ID | Drift class | Severity | Subject | Closure |
|---|---|---|---|---|
| DA-001 | deprecated process referenced as active | high | `CURRENT_RUNNABLE_PROCESSES.md` lists `activate.devin_session.v1` as Runnable Now; omits `activate.route_to_devin.v1` | confirmed |
| DA-002 | verified vs planned state | high | Ledger project `ipfbjwhnhgbxoynqmfxz` is `INACTIVE`; `logline_acts` / `lab_log` unverifiable | registered only |
| DA-003 | invented / unresolvable wiring | high | `15_LAB_CLOCK.md`, `HANDOFF.md`, `14_LAB_ACP_AGENT_PLAN.md` cite `crates/lab-clock/*`, `cli/src/main.rs`, `CORPUS/configs/launchd/*` — none exist | confirmed |
| DA-004 | stale claim | medium | CLI described as 1684 / ~3200 lines; only inspectable artifact has 4116 | confirmed |
| DA-005 | stale claim | medium | `00_STRUCTURE.md` claims 309 files and "sem lixo"; tree has 313 files and `test_hello.txt` | confirmed |
| DA-006 | deprecated process referenced as active | medium | `devin-session.*` examples unmarked; `composition-by-hash.md` calls `route-to-devin.v1` a future version | confirmed |
| DA-007 | claim without evidence | medium | `HANDOFF.md` "Tested: ... all respond correctly" with no artifact, log, or evidence record | registered only |

## Records

| File | `content_hash` |
|---|---|
| `da-001.memory-register.act.json` | `eb57ae6a49817ae73c2d6e6081dfbe2f18d258e7d79fc50f5235621b28f0960e` |
| `da-002.memory-register.act.json` | `487490c61d6126f3d214ec94d15dd88695417e9b3dc1feeaae285a43c06320d8` |
| `da-003.memory-register.act.json` | `63bd71fd63c489c30263d762aca0d16ad2cccf8f60661fc3f971dbd1ecdaee3d` |
| `da-004.memory-register.act.json` | `689d04d2ce3ede764def3039ddc85631f5d51ec23caed3e7c497a55496b4f847` |
| `da-005.memory-register.act.json` | `a15fa95c1fe455cc16098a8761126783b3e9e8f06c93e0fb5ea4c666cd237d3e` |
| `da-006.memory-register.act.json` | `1ad321f0cc5b0dc9215307c5c9ba70a3829903441617240f195f6abbee362e64` |
| `da-007.memory-register.act.json` | `073e8c597de998b8441ef5b1652d79effabe8c45478c623c842f7c6e11f39a9c` |
| `evidence-closure.act.json` | `0c93f21684b77cec0f35fd42c387150e31fd20df2cea1c3171d29259fdd6e36c` |

All eight are `logline.receipt.v0`, JCS-RFC8785 + sha256, verified with the mirrored reference
verifier:

```bash
for f in 09_processes/lab/audits/2026-08-02_doc_drift/*.act.json; do
  node external/LogLine-Foundation/conformance/tools/verify-receipt.mjs "$f"
done
# -> "receipt OK" for all 8
```

## Evidence used

- `DOCS` @ `958b9ecd01c528280adea12697216a6f0aa4ee5f` (`git ls-files`, `rg`, per-file sha256).
- `danvoulez/lab-cli` @ `6e3a31689dd0f8955875cbb4b88bb38bc6ef54b8` — tree listing and `src/main.rs`
  (4116 lines, sha256 `ab2497ea…`), fetched read-only via the GitHub API.
- Supabase MCP `list_projects`: `ipfbjwhnhgbxoynqmfxz` (`santoandre.database`) status `INACTIVE`;
  `execute_sql` and `list_tables` failed with connection timeout. No write, restore, or unpause
  was attempted.

## Unknowns / no evidence

- Whether `public.logline_acts` exists, its row count, and whether legacy `public.lab_log` is still
  present (migration `2026-06-21_drop_legacy_lab_log.sql` is marked *Pending*) — ledger offline.
- `13_DEVIN_WEB_LAB_INTEGRATION.md`: "19 notes currently exist, mostly ActGraph-era" — the knowledge
  listing returned HTTP 403 for this session, so the claim is neither confirmed nor refuted.
- The local artifacts `~/cli/src/main.rs`, `~/.lab/queue/`, `~/.lab/budget.json` are outside any
  repository and were not inspectable.

## Not drift

Remaining `ActGraph` mentions in active docs (`00_STRUCTURE.md`, `12_TERMINOLOGY_TRANSITION.md`,
`13_…`, `15_…`, `HANDOFF.md`) are historical references or era mappings, which
`12_TERMINOLOGY_TRANSITION.md` explicitly permits. Draft catalog entries `projection-build.v1` and
`external-effect-airlock.v1` have no contract file, which matches their `Draft` status.

## Next action

Human decision on each finding. No doc rewrite should happen before the corresponding record is
reviewed; the ledger write of these records is blocked until the evidence store is reachable.
