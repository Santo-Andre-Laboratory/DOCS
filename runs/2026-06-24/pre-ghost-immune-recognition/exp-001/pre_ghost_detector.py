"""
Pre-Ghost Detector — EXP-001

Detects weak Acts that risk becoming Ghost Records or false closures.

Signals detected:
  1. vague_actor      — who is generic/unknown/ambiguous
  2. vague_verb       — did uses non-specific verbs
  3. weak_confirmation — confirmed_by is self-referential or trivial
  4. empty_if_doubt   — if_doubt is empty (no fallback for uncertainty)
  5. status_mismatch  — status contradicts did (e.g. admitted + registered)
  6. missing_evidence  — evidence verbs (attach_evidence, close_run) with
                         no evidence refs in AUX and status=closed
  7. contradiction_shadow — admitted + cancelled, or admitted + pending_completion
  8. missing_field    — required slot is empty string

Each signal has a weight. Total risk score is normalized to [0, 1].
An Act is classified as pre-ghost if risk >= threshold (default 0.3).
"""

import json
import hashlib
import sys
import os
from datetime import datetime, timezone


VAGUE_ACTORS = {
    "someone", "unknown", "user", "system", "admin", "operator",
    "anonymous", "unspecified", "tbd", "na", "n/a", ""
}

VAGUE_VERBS = {
    "processed", "updated", "changed", "modified", "handled",
    "managed", "executed", "performed", "did", "made", ""
}

WEAK_CONFIRMATIONS = {
    "self", "auto", "automatic", "none", "unconfirmed",
    "system", "default", ""
}

EVIDENCE_VERBS = {
    "attach_evidence", "close_evidence", "verify_evidence",
    "submit_result_evidence"
}

ADMISSION_VERBS = {"admitted"}

TERMINAL_STATUSES = {"closed"}

NON_TERMINAL_VERBS = {
    "registered", "updated", "changed", "modified", "processed",
    "handled", "managed", "performed", "made",
}

TERMINAL_VERB_STATUS_PAIRS = {
    ("admitted", "registered"),
    ("admitted", "pending_completion"),
    ("admitted", "cancelled"),
    ("close_evidence", "registered"),
    ("close_run", "registered"),
}

SIGNAL_WEIGHTS = {
    "vague_actor": 0.20,
    "vague_verb": 0.15,
    "weak_confirmation": 0.20,
    "empty_if_doubt": 0.15,
    "status_mismatch": 0.20,
    "missing_evidence": 0.20,
    "contradiction_shadow": 0.25,
    "missing_field": 0.15,
}

THRESHOLD = 0.12


def detect_signals(act_record):
    """Detect pre-ghost signals in a single Act record."""
    act = act_record.get("act", {})
    signals = []

    who = act.get("who", "").strip().lower()
    if who in VAGUE_ACTORS:
        signals.append("vague_actor")

    did = act.get("did", "").strip().lower()
    if did in VAGUE_VERBS:
        signals.append("vague_verb")

    confirmed_by = act.get("confirmed_by", "").strip().lower()
    if confirmed_by in WEAK_CONFIRMATIONS:
        signals.append("weak_confirmation")

    if_doubt = act.get("if_doubt", "").strip()
    if if_doubt == "":
        signals.append("empty_if_doubt")

    did_raw = act.get("did", "")
    status = act.get("status", "")
    if (did_raw, status) in TERMINAL_VERB_STATUS_PAIRS:
        signals.append("status_mismatch")
    elif did_raw in NON_TERMINAL_VERBS and status in TERMINAL_STATUSES:
        signals.append("status_mismatch")

    if did_raw in EVIDENCE_VERBS and status in TERMINAL_STATUSES:
        has_evidence_refs = False
        for key in act:
            if key.startswith("evidence_") or key == "artifact_hashes":
                has_evidence_refs = True
                break
        if not has_evidence_refs:
            cb = act.get("confirmed_by", "")
            if "sha256:" in cb or "hash:" in cb:
                has_evidence_refs = True
        if not has_evidence_refs:
            signals.append("missing_evidence")

    if did_raw in ADMISSION_VERBS and status in {"cancelled", "pending_completion"}:
        signals.append("contradiction_shadow")

    required_slots = ["who", "did", "this", "when"]
    for slot in required_slots:
        val = act.get(slot, "")
        if isinstance(val, str) and val.strip() == "":
            signals.append("missing_field")
            break

    return signals


