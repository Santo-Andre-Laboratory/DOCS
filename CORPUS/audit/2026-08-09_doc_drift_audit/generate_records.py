#!/usr/bin/env python3
"""Generate doc-audit candidates for the 2026-08-09 documentation drift audit.

Emits `logline.receipt.v0` candidates: nine flat string slots, top-level AUX
fields, `tuple_hash` / `content_hash` per the pinned canon schema in
`external/LogLine-Foundation/conformance/schemas/logline.receipt.v0.schema.json`.

Every emitted receipt is candidate material. Nothing here admits truth and
nothing here was written to the ledger.

Run from anywhere:
    python3 CORPUS/audit/2026-08-09_doc_drift_audit/generate_records.py

Verify each emitted receipt against the pinned reference verifier:
    node external/LogLine-Foundation/conformance/tools/verify-receipt.mjs <file>
"""

import hashlib
import json
import pathlib
import subprocess

import rfc8785

REPO = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(__file__).resolve().parent
AUDIT_DIR = "CORPUS/audit/2026-08-09_doc_drift_audit"
OBSERVED_AT = "2026-08-09T23:00:00Z"
COMPLETED_AT = "2026-08-09T23:50:00Z"
SESSION = "https://app.devin.ai/sessions/7e31dfb8cd064589a52cb3e3eb53d1e5"
WHO = "devin:santo-andre-doc-drift-audit"
SLOTS = (
    "who",
    "did",
    "this",
    "when",
    "confirmed_by",
    "if_ok",
    "if_doubt",
    "if_not",
    "status",
)

REPO_COMMIT = subprocess.run(
    ["git", "-C", str(REPO), "rev-parse", "HEAD"],
    capture_output=True,
    text=True,
    check=True,
).stdout.strip()


def file_hash(rel: str) -> str:
    return hashlib.sha256((REPO / rel).read_bytes()).hexdigest()


def seal(receipt: dict) -> dict:
    """Attach tuple_hash / content_hash / id per the canon hash derivations."""
    tuple_hash = hashlib.sha256(
        rfc8785.dumps({k: receipt[k] for k in SLOTS})
    ).hexdigest()
    body = {k: v for k, v in receipt.items() if k not in ("id", "hashes")}
    content_hash = hashlib.sha256(rfc8785.dumps(body)).hexdigest()
    sealed = dict(body)
    sealed["hashes"] = {
        "tuple_hash": tuple_hash,
        "content_hash": content_hash,
        "algorithm": "sha256",
    }
    sealed["id"] = content_hash
    return sealed


