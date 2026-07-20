#!/usr/bin/env python3
"""Generate Lab records for the 2026-07-20 weekly documentation drift audit.

Content addressing method (documented, not claimed as CLI output):
  content_hash = "sha256:" + sha256( JCS(record) )
  JCS here = json.dumps(obj, sort_keys=True, separators=(",", ":"),
                        ensure_ascii=False).encode("utf-8")

All record slots contain only strings / arrays / objects of strings, so this
canonicalization matches RFC 8785 for the field types used. This is a Lab run
folder (operational evidence), NOT the ledger. Nothing here is admitted.
"""
import hashlib
import json
import pathlib

HERE = pathlib.Path(__file__).parent
REC = HERE / "records"
REC.mkdir(parents=True, exist_ok=True)

WHEN = "2026-07-20T17:00:00Z"
WHO = "devin_lab_doc_drift_audit"


def content_hash(obj: dict) -> str:
    jcs = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return "sha256:" + hashlib.sha256(jcs.encode("utf-8")).hexdigest()


def register(obj: dict) -> dict:
    """Attach content_hash (as id) computed over the record WITHOUT the hash fields."""
    body = {k: v for k, v in obj.items() if k not in ("content_hash", "id")}
    h = content_hash(body)
    obj["content_hash"] = h
    obj["id"] = h
    return obj


# ---------------------------------------------------------------------------
# Findings. Each has: id, severity, drift_type, expected, found, evidence refs,
# and a confirmed flag (confirmed => also gets an evidence-closure record).
#
# F1-F5 re-verified against Santo-Andre-Laboratory/DOCS@958b9ec (unchanged since
# the 2026-07-19 run; main still has only the initial commit). F6 is new this week.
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
            "Unchanged since 2026-07-19."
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
            "Unchanged since 2026-07-19."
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
            "`status: active` would classify a deprecated process as runnable. Unchanged since 2026-07-19."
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
            "Also compounds F1: the invented tools target the deprecated `lab_log` table. Unchanged since 2026-07-19."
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
            "15_LAB_CLOCK.md:274",
        ],
        "counter_evidence_refs": [
            "(no src/ or crates/ directory exists in Santo-Andre-Laboratory/DOCS at 958b9ec)",
        ],
        "confirmed": False,
        "verification_basis": "",
        "note": (
            "NOT confirmed drift. The `lab` CLI source is in a separate repo not available in this session, so "
            "these citations may be accurate there. Preserved as a Ghost: uncertainty, not falsehood. No evidence "
            "in this repo to confirm or refute. Do not close. Carried over from 2026-07-19; still open."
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
            "The authenticated org repo listing on 2026-07-20 returns exactly ATLAS, AUTOMATION, DOCS, PROJECTIONS; "
            "GET /repos/Santo-Andre-Laboratory/CORPUS returns HTTP 404. This DOCS repo itself is the former CORPUS "
            "corpus (it carries a top-level CORPUS/ directory holding LAB_PACK.md, ECOSYSTEM.md, the rules, skills, "
            "and playbooks). So the doc names a repo that is no longer reachable and omits three repos that exist, "
            "including the one it now lives in."
        ),
        "evidence_refs": [
            "CORPUS/ECOSYSTEM.md:102",
        ],
        "counter_evidence_refs": [
            "logs/audit_commands.md (authenticated GitHub org listing 2026-07-20: ATLAS, AUTOMATION, DOCS, PROJECTIONS)",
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
]


def make_memory_register(f: dict) -> dict:
    confirmed = f["confirmed"]
    rec = {
        "who": WHO,
        "did": "observed",
        "this": f["title"],
        "when": {"registered_at": WHEN},
        "confirmed_by": "none",
        "if_ok": "",
        "if_doubt": "create_ghost_record" if not confirmed else "",
        "if_not": "",
        "status": "registered",
        "AUX": {
            "process": "activate.memory_register.v1",
            "kind": "memory",
            "source": "lab-doc-audit (skill: lab-doc-audit, playbook: !lab-doc-audit)",
            "tags": ["doc-audit", "drift", f["severity"], "ghost" if not confirmed else "confirmed"],
            "doc_audit": {
                "request": "doc-audit",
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
        },
    }
    return register(rec)


def make_evidence_closure(f: dict, mr_hash: str) -> dict:
    idem = "evclose-2026-07-20-" + f["slug"]
    rec = {
        "who": WHO,
        "did": "verify_evidence",
        "this": mr_hash,
        "when": {"observed_at": WHEN, "completed_at": WHEN},
        "confirmed_by": "hashes",
        "if_ok": "submit_result_candidate",
        "if_doubt": "request_missing_artifacts",
        "if_not": "mark_evidence_incomplete",
        "status": "registered",
        "AUX": {
            "process": "activate.evidence_closure.v1",
            "kind": "evidence",
            "subject_ref": mr_hash,
            "evidence_refs": f["evidence_refs"] + f["counter_evidence_refs"],
            "artifact_hashes": {
                "memory_register_content_hash": mr_hash,
            },
            "idempotency_key": idem,
            "evidence": {
                "input_record_hash": mr_hash,
                "process_id": "activate.evidence_closure.v1",
                "started_at": WHEN,
                "completed_at": WHEN,
                "result_status": "confirmed_drift",
                "logs_or_trace": "logs/audit_commands.md (ripgrep + GitHub API evidence) + README.md",
                "artifact_refs": [f"records/{f['slug']}.memory-register.act.json"],
                "verification_basis": f["verification_basis"],
            },
            "does_not": "This closure does NOT admit truth and does NOT fix the docs. It closes evidence that the drift exists.",
        },
    }
    return register(rec)


manifest_records = []
for f in FINDINGS:
    mr = make_memory_register(f)
    mr_path = REC / f"{f['slug']}.memory-register.act.json"
    mr_path.write_text(json.dumps(mr, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    manifest_records.append({
        "finding": f["slug"],
        "memory_register": {"file": f"records/{mr_path.name}", "content_hash": mr["content_hash"]},
        "confirmed": f["confirmed"],
        "severity": f["severity"],
    })
    if f["confirmed"]:
        ec = make_evidence_closure(f, mr["content_hash"])
        ec_path = REC / f"{f['slug']}.evidence-closure.act.json"
        ec_path.write_text(json.dumps(ec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        manifest_records[-1]["evidence_closure"] = {
            "file": f"records/{ec_path.name}",
            "content_hash": ec["content_hash"],
        }

manifest = {
    "run_id": "2026-07-20_doc_drift_audit",
    "created_at": WHEN,
    "repo": "Santo-Andre-Laboratory/DOCS",
    "commit": "958b9ec",
    "skill": "lab-doc-audit",
    "playbook": "!lab-doc-audit",
    "content_hash_method": "sha256(JCS(record without content_hash/id)); JCS = json sort_keys, separators (',',':'), utf-8",
    "note": "Run folder = operational evidence, NOT the ledger. No record here is admitted.",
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
    print(r["finding"], "->", r["memory_register"]["content_hash"][:23],
          "| EC:" + (r.get("evidence_closure", {}).get("content_hash", "—")[:23]))
