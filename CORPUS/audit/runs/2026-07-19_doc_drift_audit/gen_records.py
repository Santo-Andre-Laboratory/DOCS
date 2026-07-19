#!/usr/bin/env python3
"""Generate Lab records for the 2026-07-19 documentation drift audit.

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

WHEN = "2026-07-19T23:00:00Z"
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
        "note": (
            "13_DEVIN_WEB_LAB_INTEGRATION.md is internally contradictory: S66 acknowledges lab_log is "
            "deprecated while S10/S16/S21/S62/S383 and the S347-357 tool table still treat it as canonical."
        ),
    },
    {
        "slug": "f2-current-runnable-processes-deprecated-active",
        "severity": "high",
        "drift_type": "stale_snapshot / removed-process-as-active / contradiction",
        "title": "CURRENT_RUNNABLE_PROCESSES.md lists deprecated `activate.devin_session.v1` as runnable and omits `activate.route_to_devin.v1`",
        "expected": (
            "PROCESS_CATALOG.md lists `activate.route_to_devin.v1` as Active and "
            "`activate.devin_session.v1` as Deprecated ('Do not activate new records against these')."
        ),
        "found": (
            "The generated snapshot (frozen 2026-06-21T17:00:00Z) lists `activate.devin_session.v1` under "
            "'Runnable Now' as active and does not list `activate.route_to_devin.v1` at all."
        ),
        "evidence_refs": [
            "09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:17",
        ],
        "counter_evidence_refs": [
            "09_processes/lab/PROCESS_CATALOG.md:19-21",
            "09_processes/lab/PROCESS_CATALOG.md:65-71",
            "09_processes/lab/processes/devin-session.v1.md:19-25",
        ],
        "confirmed": True,
        "note": (
            "File self-declares 'Generated snapshot, not source of truth' and 'Do not edit manually; "
            "regenerate' — it is stale against the current catalog and must be regenerated, not hand-fixed."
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
        "note": (
            "This drift is the likely upstream cause of F2: a snapshot generator reading frontmatter "
            "`status: active` would classify a deprecated process as runnable."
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
            "'Inserts lab_log row + calls GitHub API', `lab.notification` 'calls notifier'."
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
        "note": (
            "Also compounds F1: the invented tools target the deprecated `lab_log` table."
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
        "note": (
            "NOT confirmed drift. The `lab` CLI source is in a separate repo not available in this session, so "
            "these citations may be accurate there. Preserved as a Ghost: uncertainty, not falsehood. No evidence "
            "in this repo to confirm or refute. Do not close."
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
    idem = "evclose-2026-07-19-" + f["slug"]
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
                "logs_or_trace": "logs/audit_commands.md (ripgrep evidence) + README.md",
                "artifact_refs": [f"records/{f['slug']}.memory-register.act.json"],
                "verification_basis": (
                    "Contradiction is internal to Santo-Andre-Laboratory/DOCS@958b9ec: cited drift lines "
                    "directly conflict with cited counter-evidence lines in the same repo."
                ),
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
    "run_id": "2026-07-19_doc_drift_audit",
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
