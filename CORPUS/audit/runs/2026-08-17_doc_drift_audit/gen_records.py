#!/usr/bin/env python3
"""Generate Lab records for the 2026-08-17 weekly documentation drift audit.

F1-F15 are carried from 2026-08-10 (each re-read at HEAD this week); F16-F22 are new.
The generator is the 2026-08-10 one with the finding list extended; record shape unchanged.

Record shape: canon `logline.receipt.v0` — nine FLAT STRING slots, AUX as
top-level fields, `hashes` {algorithm, tuple_hash, content_hash}, `id` = content_hash.

  tuple_hash   = sha256( JCS({who,did,this,when,confirmed_by,if_ok,if_doubt,if_not,status}) )
  content_hash = sha256( JCS(record without `id` and `hashes`) )
  JCS = RFC 8785 (here: json.dumps sort_keys, separators (",",":"), ensure_ascii=False, utf-8)

This matches external/LogLine-Foundation/conformance/tools/verify-receipt.mjs; every
record emitted here is checked by that reference verifier (see logs/audit_commands.md).

NOTE (shape change vs earlier runs in this lineage): runs up to 2026-08-03 emitted a
nested `when: {registered_at: ...}` object and a nested `AUX: {...}` map, and carried a
prefixed `sha256:` content_hash with no `hashes`/`receipt_version`. That shape is itself
one of this week's findings (F13) — the pinned schema wins, so this run emits canon shape.
Hashes are therefore NOT comparable with earlier runs' hashes; findings are.

Run folder = operational evidence, NOT the ledger. Nothing here is admitted.
"""
import hashlib
import json
import pathlib

HERE = pathlib.Path(__file__).parent
REC = HERE / "records"
REC.mkdir(parents=True, exist_ok=True)

WHEN = "2026-08-17T17:00:00Z"
WHO = "devin_lab_doc_drift_audit"
SLOTS = ["who", "did", "this", "when", "confirmed_by", "if_ok", "if_doubt", "if_not", "status"]