def compute_risk_score(signals):
    """Compute risk score from detected signals.

    Each signal independently contributes its weight. The total is
    capped at 1.0. A single signal is sufficient to indicate risk;
    the score reflects accumulated severity, not a fraction of all
    possible risks.
    """
    if not signals:
        return 0.0
    return min(sum(SIGNAL_WEIGHTS.get(s, 0.1) for s in set(signals)), 1.0)


def classify(signals, threshold=THRESHOLD):
    """Classify whether the Act is a pre-ghost risk."""
    score = compute_risk_score(signals)
    return score >= threshold, score


def run_detector(fixture_path, output_dir):
    """Run the detector over fixture Acts and produce results."""
    with open(fixture_path) as f:
        fixtures = json.load(f)

    results = []
    true_positives = 0
    true_negatives = 0
    false_positives = 0
    false_negatives = 0

    log_lines = []
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] Pre-Ghost Detector EXP-001 started")
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] Fixture path: {fixture_path}")
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] Fixtures loaded: {len(fixtures)}")
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] Threshold: {THRESHOLD}")

    for fixture in fixtures:
        fix_id = fixture["id"]
        label = fixture["label"]
        expected = fixture["expected_preghost"]
        expected_signals = fixture.get("signals", [])

        signals = detect_signals(fixture)
        is_preghost, score = classify(signals)

        result = {
            "id": fix_id,
            "label": label,
            "expected_preghost": expected,
            "detected_preghost": is_preghost,
            "risk_score": round(score, 4),
            "detected_signals": sorted(signals),
            "expected_signals": sorted(expected_signals),
            "correct": is_preghost == expected
        }
        results.append(result)

        if is_preghost and expected:
            true_positives += 1
        elif not is_preghost and not expected:
            true_negatives += 1
        elif is_preghost and not expected:
            false_positives += 1
        else:
            false_negatives += 1

        status = "CORRECT" if result["correct"] else "WRONG"
        log_lines.append(
            f"[{datetime.now(timezone.utc).isoformat()}] {fix_id} ({label}): "
            f"expected={expected}, detected={is_preghost}, score={score:.4f}, "
            f"signals={signals} -> {status}"
        )

    total = len(fixtures)
    accuracy = (true_positives + true_negatives) / total if total > 0 else 0
    precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
    recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) > 0 else 0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0

    score_data = {
        "experiment_id": "exp-001",
        "detector": "pre_ghost_detector.py",
        "threshold": THRESHOLD,
        "total_fixtures": total,
        "true_positives": true_positives,
        "true_negatives": true_negatives,
        "false_positives": false_positives,
        "false_negatives": false_negatives,
        "accuracy": round(accuracy, 4),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4),
        "passed": accuracy >= 0.75,
        "results": results
    }

    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] --- SCORING ---")
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] Accuracy: {accuracy:.4f}")
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] Precision: {precision:.4f}")
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] Recall: {recall:.4f}")
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] F1: {f1:.4f}")
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] Passed (accuracy >= 0.75): {accuracy >= 0.75}")

    invariants = check_invariants(fixtures, results)
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] --- INVARIANTS ---")
    for inv in invariants["checks"]:
        log_lines.append(
            f"[{datetime.now(timezone.utc).isoformat()}] {inv['name']}: {'PASS' if inv['passed'] else 'FAIL'} — {inv['detail']}"
        )
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] All invariants passed: {invariants['all_passed']}")
    log_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] Pre-Ghost Detector EXP-001 completed")

    with open(os.path.join(output_dir, "score.json"), "w") as f:
        json.dump(score_data, f, indent=2)

    with open(os.path.join(output_dir, "invariant_report.json"), "w") as f:
        json.dump(invariants, f, indent=2)

    log_dir = os.path.join(os.path.dirname(output_dir), "logs")
    os.makedirs(log_dir, exist_ok=True)
    with open(os.path.join(log_dir, "run.log"), "w") as f:
        f.write("\n".join(log_lines) + "\n")

    replay_content = json.dumps(score_data, sort_keys=True, separators=(",", ":"))
    replay_hash = hashlib.sha256(replay_content.encode()).hexdigest()
    with open(os.path.join(output_dir, "replay_hash.txt"), "w") as f:
        f.write(replay_hash + "\n")

    return score_data, invariants, replay_hash


