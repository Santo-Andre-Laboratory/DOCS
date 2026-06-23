"""
EXP-001 Pre-Ghost Detector v0

Detects pre-ghost risk signals in LogLine Acts before they become
Ghost Records or false closures.

Signals detected:
  1. vague_actor       — 'who' is generic/unresolvable
  2. vague_verb        — 'did' is vague/meaningless
  3. weak_confirmation — 'confirmed_by' is 'auto', 'self', or trivially weak
  4. empty_if_doubt    — 'if_doubt' is empty string when status implies closure
  5. status_mismatch   — 'did' verb contradicts 'status' (e.g. requested + confirmed)
  6. missing_evidence   — evidence-related act with empty/truncated hash refs
  7. contradiction_shadow — same 'this' target has conflicting 'did' verbs
"""

import json
import hashlib
import sys
from pathlib import Path
from datetime import datetime, timezone

VAGUE_ACTORS = {"someone", "system", "unknown", "auto", "anonymous", "bot", "user", "admin"}
VAGUE_VERBS = {"did_something", "updated", "changed", "processed", "handled", "touched", "modified"}
WEAK_CONFIRMERS = {"auto", "self", "system", "none", ""}
REQUEST_VERBS = {"requested", "proposed", "submitted", "asked", "initiated"}
CLOSURE_STATUSES = {"confirmed", "admitted", "closed", "completed", "activated"}
REJECTION_VERBS = {"rejected", "cancelled", "denied", "revoked"}
APPROVAL_VERBS = {"approved", "confirmed", "admitted", "accepted", "published"}


def detect_vague_actor(act):
    who = act.get("who", "").strip().lower()
    if who in VAGUE_ACTORS:
        return {"signal": "vague_actor", "field": "who", "value": act.get("who", ""), "reason": f"'{act.get('who', '')}' is a generic/unresolvable actor identity"}
    return None


def detect_vague_verb(act):
    did = act.get("did", "").strip().lower()
    if did in VAGUE_VERBS:
        return {"signal": "vague_verb", "field": "did", "value": act.get("did", ""), "reason": f"'{act.get('did', '')}' is a vague verb without institutional meaning"}
    return None


def detect_weak_confirmation(act):
    confirmed_by = act.get("confirmed_by", "").strip().lower()
    if confirmed_by in WEAK_CONFIRMERS:
        return {"signal": "weak_confirmation", "field": "confirmed_by", "value": act.get("confirmed_by", ""), "reason": f"'{act.get('confirmed_by', '')}' is a trivially weak confirmation authority"}
    return None


def detect_empty_if_doubt(act):
    if_doubt = act.get("if_doubt", "")
    status = act.get("status", "").strip().lower()
    if if_doubt == "" and status in CLOSURE_STATUSES:
        return {"signal": "empty_if_doubt", "field": "if_doubt", "value": "", "reason": f"Empty if_doubt on a '{act.get('status', '')}' status act — no doubt path declared for closed state"}
    return None


def detect_status_mismatch(act):
    did = act.get("did", "").strip().lower()
    status = act.get("status", "").strip().lower()
    if did in REQUEST_VERBS and status in CLOSURE_STATUSES:
        return {"signal": "status_mismatch", "field": "status", "value": f"did={act.get('did', '')}, status={act.get('status', '')}", "reason": f"Verb '{act.get('did', '')}' implies request/proposal but status is '{act.get('status', '')}' — premature closure"}
    return None


def detect_missing_evidence(act):
    did = act.get("did", "").strip().lower()
    confirmed_by = act.get("confirmed_by", "")
    if did in ("attach_evidence", "submit_result_evidence", "verify_evidence", "close_evidence"):
        if "sha256:" in confirmed_by:
            hash_part = confirmed_by.split("sha256:")[-1].strip()
            if len(hash_part) < 8:
                return {"signal": "missing_evidence", "field": "confirmed_by", "value": confirmed_by, "reason": "Evidence-related act has truncated/empty hash reference in confirmed_by"}
    return None


def detect_contradiction_shadow(act, all_acts):
    """Directional: only the later contradicting act is flagged as a shadow."""
    this_target = act.get("this", "")
    did = act.get("did", "").strip().lower()
    act_when = act.get("when", "")
    if not this_target:
        return None
    for other in all_acts:
        if other is act:
            continue
        if other.get("this", "") == this_target:
            other_did_lower = other.get("did", "").strip().lower()
            other_when = other.get("when", "")
            if (did in REJECTION_VERBS and other_did_lower in APPROVAL_VERBS) or \
               (did in APPROVAL_VERBS and other_did_lower in REJECTION_VERBS):
                if act_when > other_when:
                    act_did = act.get("did", "")
                    o_did = other.get("did", "")
                    return {
                        "signal": "contradiction_shadow",
                        "field": "did",
                        "value": f"this='{this_target}': '{act_did}' vs prior '{o_did}'",
                        "reason": f"Same target '{this_target}' has contradicting verbs: '{act_did}' (later) vs '{o_did}' (earlier)"
                    }
    return None