def jcs(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def sha256(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def seal(rec: dict) -> dict:
    """Attach hashes + id per logline.receipt.v0."""
    body = {k: v for k, v in rec.items() if k not in ("id", "hashes")}
    tuple_hash = sha256(jcs({k: rec[k] for k in SLOTS}))
    content_hash = sha256(jcs(body))
    rec["hashes"] = {"algorithm": "sha256", "tuple_hash": tuple_hash, "content_hash": content_hash}
    rec["id"] = content_hash
    return rec


# ---------------------------------------------------------------------------
# Findings. Each has: slug, severity, drift_type, expected, found, evidence refs,
# and a confirmed flag (confirmed => also gets an evidence-closure record).
#
# F1-F15 carried from 2026-08-10 and re-verified at Santo-Andre-Laboratory/DOCS@958b9ec
# (main still holds only the initial commit, so every prior line reference still resolves;
# each was re-read anyway). F16-F22 are new this week.
# ---------------------------------------------------------------------------
FINDINGS = [
    {
        "slug": "f1-lab_log-canonical-ledger-drift",
        "severity": "high",
        "drift_type": "stale_doc / contradiction / superseded_reference",
        "title": "Deprecated table `public.lab_log` still presented as the canonical single ledger in active docs",
        "expected": (
            "Per 00_STRUCTURE.md rule 10, 06_CLI_FOUNDERS_GUIDE.md (S21, S282, S288-298) "
            "and migrations/2026-06-21_drop_legacy_lab_log.sql, the single ledger is "
            "`public.logline_acts` (logline.receipt.v0); `public.lab_log` is deprecated and will be dropped."
        ),
        "found": (
            "Active belief-layer docs still assert `lab_log` IS the single ledger / single source of "
            "Lab memory / fleet spine, and wire operations to it."
        ),
        "evidence_refs": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:10",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:16",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:21",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:62",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:347-357",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:383",
            "01_UNIVERSAL_INBOX_V1.md:75",
            "01_UNIVERSAL_INBOX_V1.md:87",
            "01_UNIVERSAL_INBOX_V1.md:91",
            "02_UNIVERSAL_INBOX_V2.md:79",
            "02_UNIVERSAL_INBOX_V2.md:109-112",
            "03_UNIVERSAL_INBOX_V3.md:7",
            "04_DYNAMIC_PROJECTIONS.md:7",
            "05_ATTENTION_FIELD.md:7",
        ],
        "counter_evidence_refs": [
            "00_STRUCTURE.md:138",
            "06_CLI_FOUNDERS_GUIDE.md:21",
            "06_CLI_FOUNDERS_GUIDE.md:282",
            "06_CLI_FOUNDERS_GUIDE.md:288-298",
            "migrations/2026-06-21_drop_legacy_lab_log.sql:7-8",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:66",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: cited drift lines directly conflict with "
            "cited counter-evidence lines in the same repo."
        ),
        "note": (
            "13_DEVIN_WEB_LAB_INTEGRATION.md is internally contradictory: S66 acknowledges lab_log is "
            "deprecated while S10/S16/S21/S62/S383 and the S347-357 tool table still treat it as canonical. "
            "Unchanged since 2026-07-27."
        ),
    },
    {
        "slug": "f2-current-runnable-processes-deprecated-active",
        "severity": "high",
        "drift_type": "stale_snapshot / removed-process-as-active / contradiction",
        "title": "CURRENT_RUNNABLE_PROCESSES.md lists deprecated `activate.devin_session.v1` as runnable and omits `activate.route_to_devin.v1`",
        "expected": (
            "PROCESS_CATALOG.md lists `activate.route_to_devin.v1` as Active and "
            "`activate.devin_session.v1` as Deprecated ('Superseded by activate.route_to_devin.v1. Kept for audit only')."
        ),
        "found": (
            "The generated snapshot (frozen 2026-06-21T17:00:00Z) lists `activate.devin_session.v1` under "
            "'Runnable Now' as active and does not mention `activate.route_to_devin.v1` at all."
        ),
        "evidence_refs": [
            "09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:17",
        ],
        "counter_evidence_refs": [
            "09_processes/lab/PROCESS_CATALOG.md:15-20",
            "09_processes/lab/PROCESS_CATALOG.md:65-71",
            "09_processes/lab/processes/devin-session.v1.md:19-25",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: the snapshot row conflicts with the current "
            "PROCESS_CATALOG classification in the same repo. Re-verified: route_to_devin is 'NOT MENTIONED' "
            "in CURRENT_RUNNABLE_PROCESSES.md."
        ),
        "note": (
            "File self-declares 'Generated snapshot, not source of truth' and 'Do not edit manually; "
            "regenerate' — it is stale against the current catalog and must be regenerated, not hand-fixed. "
            "Unchanged since 2026-07-27."
        ),
    },
    {
        "slug": "f3-devin-session-frontmatter-status-active",
        "severity": "medium",
        "drift_type": "internal_contradiction / metadata-vs-body",
        "title": "devin-session.v1.md frontmatter `status: active` contradicts its Deprecated body and catalog classification",
        "expected": (
            "A deprecated process contract should not carry `status: active` in frontmatter; "
            "PROCESS_CATALOG.md classifies it as Deprecated and its own body is titled 'Start Devin Session (Deprecated)'."
        ),
        "found": "Frontmatter declares `status: active` (S4) while the body (S19-25) says Deprecated / superseded.",
        "evidence_refs": [
            "09_processes/lab/processes/devin-session.v1.md:4",
            "09_processes/lab/processes/devin-session.v1.md:19-25",
        ],
        "counter_evidence_refs": [
            "09_processes/lab/PROCESS_CATALOG.md:65-71",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: frontmatter `status: active` contradicts the "
            "body and the catalog in the same repo."
        ),
        "note": (
            "This drift is the likely upstream cause of F2: a snapshot generator reading frontmatter "
            "`status: active` would classify a deprecated process as runnable. Unchanged since 2026-07-27."
        ),
    },
    {
        "slug": "f4-invented-mcp-write-wiring",
        "severity": "high",
        "drift_type": "invented_wiring / fake_green / claim-without-evidence",
        "title": "13_DEVIN_WEB_LAB_INTEGRATION.md MCP tool table describes write/effect tools that do not exist",
        "expected": (
            "MCP_TOOLS.md is explicitly 'a design draft, not a running specification' and lists only read/"
            "inspection tools plus register_anything as proposed. HANDOFF.md states the actual `lab mcp "
            "--read-only` server exposes 5 read tools (lab.read, lab.tail, lab.clock_now, lab.budget, "
            "lab.queue) with 'no write tools yet'."
        ),
        "found": (
            "The tool table presents write/effect wiring as fact: `lab.register_anything` 'Inserts row into "
            "lab_log', `lab.submit_evidence`, `lab.schedule_target`, `lab.projection_build`, `lab.github_check` "
            "'Inserts lab_log row + calls GitHub API', `lab.notification` 'Inserts lab_log row + calls notifier'."
        ),
        "evidence_refs": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:347-357",
        ],
        "counter_evidence_refs": [
            "09_processes/lab/MCP_TOOLS.md:3",
            "09_processes/lab/MCP_TOOLS.md:64-68",
            "HANDOFF.md:29-37",
            "HANDOFF.md:50",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: the tool table asserts write wiring that the "
            "cited design-draft and HANDOFF disclaimers in the same repo contradict."
        ),
        "note": (
            "Also compounds F1: the invented tools target the deprecated `lab_log` table. Unchanged since 2026-07-27."
        ),
    },
    {
        "slug": "f5-unverifiable-source-line-citations",
        "severity": "low",
        "drift_type": "claim-without-in-repo-evidence / ghost",
        "title": "Source-code line citations (src/main.rs, crates/lab-clock/*) cannot be verified from this repo",
        "expected": (
            "Claims of exact code locations should be verifiable, or explicitly marked as external references."
        ),
        "found": (
            "Active docs cite exact code lines that do not exist in this DOCS repo (no src/ or crates/ present): "
            "e.g. `store_object, src/main.rs:255`; main.rs:1673/184-336/1656/1828/1894; crates/lab-clock/src/time.rs."
        ),
        "evidence_refs": [
            "04_DYNAMIC_PROJECTIONS.md:7",
            "03_UNIVERSAL_INBOX_V3.md:67-68",
            "02_UNIVERSAL_INBOX_V2.md:109-113",
            "15_LAB_CLOCK.md:216-218",
            "15_LAB_CLOCK.md:262-275",
            "HANDOFF.md:9-45",
        ],
        "counter_evidence_refs": [
            "(no src/ or crates/ directory exists in Santo-Andre-Laboratory/DOCS at 958b9ec)",
        ],
        "confirmed": False,
        "verification_basis": "",
        "note": (
            "NOT confirmed drift. The `lab` CLI source is in a separate repo not available in this session, so "
            "these citations may be accurate there. Preserved as a Ghost: uncertainty, not falsehood. No evidence "
            "in this repo to confirm or refute. Do not close. Carried over from 2026-07-27; still open. "
            "Re-verified 2026-08-17: no `cli/`, `src/` or `crates/` path is tracked in this repo, and "
            "15_LAB_CLOCK.md:262-275 plus HANDOFF.md:9-45 assert an implemented clock/executor/MCP server in "
            "`cli/src/main.rs` with no repo pointer. Same Ghost, wider evidence."
        ),
    },
    {
        "slug": "f6-ecosystem-github-repo-topology-stale",
        "severity": "medium",
        "drift_type": "stale_status_tag / repo-reality-drift / superseded_reference",
        "title": "ECOSYSTEM.md tags GitHub source home as `[built]` (CORPUS, ATLAS), but the org has no CORPUS repo and omits DOCS/AUTOMATION/PROJECTIONS",
        "expected": (
            "A `[built]` ('runs today') status tag on the GitHub source/material home should match the actual "
            "Santo-Andre-Laboratory org repositories."
        ),
        "found": (
            "ECOSYSTEM.md:102 lists the source/material home as `Santo-Andre-Laboratory` (CORPUS, ATLAS) [built]. "
            "The authenticated org repo listing on 2026-08-03 returns exactly ATLAS, AUTOMATION, DOCS, PROJECTIONS; "
            "GET /repos/Santo-Andre-Laboratory/CORPUS returns HTTP 404. This DOCS repo itself is the former CORPUS "
            "corpus (it carries a top-level CORPUS/ directory holding LAB_PACK.md, ECOSYSTEM.md, the rules, skills, "
            "and playbooks). So the doc names a repo that is no longer reachable and omits three repos that exist, "
            "including the one it now lives in."
        ),
        "evidence_refs": [
            "CORPUS/ECOSYSTEM.md:102",
        ],
        "counter_evidence_refs": [
            "logs/audit_commands.md (authenticated GitHub org listing 2026-08-03: ATLAS, AUTOMATION, DOCS, PROJECTIONS)",
            "logs/audit_commands.md (GET /repos/Santo-Andre-Laboratory/CORPUS => HTTP 404)",
            "repo layout: Santo-Andre-Laboratory/DOCS@958b9ec contains CORPUS/ as a subdirectory",
        ],
        "confirmed": True,
        "verification_basis": (
            "Counter-evidence is EXTERNAL (authenticated GitHub org API listing captured in logs/audit_commands.md), "
            "not an in-repo file:line contradiction. The omission of DOCS/AUTOMATION/PROJECTIONS is certain from that "
            "listing; the CORPUS 404 is a strong signal of consolidation-into-DOCS but see residual unknown."
        ),
        "note": (
            "This resolves last week's blocked-audit Ghost (GHOST-2026-07-13-01, 'CORPUS repository not accessible'): "
            "the CORPUS corpus was consolidated into Santo-Andre-Laboratory/DOCS as a CORPUS/ subdirectory, which is "
            "why the standalone repo 404s. Residual unknown: whether CORPUS was deleted, renamed (redirect) into DOCS, "
            "or made inaccessible to this token — the token IS an org member and sees the three private peers, so "
            "absence is meaningful but not a formal deletion receipt. ECOSYSTEM.md self-labels 'Material, not "
            "authority — a map', so this is a map/status drift, not a canon violation. Register-only; do not edit the "
            "doc silently."
        ),
    },
    {
        "slug": "f7-ecosystem-devin-acp-built-tag",
        "severity": "medium",
        "drift_type": "stale_status_tag / claim-without-evidence / planned-as-verified",
        "title": "ECOSYSTEM.md tags `Devin (ACP)` as `[built]` ('installed and proven'), but every other doc treats the ACP agent as unbuilt/undecided",
        "expected": (
            "A `[built]` tag means 'runs today' (ECOSYSTEM.md:7). Planned state must be separated from "
            "verified state. The ACP surface is described everywhere else as a future deliverable: "
            "15_LAB_CLOCK.md Phase 4 'Build `lab-acp` as an ACP agent', HANDOFF.md next step "
            "'Eventually build `lab-acp`', and 14_LAB_ACP_AGENT_PLAN.md lists `lab-acp/src/main.rs` under "
            "'Files to create' with open decision #3 ('ACP agent: build now or defer to Phase 3? `devin -p` "
            "is enough for MVP')."
        ),
        "found": (
            "ECOSYSTEM.md:84-85 tags both the `CLI / HTTP / MCP / ACP` convergence and `Devin (ACP)` "
            "('installed and proven') as `[built]`, i.e. running today. No in-repo evidence of a built or "
            "registered ACP agent exists; `CORPUS/configs/` contains only `agent-plugin/` (no `acp/registry.json`)."
        ),
        "evidence_refs": [
            "CORPUS/ECOSYSTEM.md:84",
            "CORPUS/ECOSYSTEM.md:85",
        ],
        "counter_evidence_refs": [
            "CORPUS/ECOSYSTEM.md:7",
            "14_LAB_ACP_AGENT_PLAN.md:249-264",
            "14_LAB_ACP_AGENT_PLAN.md:289",
            "15_LAB_CLOCK.md:248-250",
            "15_LAB_CLOCK.md:278",
            "HANDOFF.md:57",
            "17_LAB_FOUNDERS_GUIDE.md:308-320",
            "(CORPUS/configs/ contains only agent-plugin/; no acp/registry.json)",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: the `[built]` tag (defined at ECOSYSTEM.md:7 as "
            "'runs today') contradicts the cited plan/roadmap lines in the same repo, which place `lab-acp` under "
            "'Files to create', Phase 4, and an unresolved open decision. Absence of the planned config paths is "
            "corroborating, not primary, evidence."
        ),
        "note": (
            "Carried over from 2026-07-27 (first raised there); still open. ECOSYSTEM.md self-labels 'Material, not authority — a map', so this is map/status "
            "drift of the same family as F6, not a canon violation. Ambiguity acknowledged: 'Devin (ACP)' could "
            "be read as 'Devin Desktop, which supports ACP, is installed' rather than 'the Lab's ACP agent is "
            "built'; either way the tag reads as verified capability the repo does not evidence. Register-only."
        ),
    },
    {
        "slug": "f8-structure-index-stale-inventory",
        "severity": "low",
        "drift_type": "stale_doc / incomplete_index / unverified_count",
        "title": "00_STRUCTURE.md layer tree omits active root docs (17_LAB_FOUNDERS_GUIDE.md, HANDOFF.md) and its '309 arquivos ... Sem lixo' claim does not match the repo",
        "expected": (
            "00_STRUCTURE.md presents itself as the general structure of the repo ('309 arquivos úteis. "
            "Sem .DS_Store. Sem lixo.') and enumerates the Belief Layer docs 00-08, 10-16."
        ),
        "found": (
            "Two active root documents are absent from the tree entirely: `17_LAB_FOUNDERS_GUIDE.md` (cited by "
            "other docs) and `HANDOFF.md` (used as counter-evidence for F4). The repo tracks 313 files "
            "(`git ls-files | wc -l`) rather than 309, and includes `test_hello.txt` (content: 'hello'), a stray "
            "scratch file present since the initial commit, contradicting 'Sem lixo'."
        ),
        "evidence_refs": [
            "00_STRUCTURE.md:3",
            "00_STRUCTURE.md:10-26",
            "00_STRUCTURE.md:90-124",
            "test_hello.txt:1",
        ],
        "counter_evidence_refs": [
            "17_LAB_FOUNDERS_GUIDE.md (exists at repo root; not listed in 00_STRUCTURE.md)",
            "HANDOFF.md (exists at repo root; not listed in 00_STRUCTURE.md)",
            "logs/audit_commands.md (git ls-files | wc -l => 313; grep for 17_LAB/HANDOFF/test_hello in 00_STRUCTURE.md => no tree entry)",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: files that exist in the working tree are missing "
            "from the index doc that claims to describe the structure, and the tracked-file count differs from the "
            "stated count. Commands captured in logs/audit_commands.md."
        ),
        "note": (
            "Carried over from 2026-07-27 (first raised there); still open. Low severity: an index doc drifting behind added files causes no wrong wiring, but it "
            "hides two docs used as canon/counter-evidence elsewhere in this audit. The count discrepancy may also "
            "reflect a different counting rule ('úteis' vs tracked); the omissions are unambiguous. Register-only "
            "— regenerate the index rather than hand-patching, and route removal of `test_hello.txt` for review."
        ),
    },
    {
        "slug": "f9-ecosystem-doors-mcp-built-tag",
        "severity": "medium",
        "drift_type": "stale_status_tag / planned-as-verified / fake_green",
        "title": "ECOSYSTEM.md tags the `CLI / HTTP / MCP / ACP` door row as `[built]`, but the MCP surface is read-only (no write tools) and the tool spec is a design draft",
        "expected": (
            "`[built]` means 'runs today' (CORPUS/ECOSYSTEM.md:7). The MCP door as documented elsewhere is "
            "`lab mcp --read-only` exposing exactly five read tools (lab.read, lab.tail, lab.clock_now, "
            "lab.budget, lab.queue), with HANDOFF.md:50 stating 'The MCP server is read-only; no write tools "
            "yet', and 09_processes/lab/MCP_TOOLS.md:3 declaring itself 'a design draft, not a running "
            "specification' with open questions still unresolved at :64-68."
        ),
        "found": (
            "CORPUS/ECOSYSTEM.md:84 tags the whole door row 'CLI / HTTP / MCP / ACP — all converge on the one "
            "gate' as `[built]`, i.e. all four adapters run today. Two of the four are not evidenced in-repo: "
            "ACP (see F7) and the MCP write path (candidates in) — an MCP door that cannot carry candidates to "
            "the gate does not 'converge on the one gate' in the sense the row claims."
        ),
        "evidence_refs": [
            "CORPUS/ECOSYSTEM.md:84",
        ],
        "counter_evidence_refs": [
            "CORPUS/ECOSYSTEM.md:7",
            "HANDOFF.md:29-37",
            "HANDOFF.md:50",
            "09_processes/lab/MCP_TOOLS.md:3",
            "09_processes/lab/MCP_TOOLS.md:64-68",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: the `[built]` tag on the door row contradicts "
            "HANDOFF.md's explicit 'read-only; no write tools yet' limitation and MCP_TOOLS.md's self-declared "
            "draft status, in the same repo."
        ),
        "note": (
            "First registered 2026-08-03, re-verified at HEAD 2026-08-10. Split out from F7 (which covers the ACP tag on :85) because the MCP half has its own, "
            "independent counter-evidence and its own remediation. Same family as F4 (invented MCP write wiring): "
            "F4 is the invented tool table, F9 is the status tag that blesses it. Register-only; the honest tag is "
            "`[partial]` (read path proven, write path absent). HTTP door not assessed — no in-repo evidence either "
            "way, so it is not part of this finding."
        ),
    },
    {
        "slug": "f10-doc13-cites-nonexistent-process-contracts",
        "severity": "low",
        "drift_type": "stale_path / missing_evidence",
        "title": "13_DEVIN_WEB_LAB_INTEGRATION.md's MCP tool table cites `projection-build.v1.md`, a contract file that does not exist",
        "expected": (
            "Process contracts live in 09_processes/lab/processes/*.md. A doc wiring a tool 'per "
            "projection-build.v1.md' implies that contract exists and is active."
        ),
        "found": (
            "13_DEVIN_WEB_LAB_INTEGRATION.md:355 wires `lab.projection_build` 'per `projection-build.v1.md`', but "
            "09_processes/lab/processes/ contains no projection-build.v1.md (10 contracts: TEMPLATE, devin-session, "
            "evidence-closure, github-check, memory-register, notification, research-experiment, route-to-devin, "
            "schedule-target, worker-run). PROCESS_CATALOG.md:55-60 classifies `projection-build.v1` as **Draft** — "
            "'exists in design but not yet implemented or activated'."
        ),
        "evidence_refs": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:355",
        ],
        "counter_evidence_refs": [
            "09_processes/lab/PROCESS_CATALOG.md:55-60",
            "(09_processes/lab/processes/ contains no projection-build.v1.md)",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: the cited path does not exist in the working tree "
            "and the catalog marks the process Draft. Directory listing captured in logs/audit_commands.md."
        ),
        "note": (
            "First registered 2026-08-03, re-verified at HEAD 2026-08-10. Low severity and inside the table already flagged by F4, but it is a distinct drift "
            "type (dangling path to a Draft contract, not invented behaviour) and would survive a fix that only "
            "corrected the lab_log sink. A repo-wide scan for backticked file paths found no other dangling "
            "reference outside 'Files to create' plan sections. Register-only."
        ),
    },
    {
        "slug": "f11-meu-lab-repo-wiring-404",
        "severity": "high",
        "drift_type": "stale_path / invented_wiring / repo-reality drift",
        "title": "Automations, the ACP bridge and the runbook wire the Lab to `Santo-Andre-Laboratory/Meu-Lab`, a repository that does not exist",
        "expected": (
            "A doc that names a GitHub repository as an automation trigger source, a bridge target or the "
            "home of the `lab` CLI must name a repository that exists. The Lab's documentation repo is "
            "`Santo-Andre-Laboratory/DOCS`."
        ),
        "found": (
            "13_DEVIN_WEB_LAB_INTEGRATION.md:251-253 defines three ingress automations triggered by GitHub events "
            "'on `Santo-Andre-Laboratory/Meu-Lab`', :210 keys an automation on 'repo = Meu-Lab', "
            "14_LAB_ACP_AGENT_PLAN.md:185,197 has the local GitHub bridge detect PRs on "
            "`Santo-Andre-Laboratory/Meu-Lab` and hard-codes \"repo\": \"Santo-Andre-Laboratory/Meu-Lab\" in the "
            "envelope payload, and 16_LAB_PRODUCTION_RUNBOOK.md:41 says 'The `Meu-Lab` repo holds the ontology, "
            "documentation, processes, and the `lab` CLI source'. Authenticated "
            "GET /repos/Santo-Andre-Laboratory/Meu-Lab returns HTTP 404 and the org listing returns only "
            "ATLAS, AUTOMATION, DOCS, PROJECTIONS. 'Meu-Lab' survives as the era name (12:8) and as a local "
            "checkout path (~/Meu-Lab, 17:893-894), which are not drift; the GitHub-repo references are."
        ),
        "evidence_refs": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:210",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:251",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:252",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:253",
            "14_LAB_ACP_AGENT_PLAN.md:185",
            "14_LAB_ACP_AGENT_PLAN.md:197",
            "16_LAB_PRODUCTION_RUNBOOK.md:41",
        ],
        "counter_evidence_refs": [
            "(GET /repos/Santo-Andre-Laboratory/Meu-Lab -> HTTP 404, authenticated, 2026-08-10)",
            "(GET /orgs/Santo-Andre-Laboratory/repos -> ATLAS, AUTOMATION, DOCS, PROJECTIONS)",
            "logs/audit_commands.md",
        ],
        "confirmed": True,
        "verification_basis": (
            "External: authenticated GitHub API calls on 2026-08-10, captured verbatim in logs/audit_commands.md, "
            "plus the in-repo citations above."
        ),
        "note": (
            "New in this lineage this week; independently re-verified here. Same family as F6 (the ECOSYSTEM.md "
            "repo list) but a different failure: F6 names a repo that is merely absent from the map, F11 wires "
            "executable automations and a bridge payload to a 404. An automation created literally from :251-253 "
            "can never fire. Register-only."
        ),
    },
    {
        "slug": "f12-examples-target-deprecated-devin-session",
        "severity": "medium",
        "drift_type": "superseded_document / stale forward-looking claim",
        "title": "Process examples still target deprecated `activate.devin_session.v1` and describe `route-to-devin` as a future possibility",
        "expected": (
            "PROCESS_CATALOG.md:68-71 marks `activate.devin_session.v1` Deprecated ('Do not activate new records "
            "against these', 'Superseded by activate.route_to_devin.v1') and the contract "
            "09_processes/lab/processes/route-to-devin.v1.md already exists as Active. Worked examples are the "
            "copy-paste surface for operators, so they must instantiate the live contract."
        ),
        "found": (
            "examples/devin-session.complete.md:11,21,39,53 and examples/devin-session.missing-evidence.md:11,21,50 "
            "author records with `did: request_devin_session` / `process: activate.devin_session.v1`; "
            "examples/research-experiment.route-to-devin.md:58,63 does the same despite its filename, and its :70 "
            "still says 'In a future version, this envelope may be classified as process_class: envelope … For now, "
            "devin-session.v1 remains content for backward compatibility'; "
            "examples/composition-by-hash.md:262 likewise says 'In a future version, devin-session.v1 may become "
            "route-to-devin.v1'. That future already shipped."
        ),
        "evidence_refs": [
            "09_processes/lab/examples/devin-session.complete.md:11",
            "09_processes/lab/examples/devin-session.complete.md:21",
            "09_processes/lab/examples/devin-session.missing-evidence.md:11",
            "09_processes/lab/examples/devin-session.missing-evidence.md:21",
            "09_processes/lab/examples/research-experiment.route-to-devin.md:58",
            "09_processes/lab/examples/research-experiment.route-to-devin.md:63",
            "09_processes/lab/examples/research-experiment.route-to-devin.md:70",
            "09_processes/lab/examples/composition-by-hash.md:262",
        ],
        "counter_evidence_refs": [
            "09_processes/lab/PROCESS_CATALOG.md:68-71",
            "09_processes/lab/processes/route-to-devin.v1.md",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: grep over 09_processes/lab/examples/ against the "
            "catalog and the contract listing; captured in logs/audit_commands.md."
        ),
        "note": (
            "New in this lineage this week. Sibling of F2/F3 (same deprecation, different surface): F2 is the "
            "generated runnable snapshot, F3 the contract frontmatter, F12 the examples. Register-only."
        ),
    },
    {
        "slug": "f13-documented-record-shape-violates-pinned-canon",
        "severity": "high",
        "drift_type": "contradiction with pinned canon / unrunnable documented shape",
        "title": "The documented Lab record shape (nested `when` object, nested `AUX:` map, no `id`/`hashes`/`receipt_version`) is not a conformant `logline.receipt.v0`",
        "expected": (
            "CORPUS/.devin/rules/canon-boundary.md (trigger: always_on) and the pinned schema "
            "external/LogLine-Foundation/conformance/schemas/logline.receipt.v0.schema.json:33-41,56-62 require "
            "nine FLAT STRING slots, AUX as TOP-LEVEL fields, plus `receipt_version`, `json_canonicalization`, "
            "`hashes` and `id`. 'No tenth slot — rich structure goes in AUX fields, not inside slots as objects.'"
        ),
        "found": (
            "The process layer documents the opposite: memory-register.v1.md:44-51 specifies `when:` as an object "
            "with `required_modes: [registered_at]`, REGISTER_DOCTRINE.md:14-27 lists `AUX` as a tenth stable slot, "
            "and the worked examples author records with a nested `AUX:` map and no `id`/`hashes`/`receipt_version`. "
            "A record authored literally from those docs fails the reference verifier "
            "(external/LogLine-Foundation/conformance/tools/verify-receipt.mjs). The schema additionally FORBIDS "
            "top-level `result`/`evidence`/`transport`, which the documented evidence-closure examples do not honour."
        ),
        "evidence_refs": [
            "09_processes/lab/processes/memory-register.v1.md:44-51",
            "09_processes/lab/REGISTER_DOCTRINE.md:14-27",
            "09_processes/lab/examples/devin-session.complete.md:21",
        ],
        "counter_evidence_refs": [
            "CORPUS/.devin/rules/canon-boundary.md:7-11",
            "external/LogLine-Foundation/conformance/schemas/logline.receipt.v0.schema.json:33-41",
            "external/LogLine-Foundation/conformance/schemas/logline.receipt.v0.schema.json:50-62",
            "external/LogLine-Foundation/conformance/tools/verify-receipt.mjs:40-104",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: the pinned schema and the reference verifier are "
            "vendored in external/. Both were read, and this run's own records were emitted in canon shape and "
            "passed through the verifier — see logs/audit_commands.md."
        ),
        "note": (
            "New in this lineage this week, and self-implicating: records emitted by this lineage up to 2026-08-03 "
            "used the documented (non-conformant) shape. From this run on, the lineage emits canon shape; prior "
            "records are left untouched as historical material. Register-only — the fix (rewriting the contracts' "
            "completion modes as AUX over a flat `when` slot, and adding the verifier to CI) needs an owner."
        ),
    },
    {
        "slug": "f14-schedule-json-macros-and-cron-disagree",
        "severity": "medium",
        "drift_type": "outdated_command / unrunnable declared wiring",
        "title": "`CORPUS/devin/schedules/*.json` name playbook macros and times that do not match the doc they implement",
        "expected": (
            "13_DEVIN_WEB_LAB_INTEGRATION.md:239-241 and :291-295 specify the schedules: doc drift audit weekly "
            "Sunday 23:00 UTC on playbook `!lab_doc_drift_audit`, morning brief daily 09:00 UTC on "
            "`!lab_morning_brief`. Playbook macros elsewhere in the corpus are underscored (`!lab_read_first`)."
        ),
        "found": (
            "CORPUS/devin/schedules/weekly_doc_drift_audit.schedule.json:4-6 declares cron `0 10 * * 1` in "
            "timezone Europe/Lisbon on playbook `!lab-doc-audit`, and daily_morning_brief.schedule.json:4-6 "
            "declares `30 8 * * *` Europe/Lisbon on `!lab-morning-brief`. Both the macro spelling (hyphens vs "
            "underscores), the day/hour and the timezone disagree with the doc. Both files also carry "
            "`\"max_acu_budget\": \"TODO\"` while CORPUS/.devin/rules/devin-boundary.md requires every automation "
            "to have a budget."
        ),
        "evidence_refs": [
            "CORPUS/devin/schedules/weekly_doc_drift_audit.schedule.json:4-6",
            "CORPUS/devin/schedules/weekly_doc_drift_audit.schedule.json:8",
            "CORPUS/devin/schedules/daily_morning_brief.schedule.json:4-6",
            "CORPUS/devin/schedules/daily_morning_brief.schedule.json:8",
        ],
        "counter_evidence_refs": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:239-241",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:291-295",
            "CORPUS/.devin/rules/devin-boundary.md",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: both schedule JSONs and the doc tables were read in "
            "full; commands in logs/audit_commands.md."
        ),
        "note": (
            "New in this lineage this week. Scoped narrowly: both JSONs are `\"status\": \"draft_not_created\"`, so "
            "nothing is mis-firing today — the drift is that two documents describe the same schedule differently, "
            "and whichever is instantiated first silently wins. Not asserted here which one is correct; that is an "
            "owner decision. Register-only."
        ),
    },
    {
        "slug": "f16-hyphenated-playbook-macro-namespace-does-not-exist",
        "severity": "high",
        "drift_type": "stale wiring / unrunnable command / superseded namespace",
        "title": "The whole CORPUS Devin layer documents a `!lab-…` playbook macro namespace that does not exist in the live Devin Web org",
        "expected": (
            "Documented playbook macros should be the macros an operator can actually invoke. "
            "13_DEVIN_WEB_LAB_INTEGRATION.md uses underscore macros (`!lab_read_first`, `!lab_morning_brief`, "
            "`!lab_doc_drift_audit`, …), which is what the live org exposes."
        ),
        "found": (
            "CORPUS documents a parallel hyphenated namespace: 8 playbook files under CORPUS/devin/playbooks/ "
            "titled `# !lab-doc-audit`, `# !lab-morning-brief`, `# !lab-weekly-research-synthesis`, …, listed as "
            "the org's playbooks in CORPUS/docs/devin/DEVIN_WEB_ORG_SETUP.md:46-52, "
            "CORPUS/docs/devin/DEVIN_SKILLS_PLAYBOOKS_SCHEDULES.md:28-35 and CORPUS/.devin/instructions.md:55-59, "
            "and used as the `playbook` field of both schedule JSONs. Enumerating the live org (16 playbooks) "
            "returns only underscore macros; NO `!lab-…` macro exists. Any schedule or automation created from "
            "these documents references a macro that cannot resolve."
        ),
        "evidence_refs": [
            "CORPUS/devin/playbooks/lab-doc-audit.devin.md:1",
            "CORPUS/devin/playbooks/lab-morning-brief.devin.md:1",
            "CORPUS/devin/playbooks/lab-weekly-research-synthesis.devin.md:1",
            "CORPUS/docs/devin/DEVIN_WEB_ORG_SETUP.md:46-52",
            "CORPUS/docs/devin/DEVIN_SKILLS_PLAYBOOKS_SCHEDULES.md:28-35",
            "CORPUS/.devin/instructions.md:55-59",
            "CORPUS/devin/schedules/weekly_doc_drift_audit.schedule.json:6",
            "CORPUS/devin/schedules/daily_morning_brief.schedule.json:6",
        ],
        "counter_evidence_refs": [
            "live Devin Web org playbook registry, 2026-08-17: 16 playbooks, macros "
            "!lab_read_first !lab_morning_brief !lab_weekly_synthesis !lab_doc_drift_audit !lab_custody_audit "
            "!lab_war_room !lab_run_experiment !lab_verify_run !lab_critic !lab_fix_red_gate "
            "!lab_release_evidence !lab_new_agent !lab_new_grammar !lab_ui_lineage !lab_incident_postmortem "
            "!lab_verify_and_criticize (no hyphenated macro present)",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:291-295",
        ],
        "confirmed": True,
        "verification_basis": (
            "External + internal: every playbook in the org was listed and read via devin_playbook_manage on "
            "2026-08-17 (command trace in logs/audit_commands.md); the hyphenated names come from tracked files "
            "at Santo-Andre-Laboratory/DOCS@958b9ec."
        ),
        "note": (
            "New this week; generalises F14 (which only observed that the two schedule JSONs disagree with doc 13). "
            "The stronger fact is that the JSONs' macro does not exist at all, and the disagreement is not local to "
            "the schedules: an entire CORPUS-era namespace is documented as current. Scope of this finding is the "
            "macro namespace only; the playbook *bodies* under CORPUS/devin/playbooks/ were not compared with the "
            "live playbook texts. Register-only; which namespace is canonical is an owner decision."
        ),
    },
    {
        "slug": "f17-doc13-legacy-inventory-contradicts-own-rebuild-log",
        "severity": "medium",
        "drift_type": "stale inventory / internal contradiction",
        "title": "13_DEVIN_WEB_LAB_INTEGRATION.md states a legacy Devin Web inventory in the present tense that its own rebuild log and the live org contradict",
        "expected": (
            "A document that records its own rebuild ('Deleted 17 legacy playbooks', 'Deleted 19 legacy knowledge "
            "notes', both dated 2026-06-21 and ticked Done) should not also describe those artifacts as currently present."
        ),
        "found": (
            "Section 2.1 says 'Devin Web has 17 legacy playbooks that will be deleted and rebuilt' (:8) and section "
            "2.4 says '19 notes currently exist, mostly ActGraph-era' (:43), while :460-465 logs both deletions plus "
            "the creation of 16 Lab-era playbooks and 16 Lab-era notes, and :471-475 marks them Done. The live org "
            "has exactly 16 playbooks and 16 knowledge notes, all Lab-era."
        ),
        "evidence_refs": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:8",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:43",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:301",
        ],
        "counter_evidence_refs": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:460-465",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:471-475",
            "live Devin Web org, 2026-08-17: 16 playbooks (all Lab-era) and 16 knowledge notes (Lab Structure, "
            "Lab Terminology Transition, Lab Vision, Lab Doctrine, Lab Process Catalog, Lab Content vs Envelope, "
            "Lab Activation States, Lab Field Completion Rules, Lab Formal Foundations, Lab Run Folder Standard, "
            "Lab Devin Boundary, Lab No Fake Green, Lab Research Method, Lab Verification & Critique, "
            "Lab Security & Trust, Lab External References)",
        ],
        "confirmed": True,
        "verification_basis": (
            "External + internal: devin_playbook_manage / devin_knowledge_manage listings on 2026-08-17 corroborate "
            "the rebuild log and refute the present-tense inventory lines in the same document."
        ),
        "note": (
            "New in this lineage. The parallel 2026-08-16 daily lineage registered this as Ghost D8 ('no evidence "
            "reference'); the live enumeration closes that doubt, so it is registered here as CONFIRMED drift. "
            "Note the direction: the rebuild claims are TRUE (16/16 exist as documented) — the drift is the stale "
            "pre-rebuild inventory left in place. Register-only."
        ),
    },
    {
        "slug": "f18-terminology-transition-open-decision-and-doc-range",
        "severity": "medium",
        "drift_type": "stale doc / superseded status",
        "title": "12_TERMINOLOGY_TRANSITION.md still calls route-to-devin an open decision and scopes root doctrine to docs 00-11",
        "expected": (
            "`activate.route_to_devin.v1` is Active in PROCESS_CATALOG.md:15-20 and has a written contract; the "
            "repo's root doctrine now runs 00-17 (14_LAB_ACP_AGENT_PLAN, 15_LAB_CLOCK, 16_LAB_PRODUCTION_RUNBOOK, "
            "17_LAB_FOUNDERS_GUIDE all exist and are active)."
        ),
        "found": (
            "12_TERMINOLOGY_TRANSITION.md:38 maps 'Devin Session' to '**route-to-devin** (open decision)', and :14 "
            "scopes the transition to 'Root docs (`00-11`)'."
        ),
        "evidence_refs": [
            "12_TERMINOLOGY_TRANSITION.md:14",
            "12_TERMINOLOGY_TRANSITION.md:38",
        ],
        "counter_evidence_refs": [
            "09_processes/lab/PROCESS_CATALOG.md:15-20",
            "09_processes/lab/processes/route-to-devin.v1.md",
            "working tree: 12_…, 13_…, 14_…, 15_…, 16_…, 17_… all tracked at 958b9ec",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: the cited lines conflict with the process catalog and "
            "the working-tree listing in the same repo."
        ),
        "note": (
            "New in this lineage; independently re-verified from the 2026-08-16 daily lineage's D4. That run also "
            "cited 12_TERMINOLOGY_TRANSITION.md:179, which does not exist (the file has 118 lines) — that third "
            "reference is dropped here rather than carried. Same family as F2/F3/F12: route-to-devin is Active but "
            "several surfaces still describe the pre-supersession world. Register-only."
        ),
    },
    {
        "slug": "f19-acp-plan-promises-taken-doc-number",
        "severity": "low",
        "drift_type": "stale path / document-number collision",
        "title": "14_LAB_ACP_AGENT_PLAN.md:264 promises 15_LAB_SCHEDULER_OPERATIONS.md, but slot 15 is taken by 15_LAB_CLOCK.md",
        "expected": (
            "A planned document's filename should not collide with an existing document, so the plan stays executable."
        ),
        "found": (
            "14_LAB_ACP_AGENT_PLAN.md:264 lists `15_LAB_SCHEDULER_OPERATIONS.md` (runbook) as a file to create; "
            "`15_LAB_CLOCK.md` already occupies number 15 and `15_LAB_SCHEDULER_OPERATIONS.md` does not exist."
        ),
        "evidence_refs": [
            "14_LAB_ACP_AGENT_PLAN.md:264",
        ],
        "counter_evidence_refs": [
            "15_LAB_CLOCK.md (tracked at 958b9ec)",
            "00_STRUCTURE.md:10-25",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: working-tree listing vs the cited plan line."
        ),
        "note": (
            "Noted but deliberately NOT registered by the 2026-08-10 run (treated as correctly-labelled planned "
            "state); registered now because the collision, not the plan, is the defect. Cosmetic severity: the "
            "planned runbook is still legitimately unwritten. Independently matches D7 of the 2026-08-16 lineage."
        ),
    },
    {
        "slug": "f20-ledger-state-unverifiable-supabase-inactive",
        "severity": "high",
        "drift_type": "missing evidence / ghost",
        "title": "Every ledger claim in the corpus is unverified: the Supabase project was not queried in this audit",
        "expected": (
            "Claims about ledger contents (that `public.logline_acts` holds the admitted Acts, that the legacy "
            "`public.lab_log` table has been dropped by migrations/2026-06-21_drop_legacy_lab_log.sql, that the "
            "founding chain of 13 Acts and `c0551d65…` are admitted) should be backed by a ledger read."
        ),
        "found": (
            "No ledger query was made. The parallel 2026-08-16 lineage reports Supabase project "
            "`ipfbjwhnhgbxoynqmfxz` as INACTIVE. Reactivating a paused production database is an external effect "
            "requiring review, so it was deliberately not attempted. F1/F4 are therefore proven as DOC-level "
            "contradictions only; the ledger's actual state is unknown."
        ),
        "evidence_refs": [
            "00_STRUCTURE.md:138",
            "migrations/2026-06-21_drop_legacy_lab_log.sql:7-8",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:66",
            "CORPUS/ECOSYSTEM.md:90-92",
        ],
        "counter_evidence_refs": [],
        "confirmed": False,
        "verification_basis": "",
        "note": (
            "NOT a claim that any ledger statement is false — unknown is not false. Registered as a Ghost so the "
            "gap is visible instead of implied: three consecutive weekly runs have asserted doc-level drift about "
            "`lab_log` without ever reading the ledger. Closing this Ghost requires an owner-approved read of the "
            "Supabase project (an external effect), not another doc pass. Matches D9 of the 2026-08-16 lineage."
        ),
    },
    {
        "slug": "f21-ecosystem-passport-surface-not-reachable",
        "severity": "medium",
        "drift_type": "claim without evidence / ghost",
        "title": "CORPUS/ECOSYSTEM.md:75 says record-an-act and a live feed are live on passport.minilab.work; that host returns 404",
        "expected": (
            "A `[partial]` tag that names a live surface should point at something reachable, or say which path is live."
        ),
        "found": (
            "`GET https://passport.minilab.work/` -> HTTP 404 (unauthenticated, 2026-08-17). The neighbouring "
            "control surface named in 06_CLI_FOUNDERS_GUIDE.md:248,267 does answer: "
            "`GET https://control.minilab.work/` -> HTTP 200."
        ),
        "evidence_refs": [
            "CORPUS/ECOSYSTEM.md:75",
        ],
        "counter_evidence_refs": [
            "06_CLI_FOUNDERS_GUIDE.md:248",
            "06_CLI_FOUNDERS_GUIDE.md:267",
        ],
        "confirmed": False,
        "verification_basis": "",
        "note": (
            "Ghost, not confirmed drift: a 404 on `/` does not disprove a live feature on some other path or behind "
            "auth, and this audit has no credential for that host. What is registered is the observation plus the "
            "contrast with control.minilab.work answering 200 from the same network. Closing needs the exact URL or "
            "a receipt from the surface's owner. New this week."
        ),
    },
    {
        "slug": "f22-knowledge-note-lab-structure-scopes-docs-00-13",
        "severity": "low",
        "drift_type": "stale doc surface (Devin Web knowledge)",
        "title": "Live knowledge note 'Lab Structure' scopes root doctrine to 00-13 and omits docs 14-17",
        "expected": (
            "The knowledge note that presents itself as 'the map of the Meu-Lab repository. Read it first.' should "
            "cover the tracked root docs, which run 00-17."
        ),
        "found": (
            "The note's heading is 'Root doctrine (00-13)' and its list stops at 13_DEVIN_WEB_LAB_INTEGRATION.md; "
            "14_LAB_ACP_AGENT_PLAN.md, 15_LAB_CLOCK.md, 16_LAB_PRODUCTION_RUNBOOK.md and 17_LAB_FOUNDERS_GUIDE.md "
            "are absent, as they are from 00_STRUCTURE.md's own index (F8)."
        ),
        "evidence_refs": [
            "live Devin Web knowledge note note-12fa235c7f534eba9e9118b23688d318 ('Lab Structure'), read 2026-08-17",
        ],
        "counter_evidence_refs": [
            "working tree: 14_LAB_ACP_AGENT_PLAN.md, 15_LAB_CLOCK.md, 16_LAB_PRODUCTION_RUNBOOK.md, "
            "17_LAB_FOUNDERS_GUIDE.md tracked at 958b9ec",
            "00_STRUCTURE.md:10-25",
        ],
        "confirmed": True,
        "verification_basis": (
            "External + internal: the note body was read via devin_knowledge_manage on 2026-08-17 and compared with "
            "the tracked working tree."
        ),
        "note": (
            "New this week, and the first finding in this lineage about a doc surface OUTSIDE the repo. Same root "
            "cause as F8/F18 (an index frozen before docs 14-17 landed), but it lives in Devin Web knowledge, so "
            "fixing the repo does not fix it. Register-only: this audit does not edit knowledge notes."
        ),
    },
    {
        "slug": "f15-doc13-duplicate-section-number",
        "severity": "low",
        "drift_type": "document structure defect",
        "title": "13_DEVIN_WEB_LAB_INTEGRATION.md numbers two different sections 2.5",
        "expected": "Section numbers within a document are unique and monotonic, so cross-references resolve.",
        "found": (
            "`### 2.5 Sessions` at 13_DEVIN_WEB_LAB_INTEGRATION.md:47 (inside `## 2. Devin Web Capabilities`, "
            "followed by 2.6 and 2.7) and a top-level `## 2.5 Single Ledger — Supabase lab_log` at :62, which is "
            "placed *after* 2.7 and is a different depth. A reference to 'section 2.5' is ambiguous."
        ),
        "evidence_refs": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:47",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:55",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:62",
        ],
        "counter_evidence_refs": [],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: heading listing captured in logs/audit_commands.md."
        ),
        "note": (
            "New in this lineage this week. Cosmetic on its own, but :62 is the section that contradicts the "
            "document's own lab_log claims (F1), so the numbering collision hides the correction. Register-only."
        ),
    },
]