FINDINGS = [
    {
        "id": "DRIFT-001",
        "severity": "high",
        "drift_class": "removed_process_referenced",
        "this": "doc_audit.drift.current_runnable_lists_deprecated_devin_session",
        "summary": (
            "CURRENT_RUNNABLE_PROCESSES.md lists activate.devin_session.v1 as active and "
            "runnable now, and omits activate.route_to_devin.v1 entirely. PROCESS_CATALOG.md "
            "marks devin_session.v1 deprecated ('Do not activate new records against these') "
            "and route_to_devin.v1 active."
        ),
        "evidence_refs": [
            "09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md:17",
            "09_processes/lab/PROCESS_CATALOG.md:19-21",
            "09_processes/lab/PROCESS_CATALOG.md:65-71",
            "09_processes/lab/processes/route-to-devin.v1.md:137",
        ],
        "subject_files": [
            "09_processes/lab/CURRENT_RUNNABLE_PROCESSES.md",
            "09_processes/lab/PROCESS_CATALOG.md",
        ],
        "verdict": "confirmed",
    },
    {
        "id": "DRIFT-002",
        "severity": "medium",
        "drift_class": "stale_forward_looking_claim",
        "this": "doc_audit.drift.examples_target_deprecated_devin_session_process",
        "summary": (
            "Process examples still declare AUX.process = activate.devin_session.v1 and "
            "describe route-to-devin as a future possibility ('In a future version, "
            "devin-session.v1 may become route-to-devin.v1'). That transition already landed: "
            "processes/route-to-devin.v1.md exists and is active. One example is even named "
            "research-experiment.route-to-devin.md while citing the deprecated process."
        ),
        "evidence_refs": [
            "09_processes/lab/examples/research-experiment.route-to-devin.md:63",
            "09_processes/lab/examples/research-experiment.route-to-devin.md:70",
            "09_processes/lab/examples/research-experiment.route-to-devin.md:127",
            "09_processes/lab/examples/composition-by-hash.md:262",
            "09_processes/lab/examples/devin-session.complete.md:21",
            "09_processes/lab/examples/devin-session.missing-evidence.md:21",
        ],
        "subject_files": [
            "09_processes/lab/examples/research-experiment.route-to-devin.md",
            "09_processes/lab/examples/composition-by-hash.md",
            "09_processes/lab/examples/devin-session.complete.md",
            "09_processes/lab/examples/devin-session.missing-evidence.md",
        ],
        "verdict": "confirmed",
    },
    {
        "id": "DRIFT-003",
        "severity": "high",
        "drift_class": "contradictory_source_of_truth",
        "this": "doc_audit.drift.ledger_table_lab_log_vs_logline_acts",
        "summary": (
            "Active docs still declare public.lab_log as the Lab ledger, while 00_STRUCTURE.md "
            "rule 10 and 06_CLI_FOUNDERS_GUIDE.md declare public.logline_acts as the single "
            "ledger with lab_log deprecated. 13_DEVIN_WEB_LAB_INTEGRATION.md contradicts "
            "itself: 16 references bind lab_log as canonical memory while its own section 2.5 "
            "states logline_acts is canonical and lab_log deprecated."
        ),
        "evidence_refs": [
            "00_STRUCTURE.md:138",
            "06_CLI_FOUNDERS_GUIDE.md:21",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:10",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:16",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:21",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:62-66",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:348-357",
            "03_UNIVERSAL_INBOX_V3.md:7",
            "04_DYNAMIC_PROJECTIONS.md:7",
            "05_ATTENTION_FIELD.md:7",
            "01_UNIVERSAL_INBOX_V1.md:75",
            "02_UNIVERSAL_INBOX_V2.md:79",
        ],
        "subject_files": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md",
            "03_UNIVERSAL_INBOX_V3.md",
            "04_DYNAMIC_PROJECTIONS.md",
            "05_ATTENTION_FIELD.md",
            "01_UNIVERSAL_INBOX_V1.md",
            "02_UNIVERSAL_INBOX_V2.md",
        ],
        "verdict": "confirmed",
    },
    {
        "id": "DRIFT-004",
        "severity": "high",
        "drift_class": "invented_wiring",
        "this": "doc_audit.drift.nonexistent_repo_santo_andre_laboratory_meu_lab",
        "summary": (
            "Automation and bridge wiring is documented against the GitHub repository "
            "Santo-Andre-Laboratory/Meu-Lab, which does not exist. GET "
            "/repos/Santo-Andre-Laboratory/Meu-Lab returns HTTP 404 and the org contains DOCS, "
            "PROJECTIONS, AUTOMATION, ATLAS. This canonical documentation lives in "
            "Santo-Andre-Laboratory/DOCS. Automations created from these tables would never "
            "fire."
        ),
        "evidence_refs": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:210",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:251-253",
            "14_LAB_ACP_AGENT_PLAN.md:185",
            "14_LAB_ACP_AGENT_PLAN.md:197",
            "cmd: gh api repos/Santo-Andre-Laboratory/Meu-Lab -> HTTP 404 Not Found",
            "cmd: gh repo list Santo-Andre-Laboratory -> DOCS, PROJECTIONS, AUTOMATION, ATLAS",
        ],
        "subject_files": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md",
            "14_LAB_ACP_AGENT_PLAN.md",
        ],
        "verdict": "confirmed",
    },
    {
        "id": "DRIFT-005",
        "severity": "high",
        "drift_class": "canon_shape_violation",
        "this": "doc_audit.drift.process_layer_record_shape_violates_pinned_receipt_canon",
        "summary": (
            "The process layer documents records with a nested when object "
            "(when: {registered_at: ...}) and a nested AUX map, and no id / receipt_version / "
            "hashes / json_canonicalization. The pinned canon "
            "(logline.receipt.v0.schema.json) requires when to be a flat string slot, AUX to "
            "be top-level fields, and id + hashes + receipt_version + json_canonicalization to "
            "be present. CORPUS/.devin/rules/canon-boundary.md states the same rule: nine flat "
            "string slots, rich structure in top-level AUX. Records written from the process "
            "docs as literally shown would fail the pinned reference verifier."
        ),
        "evidence_refs": [
            "09_processes/lab/processes/memory-register.v1.md:45-51",
            "09_processes/lab/examples/memory-register.raw.md:9-26",
            "09_processes/lab/REGISTER_DOCTRINE.md:14-27",
            "external/LogLine-Foundation/conformance/schemas/logline.receipt.v0.schema.json:33-41",
            "external/LogLine-Foundation/conformance/schemas/logline.receipt.v0.schema.json:56-62",
            "CORPUS/.devin/rules/canon-boundary.md",
            "cmd: node external/LogLine-Foundation/conformance/tools/verify-receipt.mjs "
            "external/LogLine-Foundation/conformance/vectors/receipt/valid/dan-rested.json -> receipt OK",
        ],
        "subject_files": [
            "09_processes/lab/processes/memory-register.v1.md",
            "09_processes/lab/examples/memory-register.raw.md",
            "09_processes/lab/REGISTER_DOCTRINE.md",
        ],
        "verdict": "confirmed",
    },
    {
        "id": "DRIFT-006",
        "severity": "medium",
        "drift_class": "reference_to_nonexistent_contract",
        "this": "doc_audit.drift.mcp_table_cites_missing_projection_build_contract",
        "summary": (
            "The MCP tool table binds lab.projection_build to the contract file "
            "projection-build.v1.md, which does not exist. PROCESS_CATALOG.md lists "
            "projection-build.v1 and external-effect-airlock.v1 as draft with no contract "
            "document, so the documented tool has no contract to enforce."
        ),
        "evidence_refs": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:355",
            "09_processes/lab/PROCESS_CATALOG.md:55-63",
            "cmd: ls 09_processes/lab/processes -> no projection-build.v1.md, no external-effect-airlock.v1.md",
        ],
        "subject_files": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md",
            "09_processes/lab/PROCESS_CATALOG.md",
        ],
        "verdict": "confirmed",
    },
    {
        "id": "DRIFT-007",
        "severity": "medium",
        "drift_class": "unrunnable_declared_wiring",
        "this": "doc_audit.drift.schedule_declarations_disagree_with_playbook_macros",
        "summary": (
            "Local schedule declarations reference playbooks !lab-doc-audit and "
            "!lab-morning-brief. Devin macros are '!' followed by word characters, so "
            "hyphenated macros cannot resolve; the canonical macros in section 5.1 are "
            "!lab_doc_drift_audit and !lab_morning_brief. Cron and timezone also disagree: "
            "section 6.5 declares daily 9:00 UTC and weekly Sunday 23:00 UTC, the JSON files "
            "declare 08:30 daily and Monday 10:00 Europe/Lisbon."
        ),
        "evidence_refs": [
            "CORPUS/devin/schedules/weekly_doc_drift_audit.schedule.json:6",
            "CORPUS/devin/schedules/daily_morning_brief.schedule.json:6",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:169-173",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:239-241",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:291",
        ],
        "subject_files": [
            "CORPUS/devin/schedules/weekly_doc_drift_audit.schedule.json",
            "CORPUS/devin/schedules/daily_morning_brief.schedule.json",
            "13_DEVIN_WEB_LAB_INTEGRATION.md",
        ],
        "verdict": "confirmed",
    },
    {
        "id": "DRIFT-008",
        "severity": "low",
        "drift_class": "stale_inventory_claim",
        "this": "doc_audit.drift.structure_inventory_and_layer_ranges_stale",
        "summary": (
            "00_STRUCTURE.md claims '309 arquivos uteis. Sem lixo.' The repository tracks 313 "
            "files, the tree omits 17_LAB_FOUNDERS_GUIDE.md and HANDOFF.md, and tracks "
            "test_hello.txt whose entire content is 'hello'. The Belief Layer heading says "
            "(00-08, 11) while listing 12-16, and 12_TERMINOLOGY_TRANSITION.md says root "
            "doctrine is 'Root docs (00-11)' although 12-17 exist."
        ),
        "evidence_refs": [
            "00_STRUCTURE.md:3",
            "00_STRUCTURE.md:10-25",
            "12_TERMINOLOGY_TRANSITION.md:14",
            "cmd: git ls-files | wc -l -> 313",
            "cmd: cat test_hello.txt -> hello",
        ],
        "subject_files": [
            "00_STRUCTURE.md",
            "12_TERMINOLOGY_TRANSITION.md",
            "test_hello.txt",
        ],
        "verdict": "confirmed",
    },
    {
        "id": "DRIFT-009",
        "severity": "low",
        "drift_class": "document_structure_defect",
        "this": "doc_audit.drift.duplicate_section_number_2_5",
        "summary": (
            "13_DEVIN_WEB_LAB_INTEGRATION.md numbers two different sections 2.5: '### 2.5 "
            "Sessions' inside section 2, and a top-level '## 2.5 Single Ledger' placed after "
            "2.7, which breaks reading order."
        ),
        "evidence_refs": [
            "13_DEVIN_WEB_LAB_INTEGRATION.md:47",
            "13_DEVIN_WEB_LAB_INTEGRATION.md:62",
        ],
        "subject_files": ["13_DEVIN_WEB_LAB_INTEGRATION.md"],
        "verdict": "confirmed",
    },
    {
        "id": "GHOST-001",
        "severity": "blocking",
        "drift_class": "evidence_gap",
        "this": "doc_audit.ghost.ledger_state_unverifiable_supabase_project_inactive",
        "summary": (
            "Ledger-state claims could not be verified. Supabase project ipfbjwhnhgbxoynqmfxz "
            "('santoandre.database') reports status INACTIVE and every SQL call failed with "
            "'Connection terminated due to connection timeout'. Existence of "
            "public.logline_acts, removal of public.lab_log, and the 'Pending' status of "
            "migrations/2026-06-21_drop_legacy_lab_log.sql are therefore unknown, not false. "
            "No record from this audit was written to the ledger. Preserved as doubt."
        ),
        "evidence_refs": [
            "mcp supabase get_project(ipfbjwhnhgbxoynqmfxz) -> status INACTIVE",
            "mcp supabase execute_sql -> Failed to run sql query: Connection terminated due to connection timeout",
            "migrations/README.md:27",
            "00_STRUCTURE.md:138",
        ],
        "subject_files": ["migrations/README.md", "00_STRUCTURE.md"],
        "verdict": "unverifiable",
    },
]