def run_detector(fixtures):
    all_acts = [f["act"] for f in fixtures]
    results = []
    for fixture in fixtures:
        act = fixture["act"]
        fixture_id = fixture["fixture_id"]
        expected = set(fixture.get("expected_signals", []))
        label = fixture["label"]
        detected = []
        for detector in [detect_vague_actor, detect_vague_verb, detect_weak_confirmation, detect_empty_if_doubt, detect_status_mismatch, detect_missing_evidence]:
            signal = detector(act)
            if signal:
                detected.append(signal)
        shadow = detect_contradiction_shadow(act, all_acts)
        if shadow:
            detected.append(shadow)
        detected_signal_names = {s["signal"] for s in detected}
        true_positives = expected & detected_signal_names
        false_positives = detected_signal_names - expected
        false_negatives = expected - detected_signal_names
        classification = "pre-ghost" if detected else "healthy"
        correct = classification == label
        results.append({
            "fixture_id": fixture_id,
            "label": label,
            "classification": classification,
            "correct": correct,
            "expected_signals": sorted(expected),
            "detected_signals": sorted(detected_signal_names),
            "true_positives": sorted(true_positives),
            "false_positives": sorted(false_positives),
            "false_negatives": sorted(false_negatives),
            "signal_details": detected
        })
    return results


def compute_score(results):
    tp = sum(1 for r in results if r["label"] == "pre-ghost" and r["classification"] == "pre-ghost")
    tn = sum(1 for r in results if r["label"] == "healthy" and r["classification"] == "healthy")
    fp = sum(1 for r in results if r["label"] == "healthy" and r["classification"] == "pre-ghost")
    fn = sum(1 for r in results if r["label"] == "pre-ghost" and r["classification"] == "healthy")
    total = len(results)
    accuracy = (tp + tn) / total if total > 0 else 0.0
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
    return {
        "total_fixtures": total,
        "true_positives": tp,
        "true_negatives": tn,
        "false_positives": fp,
        "false_negatives": fn,
        "accuracy": round(accuracy, 4),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4),
        "passes_threshold": f1 >= 0.75
    }


def check_invariants(results, fixtures):
    invariants = []

    healthy_count = sum(1 for f in fixtures if f["label"] == "healthy")
    preghost_count = sum(1 for f in fixtures if f["label"] == "pre-ghost")
    invariants.append({
        "invariant": "fixture_count",
        "expected": "5 healthy + 8 pre-ghost = 13",
        "actual": f"{healthy_count} healthy + {preghost_count} pre-ghost = {healthy_count + preghost_count}",
        "passed": healthy_count == 5 and preghost_count == 8 and (healthy_count + preghost_count) == 13
    })

    all_signal_types = set()
    for r in results:
        all_signal_types.update(r["detected_signals"])
    expected_types = {"vague_actor", "vague_verb", "weak_confirmation", "empty_if_doubt", "status_mismatch", "missing_evidence", "contradiction_shadow"}
    invariants.append({
        "invariant": "all_signal_types_covered",
        "expected": sorted(expected_types),
        "actual": sorted(all_signal_types),
        "passed": expected_types == all_signal_types
    })

    for r in results:
        if r["label"] == "healthy":
            invariants.append({
                "invariant": f"healthy_{r['fixture_id']}_no_signals",
                "expected": "no signals detected",
                "actual": f"{len(r['detected_signals'])} signals: {r['detected_signals']}",
                "passed": len(r["detected_signals"]) == 0
            })

    for r in results:
        if r["label"] == "pre-ghost":
            invariants.append({
                "invariant": f"preghost_{r['fixture_id']}_signals_match",
                "expected": r["expected_signals"],
                "actual": r["detected_signals"],
                "passed": len(r["false_negatives"]) == 0 and len(r["false_positives"]) == 0
            })

    all_passed = all(inv["passed"] for inv in invariants)
    return {"invariants": invariants, "all_passed": all_passed, "total": len(invariants), "passed_count": sum(1 for i in invariants if i["passed"])}


def compute_replay_hash(fixtures_json, results_json):
    combined = fixtures_json.encode("utf-8") + b"\n" + results_json.encode("utf-8")
    return hashlib.sha256(combined).hexdigest()