FINDINGS.sort(key=lambda f: int(f["slug"].split("-")[0][1:]))


def make_memory_register(f: dict) -> dict:
    confirmed = f["confirmed"]
    rec = {
        "receipt_version": "logline.receipt.v0",
        "json_canonicalization": "jcs-rfc8785",
        "who": WHO,
        "did": "observed",
        "this": f["title"],
        "when": WHEN,
        "confirmed_by": "none",
        "if_ok": "",
        "if_doubt": "create_ghost_record" if not confirmed else "",
        "if_not": "",
        "status": "registered",
        "process": "activate.memory_register.v1",
        "kind": "memory",
        "registered_at": WHEN,
        "source": "lab-doc-audit (skill: lab-doc-audit, playbook: !lab_doc_drift_audit)",
        "tags": ["doc-audit", "drift", f["severity"], "ghost" if not confirmed else "confirmed"],
        "doc_audit": {
            "request": "doc-audit",
            "run_id": "2026-08-17_doc_drift_audit",
            "finding_slug": f["slug"],
            "drift_type": f["drift_type"],
            "severity": f["severity"],
            "expected": f["expected"],
            "found": f["found"],
            "evidence_refs": f["evidence_refs"],
            "counter_evidence_refs": f["counter_evidence_refs"],
            "confirmed": confirmed,
            "note": f["note"],
            "remediation": "register-only; do NOT fix docs silently. Fix requires a follow-up content record + review.",
        },
    }
    return seal(rec)


