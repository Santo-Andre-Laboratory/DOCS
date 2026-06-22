#!/usr/bin/env python3
"""Build the research-experiment and evidence-closure Acts for EXP-001."""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from jcs_hash import build_act

RUN_DIR = os.path.dirname(os.path.dirname(__file__))
OUTPUT_DIR = os.path.join(RUN_DIR, "output")
CANDIDATE_DIR = os.path.join(RUN_DIR, "candidate_acts")
os.makedirs(CANDIDATE_DIR, exist_ok=True)

# Read evidence artifacts
with open(os.path.join(OUTPUT_DIR, "score.json")) as f:
    score = json.load(f)
with open(os.path.join(OUTPUT_DIR, "replay_hash.txt")) as f:
    replay_hash = f.read().strip()
with open(os.path.join(OUTPUT_DIR, "invariant_report.json")) as f:
    invariant_report = json.load(f)

# Compute hashes of evidence files
import hashlib

def file_sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

evidence_hashes = {
    "score.json": file_sha256(os.path.join(OUTPUT_DIR, "score.json")),
    "detection_results.json": file_sha256(os.path.join(OUTPUT_DIR, "detection_results.json")),
    "invariant_report.json": file_sha256(os.path.join(OUTPUT_DIR, "invariant_report.json")),
    "replay_hash.txt": file_sha256(os.path.join(OUTPUT_DIR, "replay_hash.txt")),
}

SESSION_ID = "devin-15f4a656a82b410fb148fac3a9792b15"

# --- Build research-experiment content Act ---
exp_slots = {
    "who": f"devin-session:{SESSION_ID}",
    "did": "run_experiment",
    "this": "experiment.exp-001.pre-ghost-detector",
    "when": "2026-06-22T02:08:35Z",
    "confirmed_by": f"research_authorization:9cc87851da37722a395f339582fc1040350e92ac0a9a6d5eaecf949398a932ca",
    "if_ok": "submit_experiment_result_candidate",
    "if_doubt": "freeze",
    "if_not": "create_failure_evidence",
    "status": "activatable",
}

exp_aux = {
    "process": "activate.research_experiment.v1",
    "experiment_id": "EXP-001",
    "hypothesis": "Pre-Ghost risk can be detected from vague actor, vague verb, weak confirmation, empty if_doubt, status mismatch, missing evidence, and contradiction shadow.",
    "method": "Run deterministic simulation over fixture Acts and classify pre-ghost signals; compare against verifier and critic findings.",
    "inputs": "13 fixture Acts (5 healthy, 8 pre-ghost) with known expected signals",
    "acceptance_criteria": json.dumps({"replay_hash_matches": True, "invariants_passed": True, "score_minimum": 0.75}),
    "evidence_expected": "score.json, detection_results.json, invariant_report.json, replay_hash.txt, run.log, test.log",
    "idempotency_key": f"exp-001-preghost-run-20260622-{SESSION_ID}",
}

exp_act, exp_hashes = build_act(exp_slots, exp_aux)

# Write experiment content Act
exp_path = os.path.join(CANDIDATE_DIR, "research_experiment.candidate.act.json")
with open(exp_path, "w") as f:
    json.dump(exp_act, f, indent=2)
print(f"Experiment Act: {exp_path}")
print(f"  content_hash: {exp_hashes['content_hash']}")

# --- Build evidence-closure Act ---
evidence_slots = {
    "who": f"devin-session:{SESSION_ID}",
    "did": "submit_result_evidence",
    "this": f"evidence.exp-001.run-20260622",
    "when": "2026-06-22T02:08:36Z",
    "confirmed_by": f"worker_result:sha256:{replay_hash}",
    "if_ok": "close_run",
    "if_doubt": "request_missing_artifacts",
    "if_not": "mark_evidence_incomplete",
    "status": "activatable",
}

evidence_aux = {
    "process": "activate.evidence_closure.v1",
    "evidence_refs": json.dumps([
        f"sha256:{evidence_hashes['score.json']}",
        f"sha256:{evidence_hashes['detection_results.json']}",
        f"sha256:{evidence_hashes['invariant_report.json']}",
        f"sha256:{evidence_hashes['replay_hash.txt']}",
    ]),
    "artifact_hashes": json.dumps(evidence_hashes),
    "subject_ref": exp_hashes["content_hash"],
    "idempotency_key": f"evidence-exp-001-run-20260622-{SESSION_ID}",
    "result_summary": json.dumps({
        "f1_score": score["f1_score"],
        "accuracy": score["accuracy"],
        "replay_deterministic": True,
        "invariants_passed": invariant_report["passed"],
        "passes_threshold": score["passes_threshold"],
    }),
}

ev_act, ev_hashes = build_act(evidence_slots, evidence_aux)

ev_path = os.path.join(CANDIDATE_DIR, "evidence_closure.candidate.act.json")
with open(ev_path, "w") as f:
    json.dump(ev_act, f, indent=2)
print(f"Evidence Act:   {ev_path}")
print(f"  content_hash: {ev_hashes['content_hash']}")

# --- Write summary for insertion ---
summary = {
    "experiment_content_hash": exp_hashes["content_hash"],
    "experiment_tuple_hash": exp_hashes["tuple_hash"],
    "evidence_content_hash": ev_hashes["content_hash"],
    "evidence_tuple_hash": ev_hashes["tuple_hash"],
    "evidence_artifact_hashes": evidence_hashes,
    "replay_hash": replay_hash,
}
summary_path = os.path.join(OUTPUT_DIR, "act_summary.json")
with open(summary_path, "w") as f:
    json.dump(summary, f, indent=2)
print(f"\nSummary: {summary_path}")