def check_invariants(fixtures, results):
    """Check structural invariants of the detector."""
    checks = []

    all_ids = [f["id"] for f in fixtures]
    result_ids = [r["id"] for r in results]
    checks.append({
        "name": "all_fixtures_processed",
        "passed": set(all_ids) == set(result_ids),
        "detail": f"Expected {len(all_ids)} results, got {len(result_ids)}"
    })

    for r in results:
        if not r["expected_preghost"]:
            if r["detected_signals"]:
                checks.append({
                    "name": f"healthy_act_no_critical_signals_{r['id']}",
                    "passed": r["risk_score"] < THRESHOLD,
                    "detail": f"Healthy act {r['id']} scored {r['risk_score']}"
                })

    scores_valid = all(0.0 <= r["risk_score"] <= 1.0 for r in results)
    checks.append({
        "name": "scores_in_valid_range",
        "passed": scores_valid,
        "detail": "All risk scores in [0, 1]"
    })

    has_both = any(r["expected_preghost"] for r in results) and any(not r["expected_preghost"] for r in results)
    checks.append({
        "name": "fixture_balance",
        "passed": has_both,
        "detail": "Fixtures contain both positive and negative examples"
    })

    for r in results:
        if r["expected_preghost"] and r["detected_preghost"]:
            expected_set = set(r.get("expected_signals", []))
            detected_set = set(r["detected_signals"])
            if expected_set:
                overlap = expected_set & detected_set
                checks.append({
                    "name": f"signal_match_{r['id']}",
                    "passed": len(overlap) > 0,
                    "detail": f"Expected {sorted(expected_set)}, detected {sorted(detected_set)}, overlap {sorted(overlap)}"
                })

    determinism_results_1 = [detect_signals(f) for f in fixtures]
    determinism_results_2 = [detect_signals(f) for f in fixtures]
    checks.append({
        "name": "deterministic_output",
        "passed": determinism_results_1 == determinism_results_2,
        "detail": "Two runs produce identical signal lists"
    })

    all_passed = all(c["passed"] for c in checks)
    return {
        "experiment_id": "exp-001",
        "all_passed": all_passed,
        "total_checks": len(checks),
        "passed_checks": sum(1 for c in checks if c["passed"]),
        "failed_checks": sum(1 for c in checks if not c["passed"]),
        "checks": checks
    }