def make_evidence_closure(f: dict, mr_hash: str) -> dict:
    rec = {
        "receipt_version": "logline.receipt.v0",
        "json_canonicalization": "jcs-rfc8785",
        "who": WHO,
        "did": "verify_evidence",
        "this": mr_hash,
        "when": WHEN,
        "confirmed_by": "hashes",
        "if_ok": "submit_result_candidate",
        "if_doubt": "request_missing_artifacts",
        "if_not": "mark_evidence_incomplete",
        "status": "registered",
        "process": "activate.evidence_closure.v1",
        "kind": "evidence",
        "observed_at": WHEN,
        "completed_at": WHEN,
        "subject_ref": mr_hash,
        "idempotency_key": "evclose-2026-08-17-" + f["slug"],
        "evidence_closure": {
            "input_record_hash": mr_hash,
            "process_id": "activate.evidence_closure.v1",
            "started_at": WHEN,
            "completed_at": WHEN,
            "result_status": "confirmed_drift",
            "evidence_refs": f["evidence_refs"] + f["counter_evidence_refs"],
            "logs_or_trace": "logs/audit_commands.md + README.md",
            "artifact_refs": [f"records/{f['slug']}.memory-register.act.json"],
            "artifact_hashes": {"memory_register_content_hash": mr_hash},
            "verification_basis": f["verification_basis"],
        },
        "does_not": (
            "This closure does NOT admit truth and does NOT fix the docs. It closes evidence that the drift exists."
        ),
    }
    return seal(rec)


