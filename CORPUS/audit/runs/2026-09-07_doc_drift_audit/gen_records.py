#!/usr/bin/env python3
"""Generate Lab records for the 2026-09-07 weekly documentation drift audit.

F1-F36 are carried from 2026-08-31 (each re-verified at HEAD and against the live registries
this week); F37-F38 are new. The generator is the 2026-08-31 one with the finding list
extended; record shape unchanged. The optional AUX key `resolution` is kept on F27 and F29
(their status changes of 2026-08-31 are part of their history); no finding changed status
this week.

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

WHEN = "2026-09-07T17:00:00Z"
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
# F1-F36 carried from 2026-08-31 and re-verified at Santo-Andre-Laboratory/DOCS@958b9ec
# (main still holds only the initial commit, so every prior line reference still resolves;
# all 176 in-repo anchors were re-resolved programmatically and each finding re-read; the
# live playbook/automation/knowledge registries and HTTP/GitHub probes were re-run and match).
# F37-F38 are new this week. F30-F36 came (2026-08-31) from one then-newly readable source:
# the live Devin Web automation registry (devin_automation_manage).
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
            "Re-verified 2026-09-07: no `cli/`, `src/` or `crates/` path is tracked in this repo, and "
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
            "live Devin Web org playbook registry, 2026-09-07: 16 playbooks, macros "
            "!lab_read_first !lab_morning_brief !lab_weekly_synthesis !lab_doc_drift_audit !lab_custody_audit "
            "!lab_war_room !lab_run_experiment !lab_verify_run !lab_critic !lab_fix_red_gate "
            "!lab_release_evidence !lab_new_agent !lab_new_grammar !lab_ui_lineage !lab_incident_postmortem "
            "!lab_verify_and_criticize (no hyphenated macro present)",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:291-295",
        ],
        "confirmed": True,
        "verification_basis": (
            "External + internal: every playbook in the org was listed and read via devin_playbook_manage on "
            "2026-09-07 (command trace in logs/audit_commands.md); the hyphenated names come from tracked files "
            "at Santo-Andre-Laboratory/DOCS@958b9ec."
        ),
        "note": (
            "New 2026-08-31, re-confirmed 2026-09-07; generalises F14 (which only observed that the two schedule JSONs disagree with doc 13). "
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
            "live Devin Web org, 2026-09-07: 16 playbooks (all Lab-era) and 16 knowledge notes (Lab Structure, "
            "Lab Terminology Transition, Lab Vision, Lab Doctrine, Lab Process Catalog, Lab Content vs Envelope, "
            "Lab Activation States, Lab Field Completion Rules, Lab Formal Foundations, Lab Run Folder Standard, "
            "Lab Devin Boundary, Lab No Fake Green, Lab Research Method, Lab Verification & Critique, "
            "Lab Security & Trust, Lab External References)",
        ],
        "confirmed": True,
        "verification_basis": (
            "External + internal: devin_playbook_manage / devin_knowledge_manage listings on 2026-09-07 corroborate "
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
            "`GET https://passport.minilab.work/` -> HTTP 404 (unauthenticated, 2026-09-07; same result 2026-08-17, 2026-08-24, 2026-09-07). The neighbouring "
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
            "a receipt from the surface's owner. New 2026-08-31, re-confirmed 2026-09-07."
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
            "live Devin Web knowledge note note-12fa235c7f534eba9e9118b23688d318 ('Lab Structure'), read 2026-09-07",
        ],
        "counter_evidence_refs": [
            "working tree: 14_LAB_ACP_AGENT_PLAN.md, 15_LAB_CLOCK.md, 16_LAB_PRODUCTION_RUNBOOK.md, "
            "17_LAB_FOUNDERS_GUIDE.md tracked at 958b9ec",
            "00_STRUCTURE.md:10-25",
        ],
        "confirmed": True,
        "verification_basis": (
            "External + internal: the note body was read via devin_knowledge_manage on 2026-09-07 and compared with "
            "the tracked working tree."
        ),
        "note": (
            "New 2026-08-31 (re-confirmed 2026-09-07), and the first finding in this lineage about a doc surface OUTSIDE the repo. Same root "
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
    {
        "slug": "f23-cli-source-layer-three-sizes-three-layouts",
        "severity": "medium",
        "drift_type": "internal contradiction / claim without evidence",
        "title": "The `lab` CLI source layer is described with three incompatible sizes and three incompatible layouts",
        "expected": (
            "The CLI is doctrine-critical (17_LAB_FOUNDERS_GUIDE.md:162 calls it the ONLY thing that writes to "
            "`logline_acts`), so the docs that describe its source should agree on that source's shape and size."
        ),
        "found": (
            "Three mutually exclusive sizes are given for the same single file: `~/cli/src/main.rs` (1684 lines) "
            "at 06_CLI_FOUNDERS_GUIDE.md:114, `src/main.rs` (1899 lines) at 02_UNIVERSAL_INBOX_V2.md:105, and "
            "`~/cli/src/main.rs` (~3200 lines) at 17_LAB_FOUNDERS_GUIDE.md:162,882. Three layouts are also given: "
            "one file (06_CLI_FOUNDERS_GUIDE.md:14, 15_LAB_CLOCK.md:264, HANDOFF.md:9-45), a workspace of crates "
            "plus command modules (15_LAB_CLOCK.md:216-220), and a further split with a separate `lab-acp` binary "
            "(14_LAB_ACP_AGENT_PLAN.md:252-257). At most one description can be current."
        ),
        "evidence_refs": [
            "06_CLI_FOUNDERS_GUIDE.md:14",
            "06_CLI_FOUNDERS_GUIDE.md:114",
            "02_UNIVERSAL_INBOX_V2.md:105",
            "17_LAB_FOUNDERS_GUIDE.md:162",
            "17_LAB_FOUNDERS_GUIDE.md:882",
            "15_LAB_CLOCK.md:216-220",
            "15_LAB_CLOCK.md:264",
            "14_LAB_ACP_AGENT_PLAN.md:252-257",
            "HANDOFF.md:9-45",
        ],
        "counter_evidence_refs": [
            "working tree at 958b9ec: no `cli/`, `src/`, `crates/` or `lab-acp/` path is tracked "
            "(`git ls-files | grep -c main.rs` -> 0)",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: the cited line-count claims contradict each other "
            "within the repo, independently of whether the CLI repo is reachable."
        ),
        "note": (
            "New 2026-08-31, re-confirmed 2026-09-07. This is the CONFIRMED part of Ghost F5, carved out and upgraded: F5 stays a Ghost "
            "because individual `src/main.rs:NNN` citations may well be accurate in the CLI repo, but the sizes "
            "and layouts here contradict EACH OTHER inside this repo, which no external repo can reconcile. "
            "Verified from the 2026-08-23 daily lineage's D-06, whose per-line references were re-read here; the "
            "mirror-completeness half of that lineage's D-09 is NOT carried (see README negative results). "
            "Register-only: the audit does not decide which size is current."
        ),
    },
    {
        "slug": "f24-current-runnable-processes-claims-absent-generator",
        "severity": "medium",
        "drift_type": "invented wiring / unrunnable instruction",
        "title": "CURRENT_RUNNABLE_PROCESSES.md declares itself a generated snapshot and orders a regeneration that no tracked tool can perform",
        "expected": (
            "A file that says 'Generated snapshot', 'Do not edit this file manually' and 'Update the source process "
            "docs and regenerate' should have a generator in the repo, or should name where the generator lives."
        ),
        "found": (
            "09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:3-8 declares a generated snapshot derived from "
            "'infrastructure availability checks, configuration presence, secret availability, worker online "
            "status, policy enablement' frozen at 2026-06-21T17:00:00Z, and its closing lines repeat the "
            "regeneration order. No generator exists: the file name appears only in prose "
            "(00_STRUCTURE.md:35, 09_processes/lab/README.md:14, 17_LAB_FOUNDERS_GUIDE.md:810), there is no script, "
            "CI job or `lab` subcommand tracked here that emits it, and no readiness-probe artifact is referenced."
        ),
        "evidence_refs": [
            "09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:3-8",
            "09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md (closing 'Do not edit this file manually' block)",
            "00_STRUCTURE.md:35",
            "09_processes/lab/README.md:14",
            "17_LAB_FOUNDERS_GUIDE.md:810",
        ],
        "counter_evidence_refs": [
            "working tree at 958b9ec: no .github/ directory and no CI workflow is tracked; the only tracked "
            "executable script outside external/ and _archive/ is CORPUS/tools/validate_professional_pack.py "
            "(plus CORPUS/.devin/setup.sh), neither of which emits CURRENT_RUNNABLE_PROCESSES.md",
            "the file name appears in exactly 3 tracked prose lines and 0 code/config lines",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: repo-wide search for the file name plus a listing of "
            "tracked script/config files; command trace in logs/audit_commands.md."
        ),
        "note": (
            "New 2026-08-31 (re-confirmed 2026-09-07), and plausibly the mechanism UPSTREAM of F2: an unexecutable regeneration order is how a "
            "'generated' snapshot froze at 2026-06-21 and kept presenting a deprecated process as runnable. "
            "Independently re-verified from the 2026-08-23 daily lineage's D-03. This audit does not decide whether "
            "the fix is to write the generator or to stop calling the file generated."
        ),
    },
    {
        "slug": "f25-draft-process-kind-disagreement",
        "severity": "low",
        "drift_type": "contradiction / claim without evidence",
        "title": "The two Draft processes are given different `kind` values in the catalog and in doc 13, and no design artifact backs 'exist in design'",
        "expected": (
            "A process's class/kind should be identical wherever it is catalogued, and 'exist in design' should "
            "point at a design artifact (a contract file, a TEMPLATE instance, or a design doc)."
        ),
        "found": (
            "09_processes/lab/PROCESS_CATALOG.md:55-63 lists `projection-build.v1` with kind `projection` and "
            "describes both Draft processes as ones that 'exist in design but are not yet implemented or "
            "activated'; 13_DEVIN_WEB_LAB_INTEGRATION.md:118-119 lists the same process as "
            "`activate.projection_build.v1` with kind `rebuildable_read_model`. Neither Draft process has a "
            "contract file in 09_processes/lab/processes/ (which holds TEMPLATE.md plus nine v1 contracts), and no "
            "design document for either is tracked, so 'exist in design' has no artifact."
        ),
        "evidence_refs": [
            "09_processes/lab/PROCESS_CATALOG.md:55-63",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:118-119",
        ],
        "counter_evidence_refs": [
            "09_processes/lab/processes/ listing at 958b9ec: TEMPLATE.md, devin-session.v1.md, "
            "evidence-closure.v1.md, github-check.v1.md, memory-register.v1.md, notification.v1.md, "
            "research-experiment.v1.md, route-to-devin.v1.md, schedule-target.v1.md, worker-run.v1.md",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: the two catalogue surfaces disagree with each other, "
            "and the working-tree listing shows no contract or design file for either Draft process."
        ),
        "note": (
            "New 2026-08-31, re-confirmed 2026-09-07; same family as F10 (doc 13 cites `projection-build.v1.md` as if it existed). Low "
            "severity because Draft state is honestly labelled — the defect is the disagreeing `kind` and the "
            "unbacked 'in design' claim, not the absence of an implementation. Re-verified from the 2026-08-23 "
            "daily lineage's D-08; that lineage's 12_TERMINOLOGY_TRANSITION.md:14 limb is already F18 here."
        ),
    },
    {
        "slug": "f26-corpus-paths-not-rebased-after-consolidation",
        "severity": "low",
        "drift_type": "stale path / un-rebased vendoring",
        "title": "23 path references in 6 CORPUS files resolve only if CORPUS/ is the repository root",
        "expected": (
            "After the corpus was consolidated into Santo-Andre-Laboratory/DOCS as a top-level CORPUS/ directory, "
            "in-doc path references should resolve either from the citing file's directory or from the repo root."
        ),
        "found": (
            "23 backticked path references in 6 files resolve against neither, but do resolve when CORPUS/ is "
            "treated as the root — including the read-first pointers an agent follows: "
            "CORPUS/.devin/rules/lab-law.md:10 (`AGENTS.md`), CORPUS/.devin/instructions.md:9,25,76-83 "
            "(`AGENTS.md`, `ECOSYSTEM.md`, `LAB_PACK.md`, `docs/`, `docs/RESEARCH_METHOD_AND_AUTONOMY.md`, "
            "`docs/VERIFICATION_CRITIQUE_BRIEF_DECISION.md`, `docs/DAILY_WEEKLY_MONTHLY_CYCLES.md`, "
            "`docs/devin/DEVIN_PLATFORM_STRATEGY.md`, `docs/security/SECURITY_AND_TRUST_POLICY.md`, "
            "`docs/quality/LAB_QUALITY_MANUAL.md`), CORPUS/.devin/REVIEW.md:8,30,36-39, "
            "CORPUS/docs/devin/DEVIN_DESKTOP_VSCODE_CUSTOMIZATION.md:51, "
            "CORPUS/docs/devin/DEVIN_EXTENSION_AND_ENVIRONMENT_POLICY.md:22,24,28 and "
            "CORPUS/docs/devin/DEVIN_WEB_ORG_SETUP.md:44 (`devin/playbooks/`)."
        ),
        "evidence_refs": [
            "CORPUS/.devin/rules/lab-law.md:10",
            "CORPUS/.devin/instructions.md:9",
            "CORPUS/.devin/instructions.md:11",
            "CORPUS/.devin/instructions.md:25",
            "CORPUS/.devin/instructions.md:76-83",
            "CORPUS/.devin/REVIEW.md:8",
            "CORPUS/.devin/REVIEW.md:30",
            "CORPUS/.devin/REVIEW.md:36-39",
            "CORPUS/docs/devin/DEVIN_DESKTOP_VSCODE_CUSTOMIZATION.md:51",
            "CORPUS/docs/devin/DEVIN_EXTENSION_AND_ENVIRONMENT_POLICY.md:22",
            "CORPUS/docs/devin/DEVIN_EXTENSION_AND_ENVIRONMENT_POLICY.md:24",
            "CORPUS/docs/devin/DEVIN_EXTENSION_AND_ENVIRONMENT_POLICY.md:28",
            "CORPUS/docs/devin/DEVIN_WEB_ORG_SETUP.md:44",
        ],
        "counter_evidence_refs": [
            "every cited target exists under CORPUS/ at 958b9ec",
            "the same sweep found 0 broken relative Markdown links (these are backticked paths, not links)",
            "CORPUS/.devin/rules/lab-law.md is also an always-on rule file, so its `AGENTS.md` pointer is loaded "
            "into every session in this repo",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: a scripted sweep resolved every backticked "
            "path-shaped token in tracked *.md outside _archive/ and external/ against the citing file's directory, "
            "the repo root, and CORPUS/; script and counts in logs/audit_commands.md."
        ),
        "note": (
            "New 2026-08-31, re-confirmed 2026-09-07. Consequence of the same consolidation as F6: the CORPUS package kept addressing itself "
            "as a repo root. Distinct from F5/F23, whose unresolved paths point at the absent CLI source, not at "
            "files present under another prefix. Verified from the vendoring half of the 2026-08-23 daily lineage's "
            "D-09; that lineage's single count is not reproduced here because this sweep separates the "
            "CORPUS-prefix class (23 in 6 files) from paths that resolve nowhere (55 in 11 files, largely "
            "CLI-repo paths already covered by F5/F23). The mirror-completeness half of D-09 is not carried."
        ),
    },
    {
        "slug": "f27-live-schedule-times-match-no-documented-surface",
        "severity": "high",
        "drift_type": "stale status / documented-vs-live drift",
        "title": "A live recurring schedule drives this audit weekly, while the tracked schedule files still say `draft_not_created` and document different times",
        "expected": (
            "If a Devin Web schedule exists and fires, the tracked schedule files that describe it should not "
            "carry `status: draft_not_created`, and the documented cadence should match the firing cadence."
        ),
        "found": (
            "This session was created by a recurring schedule whose window starts 2026-09-07T17:00:00Z (Monday). "
            "The same weekly slot has fired on seven prior Mondays at ~17:04-17:12Z, corroborated by the commit "
            "timestamps of the resulting audit branches (2026-09-07 17:12Z, 2026-08-17 17:09Z, 2026-08-10 17:07Z, 2026-08-03 17:04Z, "
            "2026-07-27 17:04Z, 2026-07-20 17:06Z, 2026-06-29 17:08Z). The tracked drafts say otherwise: "
            "CORPUS/devin/schedules/weekly_doc_drift_audit.schedule.json has `status: draft_not_created` and "
            "`cron: 0 10 * * 1` in Europe/Lisbon (09:00Z), while 13_DEVIN_WEB_LAB_INTEGRATION.md:241 documents "
            "the weekly audit as Sunday 23:00 UTC and :293 as `0 23 * * 0`. No tracked surface states ~17:00Z "
            "Monday, and no tracked surface acknowledges that the schedule exists at all."
        ),
        "evidence_refs": [
            "this session's own trigger event: schedule:recurring, window_start 1788800400 = 2026-09-07T17:00:00Z",
            "live Devin Web automation registry, 2026-09-07: devin_automation_manage get "
            "auto-ea47f2ec2cbe4c83aa4c2253956ac634 -> name 'CORPUS - Weekly Doc Drift Audit (Monday 14:00 BRT)', "
            "enabled, trigger rrule FREQ=WEEKLY;BYDAY=MO;BYHOUR=17;BYMINUTE=0, max_acu_limit 15, "
            "run-as organization, created 2026-06-16T04:08:21Z by danvoulez, "
            "last invocation 2026-09-07T17:00:20Z (succeeded)",
            "commit timestamps of the seven prior weekly audit branches under origin/devin/*weekly-doc-drift-audit*: "
            "2026-09-07T17:12:07Z, 2026-08-17T17:09:24Z, 2026-08-10T17:07:21Z, 2026-08-03T17:04:46Z, 2026-07-27T17:04:45Z, "
            "2026-07-20T17:06:57Z, 2026-06-29T17:08:33Z",
            "CORPUS/devin/schedules/weekly_doc_drift_audit.schedule.json:2-4",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:241",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:293",
        ],
        "counter_evidence_refs": [],
        "confirmed": True,
        "verification_basis": (
            "External + internal: this session's trigger metadata, the timestamps of the prior weekly audit "
            "branches in this repo, and — since 2026-08-31 — the live Devin Web automation registry entry that "
            "owns the schedule, compared with the tracked schedule files and doc 13."
        ),
        "note": (
            "Carried from 2026-08-24; closed on its unknown axis on 2026-08-31 and re-confirmed 2026-09-07 "
            "(automation unchanged, 'Updated at' 2026-06-16; fired again 2026-09-07T17:00:20Z — this session). Until "
            "2026-08-31 the finding rested on observed firings only, because devin_schedule_manage returns HTTP 403 "
            "(org.schedules.manage not held; still 403 on 2026-09-07). Since then devin_automation_manage IS readable, and it names the owning automation, its "
            "rrule, its budget (15 ACU), its owner and its last invocation. The drift is therefore confirmed at "
            "registry level, not merely inferred: the live rrule is timezone-less BYHOUR=17 (17:00Z) while the "
            "automation's own name says '14:00 BRT' and the tracked draft says `0 10 * * 1` Europe/Lisbon with "
            "`status: draft_not_created` and `max_acu_budget: \"TODO\"` (F16). See F30 for the registry-level "
            "statement. Register-only: the audit does not edit or create schedules or automations."
        ),
        "resolution": (
            "residual unknown from 2026-08-24 (which schedule fires this audit, under whose ownership and "
            "budget) is CLOSED by the automation registry read on 2026-09-07; the documented-vs-live drift "
            "itself remains open"
        ),
    },
    {
        "slug": "f28-three-documented-daily-brief-times",
        "severity": "medium",
        "drift_type": "contradiction / competing temporal surfaces",
        "title": "Three tracked surfaces give three different times for the daily brief, and two different clocks for the Lab day",
        "expected": (
            "One cadence per recurring obligation, or an explicit statement of which temporal surface governs."
        ),
        "found": (
            "The daily brief is documented three times over: 13_DEVIN_WEB_LAB_INTEGRATION.md:239,291 as 09:00 UTC "
            "(`0 9 * * *`), CORPUS/devin/schedules/daily_morning_brief.schedule.json as `30 8 * * *` in "
            "Europe/Lisbon (07:30Z), and CORPUS/schedules/daily_research_clock.yaml:22-24 (documented in "
            "CORPUS/docs/DAILY_WEEKLY_MONTHLY_CYCLES.md:9-24) at 11:00 Europe/Lisbon as "
            "`reporter_agent / draft_daily_brief` inside an 11-slot role clock keyed "
            "`clock_id: santo-andre.daily-research-clock.v1`. The yaml clock is cited as authority by "
            "CORPUS/contracts/registered_daily_research_clock_v1.candidate.act.json:6, so it is not dead material. "
            "No doc says which of the three governs."
        ),
        "evidence_refs": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:239",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:291",
            "CORPUS/devin/schedules/daily_morning_brief.schedule.json:3-5",
            "CORPUS/schedules/daily_research_clock.yaml:1-24",
            "CORPUS/docs/DAILY_WEEKLY_MONTHLY_CYCLES.md:9-24",
            "CORPUS/contracts/registered_daily_research_clock_v1.candidate.act.json:6",
        ],
        "counter_evidence_refs": [
            "15_LAB_CLOCK.md:264-275 describes a fourth mechanism (`lab clock` reading due acts from "
            "logline_acts), i.e. no tracked surface reconciles the three times",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: the three cited surfaces disagree with each other; "
            "file contents captured in logs/audit_commands.md."
        ),
        "note": (
            "New 2026-08-31, re-confirmed 2026-09-07; generalises F14 (which compared only the Devin schedule JSONs with doc 13) by adding "
            "the CORPUS/schedules/*.yaml research clock, a temporal surface no previous run in this lineage had "
            "audited. Paired with F27: none of the three documented times is the observed one. Register-only — "
            "picking the governing clock is an owner decision."
        ),
    },
    {
        "slug": "f29-ghost-autogen-repo-index-notes-not-in-registry-view",
        "severity": "low",
        "drift_type": "conflicting observations of an external registry (GHOST, resolved this week)",
        "title": "GHOST (resolved 2026-08-31): the 8 auto-generated repo index knowledge notes missing from the 2026-08-24 registry view are visible again, so nothing was deleted",
        "expected": (
            "Two audit sessions one day apart should see the same Devin Web knowledge registry, and a repo-scoped "
            "note should be scoped to a repo that resolves."
        ),
        "found": (
            "The 2026-08-23 daily lineage recorded 24 knowledge notes (16 Lab-era + 8 auto-generated repo index "
            "notes); the 2026-08-24 weekly run's view showed 16 and no repo-pinned notes, so this Ghost held open "
            "the question deletion-vs-invisibility. This session's view shows 24 notes — the same 16 Lab-era notes "
            "plus the 8 autogen indexes, including 'Auto-generated (v3.1) index of Santo-Andre-Laboratory/CORPUS' "
            "and indexes of ATLAS, four LogLine-Foundation repos and danvoulez/ENTERPRISE-AGENTS. The notes were "
            "therefore never deleted: the 2026-08-24 view was incomplete. The Ghost resolves in the "
            "invisibility direction, and the substantive drift it was shielding is now registered as F31."
        ),
        "evidence_refs": [
            "2026-08-23 daily lineage report artifacts/report.md:69 (24 notes = 16 Lab-era + 8 autogen repo index)",
            "CORPUS/audit/runs/2026-08-24_doc_drift_audit/README.md:143-153 (the Ghost as opened last week: 16 notes)",
            "live Devin Web knowledge registry, 2026-08-31: knowledge listing -> 'Found 24 knowledge note(s)', "
            "comprising the 16 Lab-era notes and 8 '*-autogen' repo index notes",
            "GET https://api.github.com/repos/Santo-Andre-Laboratory/CORPUS -> HTTP 404 (authenticated, 2026-08-31)",
        ],
        "counter_evidence_refs": [
            "4 of the 16 visible notes (Lab Structure, Lab Terminology Transition, Lab Vision, Lab Doctrine) carry "
            "trigger 'auto', so the registry does surface some auto-triggered notes to this session",
        ],
        "confirmed": False,
        "verification_basis": "",
        "note": (
            "Kept as a Ghost record (confirmed=False) because what it registers is an observation conflict, not a "
            "doc defect — but the conflict is now settled: 24 notes visible on 2026-08-31 refutes deletion. The "
            "lesson for this lineage is methodological: a knowledge-registry count is a per-session view, not a "
            "fact about the org, so counts must be cited with the session that observed them (this is why last "
            "week's run correctly refused to assert the note's contents from another run's report). The content "
            "claim that was withheld last week is made this week only because the note body was read here — see "
            "F31. Register-only: this audit does not edit or delete knowledge notes. 2026-09-07 postscript: this "
            "session's listing returned 16 notes again, yet the same session was handed the body of the CORPUS "
            "autogen note by the knowledge-hint mechanism — so the note exists and the listing is the incomplete "
            "surface. The resolution stands; the per-session-view lesson is reinforced, not weakened."
        ),
        "resolution": (
            "CLOSED 2026-08-31 in the invisibility direction: the 8 autogen notes exist and are visible again; "
            "no deletion occurred. Derived confirmed finding: F31."
        ),
    },
    {
        "slug": "f30-live-automation-registry-contradicts-every-tracked-schedule-surface",
        "severity": "high",
        "drift_type": "documented-vs-live drift / stale status / unlisted automation",
        "title": "Six enabled Devin automations run the Lab, and no tracked file describes any of them",
        "expected": (
            "Per CORPUS/.devin/rules/devin-boundary.md ('Automation must have budget, scope, owner, and kill "
            "switch'; 'No schedule may create external consequences without review'), the automations that "
            "actually drive the Lab should be described by the tracked schedule/automation surfaces — "
            "CORPUS/devin/schedules/*.json and 13_DEVIN_WEB_LAB_INTEGRATION.md sections 8-9."
        ),
        "found": (
            "The live automation registry (readable since 2026-09-07; every automation still shows 'Updated at' 2026-06-13..16, so nothing changed this week) holds SIX enabled "
            "automations, all created by danvoulez between 2026-06-13 and 2026-06-16, all run-as organization: "
            "'CORPUS - Weekly Doc Drift Audit (Monday 14:00 BRT)' (rrule FREQ=WEEKLY;BYDAY=MO;BYHOUR=17, 15 ACU, "
            "last fired 2026-09-07T17:00:20Z — this session), 'CORPUS - Morning Brief (daily 10:00 BRT)' "
            "(FREQ=DAILY;BYHOUR=13, 10 ACU, last fired 2026-09-07T13:00:59Z), 'Santo Andre - Lab Pulse (every 6h)' "
            "(FREQ=HOURLY;INTERVAL=6, 5 ACU, last fired 2026-09-07T12:00:10Z), and three GitHub-triggered ones "
            "(PR opened, check_run failure, tag push). The two tracked schedule JSONs describe two of these "
            "cadences wrongly and still read `status: draft_not_created` with `max_acu_budget: \"TODO\"`; doc 13 "
            "documents different times again (Sunday 23:00 UTC weekly, 09:00 UTC daily) and lists five "
            "automations as 'to create'. NO tracked file mentions the 6-hourly Lab Pulse at all, and no tracked "
            "file records that any automation exists, who owns it, or what its ACU budget is."
        ),
        "evidence_refs": [
            "live Devin Web automation registry, 2026-09-07 (devin_automation_manage list -> 'Total: 6'), and "
            "per-automation get for auto-ea47f2ec2cbe4c83aa4c2253956ac634, auto-0ab89ae8e202422aa600b9b66d0a222b, "
            "auto-8b82c1aa14ad46738db75766eb47eb85, auto-cb85040954fa496f8e2d15e752c15601, "
            "auto-c702967bb2f84525b5bbd008c05ef4bc, auto-81f4d9313f634a21a07678a78ff8fbc8",
            "CORPUS/devin/schedules/weekly_doc_drift_audit.schedule.json:2-8",
            "CORPUS/devin/schedules/daily_morning_brief.schedule.json:2-8",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:239-241",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:245 ('Create the following 9 automations') and :249-253",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:288-295 (five documented schedules, none at the live times)",
            "CORPUS/.devin/rules/devin-boundary.md:11",
            "CORPUS/.devin/rules/devin-boundary.md:13",
        ],
        "counter_evidence_refs": [
            "each automation DOES carry a max_acu_limit and an invocation window in the live registry (15/10/5 ACU "
            "and 1-per-week / 1-per-day / 4-per-day), so the budget requirement is met in the live layer — the "
            "defect is that no tracked surface records it",
        ],
        "confirmed": True,
        "verification_basis": (
            "External + internal: the live automation registry read on 2026-09-07 compared with the tracked "
            "schedule JSONs and doc 13 at Santo-Andre-Laboratory/DOCS@958b9ec. This is the registry-level "
            "statement that F27 could only infer from firing times; devin_schedule_manage remains HTTP 403 "
            "(org.schedules.manage not held), so the classic-schedules surface is still unenumerated and nothing "
            "is asserted about it."
        ),
        "note": (
            "New 2026-08-31 (re-confirmed 2026-09-07) and the highest-value change in the evidence base since this lineage began: the layer "
            "that actually runs the Lab is now observable, and it does not match any tracked description of it. "
            "Supersedes the residual unknown of F27 and gives F14/F16/F28 a live referent. Note the naming drift "
            "inside the live layer too: the rrules are timezone-less UTC hours while the automation names assert "
            "BRT wall-clock times, so the names are only accurate while BRT = UTC-3. Register-only: the audit "
            "neither edited, disabled nor created any automation."
        ),
    },
    {
        "slug": "f31-autogen-knowledge-note-indexes-404-repo-with-unrooted-paths",
        "severity": "medium",
        "drift_type": "stale doc surface outside the repo / stale path",
        "title": "An auto-generated knowledge note is scoped to the 404 CORPUS repo and describes its paths as repo-root-relative",
        "expected": (
            "A repo-scoped knowledge note should be scoped to a repo that resolves, and the paths it teaches "
            "should resolve in the repo an agent actually works in."
        ),
        "found": (
            "Note note-Santo-Andre-Laboratory-CORPUS-c4d8c3b8-autogen ('Auto-generated (v3.1) index of "
            "Santo-Andre-Laboratory/CORPUS', scope 'when working in repo Santo-Andre-Laboratory/CORPUS') is "
            "injected into sessions like this one and presents a top-level structure of `LAB_PACK.md`, "
            "`packs/santo-andre-lab/`, `packs/santo-andre-lab/vectors/`, `research/fronts/` and `pack.act.json`. "
            "Against the repo that exists: the first four resolve only under the `CORPUS/` prefix and "
            "`pack.act.json` resolves nowhere at that path (the tracked file is "
            "CORPUS/packs/santo-andre-lab/pack.act.json). The scope repo itself returns HTTP 404."
        ),
        "evidence_refs": [
            "live Devin Web knowledge note note-Santo-Andre-Laboratory-CORPUS-c4d8c3b8-autogen, body read "
            "2026-09-07 (sections 'Top-Level Structure' and 'Purpose')",
            "GET https://api.github.com/repos/Santo-Andre-Laboratory/CORPUS -> HTTP 404 (authenticated, 2026-09-07)",
            "path resolution at DOCS@958b9ec: CORPUS/LAB_PACK.md, CORPUS/packs/santo-andre-lab, "
            "CORPUS/packs/santo-andre-lab/vectors, CORPUS/research/fronts EXIST; LAB_PACK.md, packs/, "
            "research/fronts, pack.act.json and CORPUS/pack.act.json do NOT",
        ],
        "counter_evidence_refs": [
            "the note's conceptual content (Act, Envelope, Gate, Lens, Candidate, Ghosting, register-only) is "
            "consistent with CORPUS/LAB_PACK.md, so only its scope and paths are drift, not its substance",
        ],
        "confirmed": True,
        "verification_basis": (
            "External + internal: the note body was read in this session (not taken from another run's report, "
            "which is why the 2026-08-24 run correctly declined to assert it) and each path it names was "
            "resolved against the working tree."
        ),
        "note": (
            "New 2026-08-31, re-confirmed 2026-09-07; the confirmed core of the resolved Ghost F29, and the same defect class as F26 "
            "(CORPUS addressing itself as a repo root) on a surface a repo PR cannot fix: knowledge notes are "
            "edited in Devin Web, and F22 already records that this out-of-repo surface drifts independently. "
            "Register-only: this audit does not edit or delete knowledge notes."
        ),
    },
    {
        "slug": "f32-live-automation-prompts-cite-nonexistent-macros-repo-and-tool",
        "severity": "high",
        "drift_type": "invented wiring / unrunnable instruction (live layer)",
        "title": "Live automation prompts order work through a macro, a repo and a CLI tool that do not exist",
        "expected": (
            "An enabled automation's prompt should name playbook macros that resolve in the org registry and "
            "repos/tools that exist."
        ),
        "found": (
            "The weekly audit automation's prompt says 'using the !lab_doc_audit playbook' — no such macro exists "
            "(the live macro is !lab_doc_drift_audit); this session received that prompt verbatim. The 6-hourly "
            "'Lab Pulse' automation's prompt says 'Run the Santo Andre Morning War Room playbook (!war_room). "
            "Clone lab-bootstrap, validate all .act.json files with loglinecanon, run the test suite' — the live "
            "macro is !lab_war_room, GET /repos/Santo-Andre-Laboratory/lab-bootstrap returns HTTP 404, and "
            "neither `lab-bootstrap` nor `loglinecanon` appears in any tracked file outside _archive/. That "
            "automation has fired as recently as 2026-09-07T12:00:10Z and is reported as 'succeeded'."
        ),
        "evidence_refs": [
            "live automation auto-ea47f2ec2cbe4c83aa4c2253956ac634 action prompt (read 2026-09-07): '!lab_doc_audit'",
            "live automation auto-8b82c1aa14ad46738db75766eb47eb85 action prompt (read 2026-09-07): '!war_room', "
            "'Clone lab-bootstrap', 'validate all .act.json files with loglinecanon'",
            "live playbook registry 2026-09-07: 16 playbooks; macros !lab_doc_drift_audit and !lab_war_room; "
            "no !lab_doc_audit and no !war_room",
            "GET https://api.github.com/repos/Santo-Andre-Laboratory/lab-bootstrap -> HTTP 404 (authenticated, "
            "2026-09-07); org repos are ATLAS, AUTOMATION, DOCS, PROJECTIONS",
            "grep -rn 'lab-bootstrap|loglinecanon' over tracked *.md outside _archive/ -> 0 matches",
        ],
        "counter_evidence_refs": [],
        "confirmed": True,
        "verification_basis": (
            "External: live automation prompts and playbook registry read 2026-09-07, plus authenticated GitHub "
            "probes and a tracked-file grep. The 'succeeded' status of the Lab Pulse runs is the registry's own "
            "report and is NOT evidence that the ordered work happened — this audit did not read those sessions."
        ),
        "note": (
            "New 2026-08-31, re-confirmed 2026-09-07. F16 found the hyphenated macro namespace in tracked files; this is the same defect "
            "one layer out, in the live automation layer, where it is executable: an enabled automation with a "
            "5-ACU budget fires four times a day carrying instructions that cannot be followed as written, and "
            "its 'succeeded' runs are precisely the fake-green shape CORPUS/.devin/rules/no-fake-green.md "
            "forbids. This finding is also self-referential evidence: this very audit was requested with a "
            "macro that does not exist. Register-only — fixing the prompts is an owner action in Devin Web."
        ),
    },
    {
        "slug": "f33-github-automations-wired-to-404-corpus-repo",
        "severity": "medium",
        "drift_type": "stale path / dead wiring (live layer)",
        "title": "Three enabled GitHub automations filter on `Santo-Andre-Laboratory/CORPUS`, a repository that no longer resolves",
        "expected": (
            "Event-triggered automations should filter on repositories that exist — and, after the consolidation "
            "into DOCS, on the repository where the work now happens."
        ),
        "found": (
            "'CORPUS - PR Opened -> Verification', 'CORPUS - CI Failure Investigation' and 'CORPUS - Release Tag "
            "-> Evidence Bundle' are all enabled and all condition on repository.full_name eq "
            "'Santo-Andre-Laboratory/CORPUS', which returns HTTP 404. Their last-invocation fields show the PR "
            "automation last fired 2026-06-16T04:10:08Z (before the consolidation) and the other two never. "
            "Meanwhile every audit branch, PR and CI event of this lineage happens in DOCS, where no automation "
            "is wired — including the PR-verification loop doc 13 presents as the review mechanism."
        ),
        "evidence_refs": [
            "live automations auto-c702967bb2f84525b5bbd008c05ef4bc, auto-81f4d9313f634a21a07678a78ff8fbc8, "
            "auto-cb85040954fa496f8e2d15e752c15601 (read 2026-09-07): repository.full_name eq "
            "Santo-Andre-Laboratory/CORPUS, all enabled",
            "GET https://api.github.com/repos/Santo-Andre-Laboratory/CORPUS -> HTTP 404 (authenticated, 2026-09-07)",
            "GET https://api.github.com/orgs/Santo-Andre-Laboratory/repos -> ATLAS, AUTOMATION, DOCS, PROJECTIONS "
            "(DOCS pushed 2026-09-07T13:08:35Z; still nothing fires on it)",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:210",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:251-253",
        ],
        "counter_evidence_refs": [
            "doc 13:251-253 wires the same three event automations to `Santo-Andre-Laboratory/Meu-Lab` (F11), a "
            "third repository name that also 404s — so the doc and the live layer are wrong in different ways",
        ],
        "confirmed": True,
        "verification_basis": (
            "External + internal: live automation conditions read 2026-09-07, authenticated GitHub org and repo "
            "probes, and doc 13 at DOCS@958b9ec. Whether CORPUS was deleted or renamed is still unknown (F6/F11); "
            "the finding asserts only that the filter value does not resolve for this token."
        ),
        "note": (
            "New 2026-08-31, re-confirmed 2026-09-07. F11 registered the doc-level Meu-Lab wiring; this is the live-layer equivalent and "
            "explains an operational silence rather than a paper contradiction: PRs opened by these audits are "
            "never verified by the automation that exists to verify them. Register-only."
        ),
    },
    {
        "slug": "f34-tracked-mcp-bearer-token-in-public-repo",
        "severity": "critical",
        "drift_type": "security / secret in tracked file / contradiction with own policy",
        "title": "A tracked `.devin/config.local.json` carries an MCP Bearer token in a public repository, in a file its own template says is gitignored",
        "expected": (
            "CORPUS/.devin/rules/security.md:8 and CORPUS/.devin/config.local.json.example require that secrets "
            "never enter docs, prompts, candidate Acts, run reports or screenshots; the example file states in "
            "its `_comment` that config.local.json 'is gitignored - never commit secrets'."
        ),
        "found": (
            "`.devin/config.local.json` is TRACKED at the repo root (since the initial commit 958b9ec) and "
            "contains an `mcpServers` entry pointing at https://mcp.devin.ai/mcp with an Authorization header of "
            "the form 'Bearer <token>'. The repository is PUBLIC (GitHub API: private=false). The only "
            ".gitignore in the repo ignores `.DS_Store` / `**/.DS_Store` and nothing else, so the file the "
            "template calls gitignored is not ignored. The token value is NOT reproduced in this run folder or "
            "in any log here."
        ),
        "evidence_refs": [
            "git ls-files -> .devin/config.local.json is tracked; git log -- .devin/config.local.json -> 958b9ec",
            ".gitignore:1-2 (only .DS_Store entries)",
            "CORPUS/.devin/config.local.json.example:2 ('This file is gitignored - never commit secrets')",
            "CORPUS/.devin/rules/security.md:8",
            "GET https://api.github.com/orgs/Santo-Andre-Laboratory/repos -> DOCS private=false (2026-09-07)",
        ],
        "counter_evidence_refs": [],
        "confirmed": True,
        "verification_basis": (
            "Internal: the tracked file, its history, the repo's .gitignore and the example template, plus the "
            "authenticated GitHub visibility flag. The credential was NOT used, tested, printed or copied — so "
            "whether it is still valid is deliberately UNKNOWN here; validity is not required for the finding."
        ),
        "note": (
            "New to this lineage this week, independently re-verified from the 2026-08-30 daily lineage's "
            "DRIFT-012. It is the only critical-severity finding this lineage has opened, and unlike every other "
            "finding it is not merely a paper defect: a tracked credential in a public repo cannot be closed by "
            "a documentation fix. Owner action (rotate the token, untrack the file, add it to .gitignore, and "
            "decide whether history needs rewriting) sits outside this audit's register-only mandate; the audit "
            "deliberately did not edit, move or delete the file, because doing so silently would destroy the "
            "evidence and would not rotate the credential."
        ),
    },
    {
        "slug": "f35-always-on-rules-assert-superseded-gate-as-current-authority",
        "severity": "medium",
        "drift_type": "superseded terminology asserted as current authority",
        "title": "Always-on rule files make the ActGraph-era Gate the current admission authority",
        "expected": (
            "12_TERMINOLOGY_TRANSITION.md:28-31 supersedes the Gate: the current terms are 'activation boundary' "
            "/ 'process contract evaluator', and the path is 'register -> evaluate -> activate', explicitly "
            "replacing 'Candidate -> Gate -> Act'."
        ),
        "found": (
            "CORPUS/.devin/rules/canon-boundary.md:14-15 — an always-on rule file, loaded into every session in "
            "this repo — states 'Devin output is always candidate until it passes the Gate' and 'Only the Gate "
            "admits consequence'. CORPUS/.devin/instructions.md:34,37 and CORPUS/.devin/REVIEW.md:10 repeat it. "
            "No tracked file defines a current Gate component, and PROCESS_CATALOG.md/FIELD_COMPLETION_RULES.md "
            "define admission through process contracts and activation states instead."
        ),
        "evidence_refs": [
            "CORPUS/.devin/rules/canon-boundary.md:14-15",
            "CORPUS/.devin/instructions.md:34",
            "CORPUS/.devin/instructions.md:37",
            "CORPUS/.devin/REVIEW.md:10",
            "12_TERMINOLOGY_TRANSITION.md:28",
            "12_TERMINOLOGY_TRANSITION.md:31",
        ],
        "counter_evidence_refs": [
            "the rules' intent (no auto-admit; Devin output is candidate) is doctrinally correct and matches "
            "09_processes/lab/PROCESS_CATALOG.md — only the authority it names is superseded, which is why this "
            "is terminology drift and not a policy defect",
            "12_TERMINOLOGY_TRANSITION.md:33 keeps 'Gate' as a *component* name inside Lab core, so the term is "
            "not banned outright; asserting it as the admitting authority is what conflicts",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to DOCS@958b9ec: the always-on rule text conflicts with the tracked term map that "
            "supersedes it."
        ),
        "note": (
            "New to this lineage this week, independently re-verified from the daily lineage's DRIFT-010. It is "
            "the highest-reach instance of ActGraph-era terminology left in the repo, because .devin/rules/ is "
            "injected into every session automatically — the same reach argument as F26's lab-law.md pointers. "
            "Register-only."
        ),
    },
    {
        "slug": "f36-automations-grant-no-mcp-tools-while-doc13-designs-around-them",
        "severity": "medium",
        "drift_type": "planned-as-verified / design vs live configuration",
        "title": "Every live automation grants zero MCP servers, while doc 13's automation design routes work through MCP write tools",
        "expected": (
            "13_DEVIN_WEB_LAB_INTEGRATION.md:210,347-357 designs the automation loop around `lab.*` MCP tools "
            "that register memory and write to the ledger, so automations meant to execute that loop would need "
            "MCP servers attached."
        ),
        "found": (
            "All six live automations report 'MCP servers: (none - triggered sessions get NO MCP tools; set "
            "tools.mcp_servers to enable MCP servers)'. The sessions those automations start therefore cannot "
            "call any `lab.*` tool, and no such MCP server is registered anywhere this audit can observe. The "
            "ledger-writing step of every documented automation is unreachable in the configuration that runs."
        ),
        "evidence_refs": [
            "live automation registry, 2026-09-07: all six automations report 'MCP servers: (none ...)'",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:210",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:347-357",
        ],
        "counter_evidence_refs": [
            "the absence of MCP write tools is *compliant* with CORPUS/.devin/rules/security.md:12 ('Privileged "
            "write MCP tools must be off by default'), so the live configuration is the safer one and doc 13 is "
            "the surface that should change",
        ],
        "confirmed": True,
        "verification_basis": (
            "External + internal: the live automation registry read 2026-09-07 against doc 13 at DOCS@958b9ec. "
            "Scope limit: this observes the automations' tool grant only; it does NOT claim that no lab MCP "
            "server exists anywhere, which F4/F7/F9 already hold open."
        ),
        "note": (
            "New 2026-08-31, re-confirmed 2026-09-07; the live-configuration counterpart of F4 (invented MCP write wiring). F4 says the "
            "tool table describes tools with no observable implementation; F36 adds that even if they existed, "
            "the automations documented to use them are configured with no MCP access at all. Register-only."
        ),
    },
    {
        "slug": "f37-evidence-store-infra-declared-but-defined-nowhere",
        "severity": "medium",
        "drift_type": "invented wiring / missing evidence / catalog category contradiction",
        "title": "Two process contracts wake and require `evidence_store`, an infrastructure component defined nowhere in the repo; the catalog lists one of them as plainly Active anyway",
        "expected": (
            "PROCESS_CATALOG.md:9,17,29 defines its tiers by infrastructure: 'Always available' = no external "
            "infrastructure; 'Active' = can run when required infrastructure is available; 'Active but "
            "Infra-Dependent' = requires infrastructure that may not be configured. A process that declares "
            "`requires_infra: evidence_store` should sit in the infra-dependent tier (as worker_run does for "
            "`local_worker`), and the component it names should be defined or pointed to somewhere in the repo "
            "(docs 06/13/15/16/17, CORPUS/mcp, HANDOFF.md, or a process file)."
        ),
        "found": (
            "`evidence-closure.v1.md:9-12` and `research-experiment.v1.md:11,14` declare `wakes`/`requires_infra: "
            "evidence_store`; TEMPLATE.md:10,12 offers it as a legal infra value; doc 13:109,114, doc 17:267,272, "
            "PROCESS_CATALOG.md:24 and CURRENT_RUNNABLE_PROCESSES.md:18 repeat it as the wake target. No tracked "
            "file outside `_archive/` defines, describes, configures or implements an `evidence_store` — a "
            "repo-wide search for the token returns only those declarations. Yet PROCESS_CATALOG.md places "
            "evidence_closure under 'Active' (:15-26) next to route_to_devin, while worker_run — whose "
            "`local_worker` dependency has exactly the same shape — sits under 'Active but Infra-Dependent' (:35). "
            "Every audit run in this lineage (this one included) emits `activate.evidence_closure.v1` records "
            "whose contract names infrastructure that does not observably exist; the records remain register-only "
            "candidates, so nothing is falsely closed, but the contract's own activation precondition is unmet by "
            "definition."
        ),
        "evidence_refs": [
            "09_processes/lab/processes/evidence-closure.v1.md:9-12",
            "09_processes/lab/processes/research-experiment.v1.md:11",
            "09_processes/lab/processes/research-experiment.v1.md:14",
            "09_processes/lab/processes/TEMPLATE.md:10",
            "09_processes/lab/processes/TEMPLATE.md:12",
            "09_processes/lab/PROCESS_CATALOG.md:24",
            "09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:18",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:109",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:114",
            "17_LAB_FOUNDERS_GUIDE.md:267",
            "17_LAB_FOUNDERS_GUIDE.md:272",
            "repo-wide search 2026-09-07 for `evidence_store` in tracked *.md/*.json outside _archive/: 13 hits, all declarations above, 0 definitions",
        ],
        "counter_evidence_refs": [
            "09_processes/lab/PROCESS_CATALOG.md:9",
            "09_processes/lab/PROCESS_CATALOG.md:17",
            "09_processes/lab/PROCESS_CATALOG.md:29",
            "09_processes/lab/PROCESS_CATALOG.md:35",
            "09_processes/lab/processes/worker-run.v1.md:9-12",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: the declarations and the tier definitions are in the "
            "same catalog file; the absence of any definition is a whole-tree negative search, reproducible from "
            "logs/audit_commands.md. Scope limit: an evidence store may exist outside this repo (e.g. in the CLI "
            "repo, F5/F23); this finding is about the repo asserting a dependency it never documents."
        ),
        "note": (
            "New 2026-09-07. Independently re-verified at HEAD after the parallel 2026-09-06 lineage "
            "(09_processes/lab/audits/2026-09-06_doc_drift/, DA-07) flagged `evidence_store` as a ghost inside a "
            "broader MCP-wiring finding; here it is carved out on its own because the catalog-tier contradiction "
            "is a confirmable in-repo defect, not a ghost. Sibling of F4 (MCP tools with no implementation) and "
            "F24 (generator that does not exist): a name is used as if it were wiring. Register-only."
        ),
    },
    {
        "slug": "f38-belief-layer-docs-keep-gate-as-current-admission-mechanism",
        "severity": "medium",
        "drift_type": "superseded terminology as current mechanism / contradiction with 12_TERMINOLOGY_TRANSITION",
        "title": "Active belief-layer docs and all ten research-front profiles still describe the Gate as the current admission mechanism, which 12_TERMINOLOGY_TRANSITION.md supersedes",
        "expected": (
            "12_TERMINOLOGY_TRANSITION.md:28 maps Gate -> 'activation boundary / process contract evaluator' and "
            ":31 maps 'Candidate -> Gate -> Act' -> 'register -> evaluate -> activate'; :14 scopes the transition to "
            "the active root docs; :33 keeps 'Gate' only as a component name inside 'Lab core', and the doc "
            "allows ActGraph-era terms for historical reference only. Active docs should therefore describe "
            "admission as process-contract activation, not as passing a Gate."
        ),
        "found": (
            "04_DYNAMIC_PROJECTIONS.md:129-172 builds its 'cognitive loop' on 'the gate checks / gate accepts / the "
            "gate runs `lab cite` ... and admits' in the present tense; 05_ATTENTION_FIELD.md:152,687 asks whether a "
            "record 'require[s] gate admission'; 16_LAB_PRODUCTION_RUNBOOK.md:177 assigns `lab-8gb` 'the canonical "
            "clock and admission gate'; 10_FORMAL_FOUNDATIONS_OF_LOGLINE.md:468-469 states Axiom A15 'Gate "
            "explicitness' and :1083 tests 'the gate it declares'; all ten 10_research/fronts/*/profile.md:29 "
            "read 'This front does not admit findings without Dan/Gate'; and "
            "10_research/fronts/human-ai-relay-as-actstream/CARD_LENS.md:4,22,35,41,44 makes 'the gate' the only "
            "thing that turns a card into an admitted Act. None of these is marked historical. CORPUS/LAB_PACK.md:122-157 "
            "also builds the flow on 'gate validates', but it is a Lab-Pack-era pack document, not a root doc, and "
            "is cited as context only."
        ),
        "evidence_refs": [
            "04_DYNAMIC_PROJECTIONS.md:129",
            "04_DYNAMIC_PROJECTIONS.md:136-137",
            "04_DYNAMIC_PROJECTIONS.md:142",
            "04_DYNAMIC_PROJECTIONS.md:155",
            "04_DYNAMIC_PROJECTIONS.md:170",
            "05_ATTENTION_FIELD.md:152",
            "05_ATTENTION_FIELD.md:687",
            "16_LAB_PRODUCTION_RUNBOOK.md:177",
            "10_FORMAL_FOUNDATIONS_OF_LOGLINE.md:468-469",
            "10_FORMAL_FOUNDATIONS_OF_LOGLINE.md:1083",
            "10_research/fronts/ghost-records/profile.md:29",
            "10_research/fronts/tuple-chemistry/profile.md:29",
            "10_research/fronts/human-ai-relay-as-actstream/CARD_LENS.md:4",
            "10_research/fronts/human-ai-relay-as-actstream/CARD_LENS.md:22",
            "10_research/fronts/human-ai-relay-as-actstream/CARD_LENS.md:35",
            "10_research/fronts/human-ai-relay-as-actstream/CARD_LENS.md:41",
            "10_research/fronts/human-ai-relay-as-actstream/CARD_LENS.md:44",
            "repo-wide case-insensitive search 2026-09-07 for the word 'gate' in tracked *.md outside _archive/, external/, CORPUS/audit/, 12_TERMINOLOGY_TRANSITION.md and 15_LAB_CLOCK.md (historical uses): all 10 fronts' profile.md:29 match",
        ],
        "counter_evidence_refs": [
            "12_TERMINOLOGY_TRANSITION.md:14",
            "12_TERMINOLOGY_TRANSITION.md:28",
            "12_TERMINOLOGY_TRANSITION.md:31",
            "12_TERMINOLOGY_TRANSITION.md:33",
            "08_MONGO_AS_INVISIBLE_PROJECTION.md:5 ('It is not a gate' — the only root doc that uses the term negatively, and consistently)",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:84 ('gate admissions' explicitly tagged 'from the ActGraph era' — correct historical use, not flagged)",
            "15_LAB_CLOCK.md (historical lineage references, permitted by 12 — not flagged)",
        ],
        "confirmed": True,
        "verification_basis": (
            "Internal to Santo-Andre-Laboratory/DOCS@958b9ec: each cited line uses Gate/gate as the present admission "
            "mechanism, against 12_TERMINOLOGY_TRANSITION.md:28,31 in the same repo. The doctrinal intent (no "
            "auto-admit) is not in question — only the mechanism named."
        ),
        "note": (
            "New 2026-09-07; the belief-layer generalisation of F35, which covered only the always-on rule files under "
            "CORPUS/.devin/. F35 and F38 together mean the Gate is asserted as admitter in every layer a session "
            "reads: rules, root docs, research fronts. 10_FORMAL_FOUNDATIONS is the delicate case — it is the "
            "doctrinal source, so either A15 should be re-expressed as activation-boundary explicitness or 12 "
            "should say A15 is exempt; this audit registers the contradiction and does not pick. Corroborated by "
            "the 2026-09-06 lineage's DA-04, re-verified line by line here (its `05:152,687`, `16:177`, `10:198` "
            "refs resolve; `10:198` reads 'pre-admission checks' and is NOT counted here). Register-only."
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
            "run_id": "2026-09-07_doc_drift_audit",
            "finding_slug": f["slug"],
            "drift_type": f["drift_type"],
            "severity": f["severity"],
            "expected": f["expected"],
            "found": f["found"],
            "evidence_refs": f["evidence_refs"],
            "counter_evidence_refs": f["counter_evidence_refs"],
            "confirmed": confirmed,
            "note": f["note"],
            **({"resolution": f["resolution"]} if f.get("resolution") else {}),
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
        "idempotency_key": "evclose-2026-09-07-" + f["slug"],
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
    "run_id": "2026-09-07_doc_drift_audit",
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
