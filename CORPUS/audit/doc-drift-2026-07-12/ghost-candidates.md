# Ghost Candidates — Doc Drift Audit 2026-07-12

These items cannot be resolved from the DOCS repo alone. They require external
verification (ledger query, infra/HTTP check, or human knowledge) before they can
be closed as evidence or confirmed as drift. Per `no-fake-green`, they are
preserved as uncertainty and MUST NOT be "fixed" by inventing answers.

All ghosts: `status: ghost` · `if_doubt: escalate_to_dan`.

---

## GHOST-001: CORPUS repo status

**Claim:** `ECOSYSTEM.md:102` — org repos "(CORPUS, ATLAS) … [built]".

**Observed:** `gh api repos/Santo-Andre-Laboratory/CORPUS` → HTTP 404. Org repos are
`ATLAS`, `AUTOMATION`, `DOCS`, `PROJECTIONS`. CORPUS content now lives at `DOCS/CORPUS/`.

**Resolution requires:** Owner confirmation — renamed, deleted, folded into DOCS, or permission-restricted.

---

## GHOST-002: Hash `c0551d65…` admission status

**Claim:** `ECOSYSTEM.md:90` — "Research Profile + 10 fronts + 4 lanes — admitted (`c0551d65…`). [built]".

**Observed:** `grep -rn "c0551d65"` → only in `ECOSYSTEM.md` itself; no `.act.json` carries it.

**Resolution requires:** Query `logline_acts` for `content_hash LIKE 'c0551d65%'`.

---

## GHOST-003: `minilab.work` surfaces not serving

**Claim:** `ECOSYSTEM.md:75` — record-an-act + live feed "live on `passport.minilab.work`";
`06_CLI_FOUNDERS_GUIDE.md:267` — control UI "Live"; `ECOSYSTEM.md:78` — "control live".

**Observed (HTTP, this session):**
- `https://passport.minilab.work` → **502**.
- `https://control.minilab.work` → **502**.

**Resolution requires:** Infra check — are the origins deployed/healthy? "Live" claims are
currently unsupported; if the outage is permanent this becomes confirmed drift.

---

## GHOST-004: `lab-agent` body existence

**Claim:** `ECOSYSTEM.md:67` — "`lab-agent` body exists; recipe→spawn wiring pending [partial]".

**Observed:** `grep -rln "lab-agent\|lab_agent"` → only `ECOSYSTEM.md`. No lab-agent code
in DOCS; `CORPUS` repo is 404; `AUTOMATION` repo not scanned (out of this repo's scope).

**Resolution requires:** Check `AUTOMATION` repo or machine `lab-8gb`/`lab-256`.

---

## GHOST-005: Bell / Realtime migration `0007`

**Claim:** `ECOSYSTEM.md:38` — "The Bell [built] (Realtime, migration 0007)".

**Observed:** Only migration present is `migrations/2026-06-21_drop_legacy_lab_log.sql`.
No `0007` migration in this repo.

**Resolution requires:** Check the Supabase project's migration history.

---

## GHOST-006: External CLI source tree

**Claim:** `HANDOFF.md`, `15_LAB_CLOCK.md`, `06_/17_ FOUNDERS_GUIDE` cite `cli/src/main.rs`,
`crates/lab-clock/src/*.rs`, and `main.rs:<line>` locations.

**Observed:** No `cli/`, `crates/`, or `*.rs` in this repo; no pinned source commit/submodule.

**Resolution requires:** Confirm the CLI repo/commit (likely on `lab-8gb`) and pin it in
DOCS so the line-number citations become verifiable. Until then: invented wiring (D4).

---

## GHOST-007: "13 Acts founding chain" count

**Claim:** `ECOSYSTEM.md:91` — "founding chain admitted (13 Acts). [built]".

**Observed:** `find ./10_research -name "*.act.json"` → 25 files (3 non-candidate, 22 candidates).
The "13" is not derivable from repo contents.

**Resolution requires:** Query `logline_acts` for the founding-chain acts, or owner clarification.