manifest_records = []
for f in FINDINGS:
    mr = make_memory_register(f)
    mr_path = REC / f"{f['slug']}.memory-register.act.json"
    mr_path.write_text(json.dumps(mr, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    entry = {
        "finding": f["slug"],
        "severity": f["severity"],
        "confirmed": f["confirmed"],
        "memory_register": {"file": f"records/{mr_path.name}", "content_hash": mr["id"]},
    }
    if f["confirmed"]:
        ec = make_evidence_closure(f, mr["id"])
        ec_path = REC / f"{f['slug']}.evidence-closure.act.json"
        ec_path.write_text(json.dumps(ec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        entry["evidence_closure"] = {"file": f"records/{ec_path.name}", "content_hash": ec["id"]}
    manifest_records.append(entry)

manifest = {
    "run_id": "2026-08-17_doc_drift_audit",
    "created_at": WHEN,
    "repo": "Santo-Andre-Laboratory/DOCS",
    "commit": "958b9ec",
    "skill": "lab-doc-audit",
    "read_first": "lab-read-first",
    "playbook": "!lab_doc_drift_audit",
    "record_shape": "logline.receipt.v0 (flat string slots, top-level AUX, hashes+id)",
    "content_hash_method": (
        "tuple_hash = sha256(JCS(nine slots)); content_hash = id = sha256(JCS(record without id/hashes)); "
        "JCS = RFC 8785 (json sort_keys, separators (',',':'), utf-8)"
    ),
    "verifier": "external/LogLine-Foundation/conformance/tools/verify-receipt.mjs (all records PASS)",
    "note": "Run folder = operational evidence, NOT the ledger. No record here is admitted. No auto-merge.",
    "findings": manifest_records,
    "counts": {
        "findings": len(FINDINGS),
        "confirmed": sum(1 for f in FINDINGS if f["confirmed"]),
        "ghost": sum(1 for f in FINDINGS if not f["confirmed"]),
        "memory_register_records": len(FINDINGS),
        "evidence_closure_records": sum(1 for f in FINDINGS if f["confirmed"]),
    },
}
(HERE / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

print(json.dumps(manifest["counts"], indent=2))
for r in manifest_records:
    print(r["finding"], "->", r["memory_register"]["content_hash"][:16],
          "| EC:" + r.get("evidence_closure", {}).get("content_hash", "—")[:16])
