#!/usr/bin/env python3
"""Builds the evidence-closure candidate for run DRIFT-AUDIT-001.

Covers only findings confirmed by repository file evidence. GHOST-001 is
excluded: it records an unverifiable claim and has no confirming evidence.
"""
import hashlib
import json
import pathlib

RUN = pathlib.Path(__file__).resolve().parent
WHO = "devin/438dd9395b074b12afe5c10ab46be247"
WHEN = "2026-08-30T23:00:00Z"
RUN_ID = "DRIFT-AUDIT-001"


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


candidates = sorted((RUN / "candidate_acts").glob("*.json"))
logs = sorted((RUN / "logs").glob("*.txt"))

subject_hashes = {}
covered = []
for path in candidates:
    record = json.loads(path.read_text())
    rel = f"candidate_acts/{path.name}"
    subject_hashes[rel] = record["id"]
    if record["confirmed_by"] != "none":
        covered.append(record["finding_id"])

artifact_hashes = dict(subject_hashes)
for path in logs:
    artifact_hashes[f"logs/{path.name}"] = sha256_file(path)
for name in ("gen_candidates.py", "gen_closure.py"):
    artifact_hashes[name] = sha256_file(RUN / name)

closure = {
    "receipt_version": "logline.receipt.v0",
    "who": WHO,
    "did": "verify_evidence",
    "this": f"doc-audit-run:Santo-Andre-Laboratory/DOCS:{RUN_ID}",
    "when": WHEN,
    "confirmed_by": "hashes",
    "if_ok": "mark_evidence_attached",
    "if_doubt": "request_missing_artifacts",
    "if_not": "mark_evidence_incomplete",
    "status": "pending_completion",
    "json_canonicalization": "jcs-rfc8785",
    "process": "activate.evidence_closure.v1",
    "process_class": "evidence",
    "kind": "evidence",
    "subject_ref": f"runs/2026-08-30/doc-audit/{RUN_ID}",
    "subject_repo": "Santo-Andre-Laboratory/DOCS",
    "subject_revision": "958b9ec",
    "idempotency_key": f"doc-audit:{RUN_ID}:958b9ec:evidence-closure:v1",
    "evidence_refs": [f"candidate_acts/{p.name}" for p in candidates]
    + [f"logs/{p.name}" for p in logs],
    "artifact_hashes": artifact_hashes,
    "input_record_hashes": subject_hashes,
    "process_id": "activate.evidence_closure.v1",
    "when_modes": {
        "started_at": WHEN,
        "completed_at": WHEN,
        "observed_at": WHEN,
    },
    "result_status": "drift_confirmed_by_repository_evidence",
    "findings_confirmed": covered,
    "findings_unconfirmed": ["GHOST-001"],
    "logs_or_trace": ["trace/trace.logline.jsonl"] + [f"logs/{p.name}" for p in logs],
    "artifact_refs": sorted(artifact_hashes),
    "evidence_store": "run_folder_local",
    "evidence_store_state": "unavailable:lab_evidence_store_not_provisioned",
    "ledger_target": "public.logline_acts@ipfbjwhnhgbxoynqmfxz",
    "ledger_state": "unwritten",
    "pending_reason": "evidence_store_unavailable;ledger_unreachable:supabase_project_inactive",
    "closure_note": (
        "Closure is scoped to repository file evidence at revision 958b9ec plus the captured "
        "knowledge-note listing. It attaches evidence "
        "and does not admit truth. Runtime claims that depend on the paused ledger or on hosts "
        "outside this repository remain unverified."
    ),
    "run_id": RUN_ID,
    "tags": ["doc-audit", "evidence-closure", "drift"],
}

out = RUN / "admission" / f"{RUN_ID.lower()}.evidence-closure.candidate.act.json"
out.write_text(json.dumps(closure, indent=2, ensure_ascii=True) + "\n")
print(f"wrote {out.relative_to(RUN)} covering {len(covered)} confirmed findings")
