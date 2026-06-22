#!/usr/bin/env bash
# EXP-001 Pre-Ghost Detector — Run Script
# Deterministic execution with evidence production
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
INPUT_DIR="$SCRIPT_DIR/input"
OUTPUT_DIR="$SCRIPT_DIR/output"
LOGS_DIR="$SCRIPT_DIR/logs"
TRACE_DIR="$SCRIPT_DIR/trace"
TOOLS_DIR="$SCRIPT_DIR/tools"

mkdir -p "$OUTPUT_DIR" "$LOGS_DIR" "$TRACE_DIR"

STARTED_AT="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "=== EXP-001 Pre-Ghost Detector ==="
echo "Started: $STARTED_AT"
echo ""

# --- Run 1: Detection ---
echo "[1/4] Running pre-ghost detection..."
python3 "$TOOLS_DIR/pre_ghost_detector.py" \
  "$INPUT_DIR/fixture_acts.json" \
  "$OUTPUT_DIR" \
  2>&1 | tee "$LOGS_DIR/run.log"

echo ""

# --- Run 2: Replay for determinism ---
echo "[2/4] Replay run for determinism check..."
REPLAY_DIR="$(mktemp -d)"
python3 "$TOOLS_DIR/pre_ghost_detector.py" \
  "$INPUT_DIR/fixture_acts.json" \
  "$REPLAY_DIR" \
  > /dev/null 2>&1

HASH_RUN1=$(sha256sum "$OUTPUT_DIR/detection_results.json" | cut -d' ' -f1)
HASH_RUN2=$(sha256sum "$REPLAY_DIR/detection_results.json" | cut -d' ' -f1)
echo "Run 1 hash: $HASH_RUN1"
echo "Run 2 hash: $HASH_RUN2"

if [ "$HASH_RUN1" = "$HASH_RUN2" ]; then
  echo "DETERMINISM: PASS — hashes match"
  REPLAY_PASS=true
else
  echo "DETERMINISM: FAIL — hashes differ"
  REPLAY_PASS=false
fi

echo "$HASH_RUN1" > "$OUTPUT_DIR/replay_hash.txt"
rm -rf "$REPLAY_DIR"
echo ""

# --- Run 3: Invariant checks ---
echo "[3/4] Running invariant checks..."
python3 "$TOOLS_DIR/invariant_checker.py" \
  "$INPUT_DIR/fixture_acts.json" \
  "$OUTPUT_DIR/detection_results.json" \
  "$OUTPUT_DIR/score.json" \
  "$OUTPUT_DIR/invariant_report.json" \
  2>&1 | tee "$LOGS_DIR/test.log"

COMPLETED_AT="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo ""

# --- Run 4: Trace entry ---
echo "[4/4] Writing trace..."
cat > "$TRACE_DIR/trace.logline.jsonl" << TRACE_EOF
{"event":"experiment_started","experiment_id":"EXP-001","started_at":"$STARTED_AT","fixture_count":13}
{"event":"detection_completed","output_hash":"$HASH_RUN1","replay_hash_match":$REPLAY_PASS}
{"event":"invariant_check_completed","completed_at":"$COMPLETED_AT"}
{"event":"experiment_completed","completed_at":"$COMPLETED_AT","result_hash":"$HASH_RUN1"}
TRACE_EOF

echo "=== Completed: $COMPLETED_AT ==="
echo "Output dir: $OUTPUT_DIR"
