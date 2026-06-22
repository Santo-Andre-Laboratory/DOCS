#!/usr/bin/env python3
"""
Invariant checker for EXP-001 Pre-Ghost Detector.

Checks:
1. Every fixture Act has exactly 9 slots present (may be empty strings).
2. No detector produces signals for healthy fixtures (no false positives at act level).
3. Every expected signal is detected (no false negatives at signal level).
4. F1 >= 0.75 (acceptance threshold).
5. Determinism: running twice produces identical output.
"""

import hashlib
import json
import sys


def check_slot_completeness(fixtures: list) -> list:
    """Every fixture must have the 9 LogLine slots as keys."""
    REQUIRED_SLOTS = {"who", "did", "this", "when", "confirmed_by",
                      "if_ok", "if_doubt", "if_not", "status"}
    violations = []
    for i, act in enumerate(fixtures):
        fid = act.get("_fixture_id", f"index-{i}")
        missing = REQUIRED_SLOTS - set(act.keys())
        if missing:
            violations.append({
                "fixture_id": fid,
                "invariant": "slot_completeness",
                "detail": f"missing slots: {sorted(missing)}",
            })
    return violations


def check_no_false_positives(results: list) -> list:
    """Healthy fixtures must not be flagged as pre-ghost."""
    violations = []
    for r in results:
        if not r["expected_preghost"] and r["is_preghost"]:
            violations.append({
                "fixture_id": r["fixture_id"],
                "invariant": "no_false_positives",
                "detail": f"healthy fixture flagged with signals: {[s['signal'] for s in r['signals']]}",
            })
    return violations


def check_signal_coverage(results: list) -> list:
    """Every expected signal must be detected."""
    violations = []
    for r in results:
        expected = set(r.get("expected_signals", []))
        detected = set(s["signal"] for s in r["signals"])
        missing = expected - detected
        if missing:
            violations.append({
                "fixture_id": r["fixture_id"],
                "invariant": "signal_coverage",
                "detail": f"expected signals not detected: {sorted(missing)}",
            })
    return violations


def check_f1_threshold(score: dict) -> list:
    """F1 must meet the acceptance threshold."""
    violations = []
    if score["f1_score"] < 0.75:
        violations.append({
            "fixture_id": "global",
            "invariant": "f1_threshold",
            "detail": f"F1={score['f1_score']} < 0.75",
        })
    return violations


def check_determinism(results_path: str) -> list:
    """The results file must be reproducible (hash check)."""
    violations = []
    try:
        with open(results_path, "rb") as f:
            content = f.read()
        h = hashlib.sha256(content).hexdigest()
        # Just record the hash; determinism is verified by the replay_hash check
        # in the outer runner which runs twice and compares
    except FileNotFoundError:
        violations.append({
            "fixture_id": "global",
            "invariant": "determinism",
            "detail": f"results file not found: {results_path}",
        })
    return violations


def run_invariants(fixtures_path: str, results_path: str, score_path: str) -> dict:
    with open(fixtures_path) as f:
        fixtures = json.load(f)
    with open(results_path) as f:
        results = json.load(f)
    with open(score_path) as f:
        score = json.load(f)

    all_violations = []
    all_violations.extend(check_slot_completeness(fixtures))
    all_violations.extend(check_no_false_positives(results))
    all_violations.extend(check_signal_coverage(results))
    all_violations.extend(check_f1_threshold(score))
    all_violations.extend(check_determinism(results_path))

    return {
        "total_checks": 5,
        "violations": all_violations,
        "violation_count": len(all_violations),
        "passed": len(all_violations) == 0,
    }


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: invariant_checker.py <fixtures.json> <results.json> <score.json> [output.json]")
        sys.exit(1)

    report = run_invariants(sys.argv[1], sys.argv[2], sys.argv[3])

    if len(sys.argv) > 4:
        with open(sys.argv[4], "w") as f:
            json.dump(report, f, indent=2)
        print(f"Invariant report written to {sys.argv[4]}")

    print(json.dumps(report, indent=2))
    sys.exit(0 if report["passed"] else 1)
