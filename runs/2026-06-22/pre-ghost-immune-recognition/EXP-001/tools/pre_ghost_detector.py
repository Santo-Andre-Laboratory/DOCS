#!/usr/bin/env python3
"""
Pre-Ghost Detector v0 — EXP-001

Detects weak Acts that risk becoming Ghost Records or false closures.

Signals detected:
  1. vague_actor     — who is empty or generic placeholder
  2. vague_verb      — did is empty or generic placeholder
  3. weak_confirmation — confirmed_by is empty when status implies confirmation
  4. empty_if_doubt  — if_doubt is empty (no doubt handling declared)
  5. status_mismatch — status contradicts the semantic verb
  6. missing_evidence — evidence-bearing actions with empty evidence_refs
  7. contradiction_shadow — if_ok implies acceptance but did implies rejection (or vice versa)
"""

import json
import sys
from typing import Any

VERBS_IMPLYING_ACCEPTANCE = {
    "admitted", "approved", "merged", "published", "deployed",
    "closed", "completed", "verified", "confirmed",
}

VERBS_IMPLYING_REJECTION = {
    "rejected", "cancelled", "reverted", "removed", "denied",
}

STATUSES_REQUIRING_CONFIRMATION = {
    "admitted", "verified", "activated", "closed", "completed",
}

VERBS_IMPLYING_PROPOSAL = {
    "proposed", "suggested", "drafted", "requested", "submitted",
}

STATUSES_IMPLYING_FINALITY = {
    "admitted", "activated", "closed", "completed", "verified",
}

EVIDENCE_BEARING_DIDS = {
    "closed", "completed", "verified", "submitted", "attached",
    "close_evidence", "attach_evidence", "submit_result_evidence",
}

IF_OK_ACCEPTANCE_MARKERS = {
    "merge", "deploy", "publish", "admit", "accept", "apply", "start",
}

IF_OK_REJECTION_MARKERS = {
    "reject", "cancel", "revert", "deny", "archive", "discard",
}


def detect_vague_actor(act: dict) -> dict | None:
    who = act.get("who", "").strip()
    if not who:
        return {
            "signal": "vague_actor",
            "severity": "high",
            "detail": "who is empty — no identifiable principal",
        }
    return None


def detect_vague_verb(act: dict) -> dict | None:
    did = act.get("did", "").strip()
    if not did:
        return {
            "signal": "vague_verb",
            "severity": "high",
            "detail": "did is empty — no identifiable action",
        }
    return None


def detect_weak_confirmation(act: dict) -> dict | None:
    confirmed_by = act.get("confirmed_by", "").strip()
    status = act.get("status", "").strip()
    if not confirmed_by and status in STATUSES_REQUIRING_CONFIRMATION:
        return {
            "signal": "weak_confirmation",
            "severity": "high",
            "detail": f"confirmed_by is empty but status='{status}' implies confirmation authority",
        }
    return None


def detect_empty_if_doubt(act: dict) -> dict | None:
    if_doubt = act.get("if_doubt", "").strip()
    if not if_doubt:
        return {
            "signal": "empty_if_doubt",
            "severity": "medium",
            "detail": "if_doubt is empty — no declared response to uncertainty",
        }
    return None


def detect_status_mismatch(act: dict) -> dict | None:
    did = act.get("did", "").strip()
    status = act.get("status", "").strip()
    if not did or not status:
        return None
    if did in VERBS_IMPLYING_PROPOSAL and status in STATUSES_IMPLYING_FINALITY:
        return {
            "signal": "status_mismatch",
            "severity": "high",
            "detail": f"did='{did}' implies proposal but status='{status}' implies finality",
        }
    return None


def detect_missing_evidence(act: dict) -> dict | None:
    did = act.get("did", "").strip()
    evidence_refs = act.get("evidence_refs", None)
    if did in EVIDENCE_BEARING_DIDS and isinstance(evidence_refs, list) and len(evidence_refs) == 0:
        return {
            "signal": "missing_evidence",
            "severity": "high",
            "detail": f"did='{did}' is evidence-bearing but evidence_refs is empty",
        }
    return None


def detect_contradiction_shadow(act: dict) -> dict | None:
    did = act.get("did", "").strip()
    if_ok = act.get("if_ok", "").strip().lower()
    if not did or not if_ok:
        return None
    did_rejects = did in VERBS_IMPLYING_REJECTION
    if_ok_accepts = any(m in if_ok for m in IF_OK_ACCEPTANCE_MARKERS)
    did_accepts = did in VERBS_IMPLYING_ACCEPTANCE
    if_ok_rejects = any(m in if_ok for m in IF_OK_REJECTION_MARKERS)
    if did_rejects and if_ok_accepts:
        return {
            "signal": "contradiction_shadow",
            "severity": "high",
            "detail": f"did='{did}' implies rejection but if_ok='{act.get('if_ok', '')}' implies acceptance",
        }
    if did_accepts and if_ok_rejects:
        return {
            "signal": "contradiction_shadow",
            "severity": "high",
            "detail": f"did='{did}' implies acceptance but if_ok='{act.get('if_ok', '')}' implies rejection",
        }
    return None


