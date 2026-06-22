# Ghost Candidates — Doc Drift Audit 2026-06-22

These items cannot be resolved from the DOCS repo alone. They require external
verification (ledger query, infra check, or human knowledge) before they can be
closed as evidence or marked as genuine drift.

---

## GHOST-001: CORPUS repo accessibility

**Claim:** ECOSYSTEM.md VIII: "GitHub `Santo-Andre-Laboratory` (CORPUS, ATLAS) — source/material home. [built]"

**Observed:** CORPUS repo returns 404 via GitHub API and git clone.

**Possible explanations:**
- Repo was renamed (possibly to DOCS?)
- Repo was deleted
- Repo has restricted permissions not available to current PAT
- CORPUS content now lives as `DOCS/CORPUS/` subdirectory

**Resolution requires:** Owner confirmation of repo status.

---

## GHOST-002: Hash c0551d65 admission status

**Claim:** ECOSYSTEM.md VII: "Research Profile + 10 fronts + 4 lanes — admitted (`c0551d65...`). [built]"

**Observed:** Hash not found in any file in the DOCS repo.

**Resolution requires:** Query `logline_acts` for `content_hash LIKE 'c0551d65%'` or `id LIKE 'c0551d65%'`.

---

## GHOST-003: lab-agent body existence

**Claim:** ECOSYSTEM.md IV: "`lab-agent` body exists; recipe->spawn wiring pending [partial]"

**Observed:** No evidence in DOCS, CORPUS is 404.

**Resolution requires:** Check AUTOMATION repo or local machine `lab-8gb`/`lab-256` for lab-agent implementation.

---

## GHOST-004: Bell/Realtime migration 0007

**Claim:** ECOSYSTEM.md II: "The Bell [built] (Realtime, migration 0007)"

**Observed:** No migration 0007 file in this repo. Only migration present: `2026-06-21_drop_legacy_lab_log.sql`.

**Resolution requires:** Check Supabase project migrations or alternate migration store.

---

## GHOST-005: passport.minilab.work status

**Claim:** ECOSYSTEM.md V: "record-an-act + live feed live on `passport.minilab.work`; card rendering pending [partial]"

**Observed:** Domain referenced in multiple docs. No verification of live status possible from this session.

**Resolution requires:** HTTP check of `https://passport.minilab.work` or DNS lookup.

---

## GHOST-006: control.minilab.work status

**Claim:** `06_CLI_FOUNDERS_GUIDE.md` line 267: "Control UI | `control.minilab.work` | Live (demo data)"

**Cross-reference:** ECOSYSTEM.md V line 78: "control live; places disconnected"

**Observed:** Contradictory claims. One doc says live, ECOSYSTEM says "places disconnected."

**Resolution requires:** HTTP check or owner confirmation.

---

## GHOST-007: "13 Acts founding chain" count

**Claim:** ECOSYSTEM.md VII: "founding chain admitted (13 Acts). [built]"

**Observed:** Repo has 3 non-candidate act files + 22 candidate files = 25 total in `10_research/`. The "13" count is not derivable from repo contents.

**Resolution requires:** Query `logline_acts` for acts with `did` matching research founding chain, or owner clarification of what the 13 refers to.

---

## Status

All ghosts are `status: ghost` / `if_doubt: escalate_to_dan`.
None are actionable without external evidence. They should NOT be "fixed" by
inventing answers.