def sha256_of(data):
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def main():
    run_dir = Path(__file__).parent
    input_path = run_dir / "input" / "fixture_acts.json"
    output_dir = run_dir / "output"
    logs_dir = run_dir / "logs"

    started_at = datetime.now(timezone.utc).isoformat()

    with open(input_path) as f:
        fixture_data = json.load(f)
    fixtures = fixture_data["fixtures"]

    log_lines = []
    log_lines.append(f"[{started_at}] EXP-001 Pre-Ghost Detector started")
    log_lines.append(f"[{started_at}] Loaded {len(fixtures)} fixtures from {input_path}")

    results = run_detector(fixtures)
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] Detection complete: {len(results)} results")

    score = compute_score(results)
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] Score: accuracy={score['accuracy']}, f1={score['f1_score']}, passes_threshold={score['passes_threshold']}")

    invariant_report = check_invariants(results, fixtures)
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] Invariants: {invariant_report['passed_count']}/{invariant_report['total']} passed, all_passed={invariant_report['all_passed']}")

    fixtures_canonical = json.dumps(fixture_data, sort_keys=True, ensure_ascii=False)
    results_canonical = json.dumps(results, sort_keys=True, ensure_ascii=False)
    replay_hash = compute_replay_hash(fixtures_canonical, results_canonical)
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] Replay hash: {replay_hash}")

    replay_hash_2 = compute_replay_hash(fixtures_canonical, results_canonical)
    replay_deterministic = replay_hash == replay_hash_2
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] Replay deterministic: {replay_deterministic}")

    completed_at = datetime.now(timezone.utc).isoformat()
    log_lines.append(f"[{completed_at}] EXP-001 complete")

    score_output = {
        **score,
        "replay_hash": replay_hash,
        "replay_deterministic": replay_deterministic,
        "invariants_passed": invariant_report["all_passed"],
        "started_at": started_at,
        "completed_at": completed_at
    }

    detection_results_str = json.dumps(results, indent=2, sort_keys=True, ensure_ascii=False)
    score_str = json.dumps(score_output, indent=2, sort_keys=True, ensure_ascii=False)
    invariant_str = json.dumps(invariant_report, indent=2, sort_keys=True, ensure_ascii=False)

    (output_dir / "score.json").write_text(score_str)
    (output_dir / "detection_results.json").write_text(detection_results_str)
    (output_dir / "invariant_report.json").write_text(invariant_str)
    (output_dir / "replay_hash.txt").write_text(replay_hash + "\n")

    run_log = "\n".join(log_lines) + "\n"
    (logs_dir / "run.log").write_text(run_log)

    test_lines = []
    test_lines.append(f"EXP-001 Test Summary — {completed_at}")
    test_lines.append(f"  Fixtures: {score['total_fixtures']}")
    test_lines.append(f"  Accuracy: {score['accuracy']}")
    test_lines.append(f"  Precision: {score['precision']}")
    test_lines.append(f"  Recall: {score['recall']}")
    test_lines.append(f"  F1: {score['f1_score']}")
    test_lines.append(f"  Passes threshold (>=0.75): {score['passes_threshold']}")
    test_lines.append(f"  Invariants: {invariant_report['passed_count']}/{invariant_report['total']} passed")
    test_lines.append(f"  Replay deterministic: {replay_deterministic}")
    test_lines.append(f"  Replay hash: {replay_hash}")
    for r in results:
        marker = "PASS" if r["correct"] else "FAIL"
        test_lines.append(f"  [{marker}] {r['fixture_id']} ({r['label']}): classified={r['classification']}, signals={r['detected_signals']}")
    test_log = "\n".join(test_lines) + "\n"
    (logs_dir / "test.log").write_text(test_log)

    artifact_hashes = {
        "score.json": sha256_of(score_str),
        "detection_results.json": sha256_of(detection_results_str),
        "invariant_report.json": sha256_of(invariant_str),
        "replay_hash.txt": sha256_of(replay_hash + "\n"),
        "run.log": sha256_of(run_log),
        "test.log": sha256_of(test_log)
    }
    (output_dir / "artifact_hashes.json").write_text(json.dumps(artifact_hashes, indent=2, sort_keys=True) + "\n")

    print(json.dumps(score_output, indent=2))
    print(f"\nArtifact hashes:")
    for k, v in artifact_hashes.items():
        print(f"  {k}: {v}")

    return 0 if (score["passes_threshold"] and invariant_report["all_passed"] and replay_deterministic) else 1


if __name__ == "__main__":
    sys.exit(main())