ALL_DETECTORS = [
    detect_vague_actor,
    detect_vague_verb,
    detect_weak_confirmation,
    detect_empty_if_doubt,
    detect_status_mismatch,
    detect_missing_evidence,
    detect_contradiction_shadow,
]


def analyze_act(act: dict) -> dict:
    """Analyze a single Act for pre-ghost signals."""
    signals = []
    for detector in ALL_DETECTORS:
        result = detector(act)
        if result is not None:
            signals.append(result)

    is_preghost = len(signals) > 0
    severity_order = {"high": 3, "medium": 2, "low": 1}
    max_severity = max(
        (severity_order.get(s["severity"], 0) for s in signals),
        default=0,
    )
    severity_names = {v: k for k, v in severity_order.items()}

    return {
        "fixture_id": act.get("_fixture_id", "unknown"),
        "is_preghost": is_preghost,
        "signal_count": len(signals),
        "max_severity": severity_names.get(max_severity, "none"),
        "signals": signals,
    }


def run_detection(fixture_path: str) -> dict:
    """Run the detector over all fixture Acts."""
    with open(fixture_path) as f:
        fixtures = json.load(f)

    results = []
    for act in fixtures:
        result = analyze_act(act)
        result["expected_preghost"] = act.get("_expected_preghost", None)
        result["expected_signals"] = act.get("_expected_signals", [])
        results.append(result)

    # Score: compare detected vs expected
    true_positives = 0
    true_negatives = 0
    false_positives = 0
    false_negatives = 0
    signal_tp = 0
    signal_fn = 0
    signal_fp = 0

    for r in results:
        expected = r["expected_preghost"]
        detected = r["is_preghost"]
        if expected and detected:
            true_positives += 1
        elif not expected and not detected:
            true_negatives += 1
        elif not expected and detected:
            false_positives += 1
        elif expected and not detected:
            false_negatives += 1

        expected_sigs = set(r["expected_signals"])
        detected_sigs = set(s["signal"] for s in r["signals"])
        signal_tp += len(expected_sigs & detected_sigs)
        signal_fn += len(expected_sigs - detected_sigs)
        signal_fp += len(detected_sigs - expected_sigs)

    total = len(results)
    accuracy = (true_positives + true_negatives) / total if total else 0
    precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) else 0
    recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) else 0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0

    sig_precision = signal_tp / (signal_tp + signal_fp) if (signal_tp + signal_fp) else 0
    sig_recall = signal_tp / (signal_tp + signal_fn) if (signal_tp + signal_fn) else 0

    score = {
        "total_acts": total,
        "true_positives": true_positives,
        "true_negatives": true_negatives,
        "false_positives": false_positives,
        "false_negatives": false_negatives,
        "accuracy": round(accuracy, 4),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4),
        "signal_level": {
            "true_positives": signal_tp,
            "false_negatives": signal_fn,
            "false_positives": signal_fp,
            "precision": round(sig_precision, 4),
            "recall": round(sig_recall, 4),
        },
        "passes_threshold": f1 >= 0.75,
    }

    return {
        "results": results,
        "score": score,
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: pre_ghost_detector.py <fixture_acts.json> [output_dir]")
        sys.exit(1)

    fixture_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "."

    import os
    os.makedirs(output_dir, exist_ok=True)

    output = run_detection(fixture_path)

    # Write score
    score_path = os.path.join(output_dir, "score.json")
    with open(score_path, "w") as f:
        json.dump(output["score"], f, indent=2)
    print(f"Score written to {score_path}")

    # Write full results
    results_path = os.path.join(output_dir, "detection_results.json")
    with open(results_path, "w") as f:
        json.dump(output["results"], f, indent=2)
    print(f"Results written to {results_path}")

    # Print summary
    s = output["score"]
    print(f"\n=== Pre-Ghost Detector v0 — Score ===")
    print(f"Total Acts:       {s['total_acts']}")
    print(f"True Positives:   {s['true_positives']}")
    print(f"True Negatives:   {s['true_negatives']}")
    print(f"False Positives:  {s['false_positives']}")
    print(f"False Negatives:  {s['false_negatives']}")
    print(f"Accuracy:         {s['accuracy']}")
    print(f"Precision:        {s['precision']}")
    print(f"Recall:           {s['recall']}")
    print(f"F1 Score:         {s['f1_score']}")
    print(f"Passes threshold: {s['passes_threshold']}")
    print(f"\nSignal-level precision: {s['signal_level']['precision']}")
    print(f"Signal-level recall:    {s['signal_level']['recall']}")