def memory_register(f: dict) -> dict:
    ghost = f["verdict"] != "confirmed"
    return {
        "receipt_version": "logline.receipt.v0",
        "who": WHO,
        "did": "observed_ghost_candidate" if ghost else "observed_doc_drift",
        "this": f["this"],
        "when": OBSERVED_AT,
        "confirmed_by": "none",
        "if_ok": "",
        "if_doubt": "archive_inert",
        "if_not": "",
        "status": "registered",
        "json_canonicalization": "jcs-rfc8785",
        "process": "activate.memory_register.v1",
        "kind": "doc_audit",
        "finding_id": f["id"],
        "drift_class": f["drift_class"],
        "severity": f["severity"],
        "verdict": f["verdict"],
        "summary": f["summary"],
        "repo": "Santo-Andre-Laboratory/DOCS",
        "repo_commit": REPO_COMMIT,
        "registered_at": OBSERVED_AT,
        "evidence_refs": f["evidence_refs"],
        "subject_files": f["subject_files"],
        "subject_file_hashes": {p: file_hash(p) for p in f["subject_files"]},
        "source": "lab-doc-audit skill via !lab_doc_drift_audit",
        "devin_session": SESSION,
        "tags": ["doc_audit", "drift", f["drift_class"], f["severity"]],
        "notes": (
            "Memory only. No document was modified by this record and no truth is admitted. "
            "Remediation requires a separate Lab decision."
        ),
    }