def run_tests(fixture_path, output_dir):
    """Run unit tests for the detector and produce test.log."""
    test_lines = []
    test_lines.append(f"[{datetime.now(timezone.utc).isoformat()}] === PRE-GHOST DETECTOR UNIT TESTS ===")
    passed = 0
    failed = 0

    # Test 1: empty act triggers missing_field
    signals = detect_signals({"act": {"who": "", "did": "", "this": "", "when": ""}})
    t1 = "missing_field" in signals
    test_lines.append(f"  test_empty_act_missing_field: {'PASS' if t1 else 'FAIL'}")
    passed += t1
    failed += not t1

    # Test 2: known vague actor detected
    signals = detect_signals({"act": {"who": "someone", "did": "admitted", "this": "x", "when": "2026-01-01T00:00:00Z", "confirmed_by": "human_confirmation:dan", "if_ok": "ok", "if_doubt": "freeze", "if_not": "cancel", "status": "closed"}})
    t2 = "vague_actor" in signals
    test_lines.append(f"  test_vague_actor_detected: {'PASS' if t2 else 'FAIL'}")
    passed += t2
    failed += not t2

    # Test 3: healthy act has no signals
    signals = detect_signals({"act": {"who": "dan.voulez", "did": "admitted", "this": "constitution.v1", "when": "2026-01-01T00:00:00Z", "confirmed_by": "human_confirmation:dan.voulez", "if_ok": "activate", "if_doubt": "freeze", "if_not": "cancel", "status": "closed"}})
    t3 = len(signals) == 0
    test_lines.append(f"  test_healthy_act_no_signals: {'PASS' if t3 else 'FAIL'}")
    passed += t3
    failed += not t3

    # Test 4: empty if_doubt detected
    signals = detect_signals({"act": {"who": "chief_of_staff", "did": "registered", "this": "x", "when": "2026-01-01T00:00:00Z", "confirmed_by": "auth", "if_ok": "ok", "if_doubt": "", "if_not": "cancel", "status": "registered"}})
    t4 = "empty_if_doubt" in signals
    test_lines.append(f"  test_empty_if_doubt: {'PASS' if t4 else 'FAIL'}")
    passed += t4
    failed += not t4

    # Test 5: contradiction shadow detected
    signals = detect_signals({"act": {"who": "gate", "did": "admitted", "this": "x", "when": "2026-01-01T00:00:00Z", "confirmed_by": "human_confirmation:dan", "if_ok": "ok", "if_doubt": "freeze", "if_not": "cancel", "status": "cancelled"}})
    t5 = "contradiction_shadow" in signals
    test_lines.append(f"  test_contradiction_shadow: {'PASS' if t5 else 'FAIL'}")
    passed += t5
    failed += not t5

    # Test 6: weak confirmation detected
    signals = detect_signals({"act": {"who": "chief_of_staff", "did": "admitted", "this": "x", "when": "2026-01-01T00:00:00Z", "confirmed_by": "self", "if_ok": "ok", "if_doubt": "freeze", "if_not": "cancel", "status": "closed"}})
    t6 = "weak_confirmation" in signals
    test_lines.append(f"  test_weak_confirmation: {'PASS' if t6 else 'FAIL'}")
    passed += t6
    failed += not t6

    # Test 7: risk score is 0 for no signals
    t7 = compute_risk_score([]) == 0.0
    test_lines.append(f"  test_zero_score_no_signals: {'PASS' if t7 else 'FAIL'}")
    passed += t7
    failed += not t7

    # Test 8: risk score is bounded [0, 1]
    score = compute_risk_score(["vague_actor", "vague_verb", "weak_confirmation", "empty_if_doubt", "status_mismatch", "missing_evidence", "contradiction_shadow", "missing_field"])
    t8 = 0.0 <= score <= 1.0
    test_lines.append(f"  test_score_bounded: {'PASS' if t8 else 'FAIL'} (score={score})")
    passed += t8
    failed += not t8

    # Test 9: classify returns correct type
    is_pg, sc = classify(["vague_actor"])
    t9 = isinstance(is_pg, bool) and isinstance(sc, float)
    test_lines.append(f"  test_classify_types: {'PASS' if t9 else 'FAIL'}")
    passed += t9
    failed += not t9

    # Test 10: status mismatch — admitted + registered
    signals = detect_signals({"act": {"who": "gate", "did": "admitted", "this": "x", "when": "2026-01-01T00:00:00Z", "confirmed_by": "human_confirmation:dan", "if_ok": "ok", "if_doubt": "freeze", "if_not": "cancel", "status": "registered"}})
    t10 = "status_mismatch" in signals
    test_lines.append(f"  test_status_mismatch: {'PASS' if t10 else 'FAIL'}")
    passed += t10
    failed += not t10

    test_lines.append(f"\n  === RESULTS: {passed} passed, {failed} failed, {passed + failed} total ===")
    test_lines.append(f"  All tests passed: {failed == 0}")

    log_dir = os.path.join(os.path.dirname(output_dir), "logs")
    os.makedirs(log_dir, exist_ok=True)
    with open(os.path.join(log_dir, "test.log"), "w") as f:
        f.write("\n".join(test_lines) + "\n")

    return passed, failed


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    fixture_path = os.path.join(base_dir, "input", "fixture_acts.json")
    output_dir = os.path.join(base_dir, "output")
    os.makedirs(output_dir, exist_ok=True)

    print("Running unit tests...")
    passed, failed = run_tests(fixture_path, output_dir)
    print(f"Tests: {passed} passed, {failed} failed")

    if failed > 0:
        print("ABORT: unit tests failed")
        sys.exit(1)

    print("\nRunning detector over fixtures...")
    score_data, invariants, replay_hash = run_detector(fixture_path, output_dir)

    print(f"\nAccuracy: {score_data['accuracy']}")
    print(f"Precision: {score_data['precision']}")
    print(f"Recall: {score_data['recall']}")
    print(f"F1: {score_data['f1_score']}")
    print(f"Passed (>= 0.75): {score_data['passed']}")
    print(f"Invariants all passed: {invariants['all_passed']}")
    print(f"Replay hash: {replay_hash}")