def main() -> None:
    manifest = {
        "audit": "santo-andre documentation drift audit",
        "playbook": "!lab_doc_drift_audit",
        "preceded_by": "!lab_read_first",
        "observed_at": OBSERVED_AT,
        "completed_at": COMPLETED_AT,
        "repo": "Santo-Andre-Laboratory/DOCS",
        "repo_commit": REPO_COMMIT,
        "receipt_version": "logline.receipt.v0",
        "hash_rule": "sha256(jcs-rfc8785(receipt)) per pinned canon derivations",
        "ledger_written": False,
        "ledger_write_blocked_by": (
            "supabase project ipfbjwhnhgbxoynqmfxz reports status INACTIVE; see GHOST-001"
        ),
        "records": [],
    }

    confirmed: list[tuple[dict, str]] = []
    for f in FINDINGS:
        receipt = seal(memory_register(f))
        name = f"{f['id'].lower()}.memory-register.candidate.act.json"
        (OUT / name).write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n")
        manifest["records"].append(
            {
                "finding_id": f["id"],
                "file": f"{AUDIT_DIR}/{name}",
                "process": "activate.memory_register.v1",
                "content_hash": receipt["hashes"]["content_hash"],
                "tuple_hash": receipt["hashes"]["tuple_hash"],
                "verdict": f["verdict"],
                "severity": f["severity"],
                "drift_class": f["drift_class"],
            }
        )
        if f["verdict"] == "confirmed":
            confirmed.append((f, receipt["hashes"]["content_hash"]))

    closure = {
        "receipt_version": "logline.receipt.v0",
        "who": WHO,
        "did": "attach_evidence",
        "this": f"{AUDIT_DIR}/REPORT.md",
        "when": COMPLETED_AT,
        "confirmed_by": "hashes",
        "if_ok": "mark_evidence_attached",
        "if_doubt": "create_ghost_record",
        "if_not": "mark_evidence_incomplete",
        "status": "pending_completion",
        "json_canonicalization": "jcs-rfc8785",
        "process": "activate.evidence_closure.v1",
        "process_id": "activate.evidence_closure.v1",
        "kind": "evidence",
        "subject_ref": {
            "repo": "Santo-Andre-Laboratory/DOCS",
            "repo_commit": REPO_COMMIT,
            "audit_dir": AUDIT_DIR,
            "confirmed_finding_hashes": {fid: h for (f, h) in confirmed for fid in [f["id"]]},
            "ghost_finding_ids": [
                f["id"] for f in FINDINGS if f["verdict"] != "confirmed"
            ],
        },
        "idempotency_key": f"doc_drift_audit:{REPO_COMMIT}:2026-08-09",
        "evidence_refs": [
            f"{AUDIT_DIR}/REPORT.md",
            f"{AUDIT_DIR}/generate_records.py",
        ]
        + [r["file"] for r in manifest["records"]],
        "artifact_hashes": {
            f"{AUDIT_DIR}/REPORT.md": file_hash(f"{AUDIT_DIR}/REPORT.md"),
            f"{AUDIT_DIR}/generate_records.py": file_hash(
                f"{AUDIT_DIR}/generate_records.py"
            ),
            **{r["file"]: file_hash(r["file"]) for r in manifest["records"]},
        },
        "started_at": OBSERVED_AT,
        "completed_at": COMPLETED_AT,
        "observed_at": OBSERVED_AT,
        "result_status": "drift_confirmed",
        "logs_or_trace": SESSION,
        "pending_completion_reason": (
            "evidence_store unavailable: supabase project ipfbjwhnhgbxoynqmfxz reports status "
            "INACTIVE and all SQL calls timed out, so this closure is not activatable and was "
            "not written to public.logline_acts. Candidate on disk only."
        ),
        "artifact_hashes_note": (
            "MANIFEST.json is a derived index and is deliberately excluded: it carries this "
            "closure's own hash and cannot be hashed by it."
        ),
        "does_not_claim": [
            "no document was fixed by this closure",
            "no truth admitted",
            "ledger state not verified; see GHOST-001",
        ],
        "devin_session": SESSION,
    }
    closure = seal(closure)
    (OUT / "evidence-closure.candidate.act.json").write_text(
        json.dumps(closure, indent=2, ensure_ascii=False) + "\n"
    )

    manifest["evidence_closure"] = {
        "file": f"{AUDIT_DIR}/evidence-closure.candidate.act.json",
        "process": "activate.evidence_closure.v1",
        "status": "pending_completion",
        "content_hash": closure["hashes"]["content_hash"],
        "tuple_hash": closure["hashes"]["tuple_hash"],
    }
    (OUT / "MANIFEST.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    )

    for r in manifest["records"]:
        print(r["finding_id"], r["verdict"], r["content_hash"])
    print("evidence-closure", closure["hashes"]["content_hash"])


if __name__ == "__main__":
    main()
