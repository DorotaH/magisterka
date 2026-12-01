#!/usr/bin/env bash
# Run from any directory: this script changes to the repository root itself.
# It handles the two ACW rule sets separately. The detector applies ACW to
# each corpus in chunks of at most 3000 files, not to one combined giant tree.

set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

DETECTOR="scripts/acw/detection/run_detection_acw_batch.py"
had_errors=0

with45=()
add_with45() {
  with45+=(--input "$1=$2")
}

# README part 1: apps500 ACW with rule 45.
# Detect raw and watermarked data, then the single Ruff format output.
add_with45 apps500/detections/raw/acw/with_rule45 \
  results/apps500/raw
add_with45 apps500/detections/watermarked/acw/with_rule45 \
  results/apps500/watermarked/acw/with_rule45

for side in raw watermarked; do
  add_with45 "apps500/detections/ruff/format/acw_with_rule45/$side" \
    "results/apps500/ruff/format/acw_with_rule45/$side"
done

# README part 3: apps500 single-rule ablation for the four selected families.
# These candidate folders already contain the single-rule Ruff transformations.
for rule in \
  PLR1711 PLR1716 PLR1730 PLR1733 PLR5501 \
  RET502 RET505 RET506 RET507 RET508 \
  SIM114 SIM118 SIM300 SIM910 \
  UP006 UP032 UP033 UP034; do
  add_with45 "apps500/ablation/ruff_fix/rules/$rule/acw_detections" \
    "results/apps500/ablation/ruff_fix/rules/$rule/watermarked"
done

echo "ACW batch 1/2: rule 45 included"
if python3 "$DETECTOR" --output-dir results "${with45[@]}"; then
  :
else
  status=$?
  if (( status >= 2 )); then
    exit "$status"
  fi
  had_errors=1
  echo "Batch 1 contains per-file errors; see the report and its .errors.jsonl companion." >&2
fi

without45=()
add_without45() {
  without45+=(--input "$1=$2" --exclude-rule 45)
}

# README part 2: apps500 ACW without rule 45.
# This saved run has Ruff format outputs (raw and watermarked).
add_without45 apps500/detections/raw/acw/without_rule45 \
  results/apps500/raw
add_without45 apps500/detections/watermarked/acw/without_rule45 \
  results/apps500/watermarked/acw/without_rule45
for side in raw watermarked; do
  add_without45 "apps500/detections/ruff/format/acw_without_rule45/$side" \
    "results/apps500/ruff/format/acw_without_rule45/$side"
done

# README parts 4/5: apps_human ACW without rule 45.
# Existing outputs include raw, watermarked, and one Ruff result using the
# experiment's canonical rule configuration.
# There is no saved Ruff-formatted raw/original apps_human directory to detect.
add_without45 apps_human/detections/raw/acw/without_rule45 \
  results/apps_human/raw
add_without45 apps_human/detections/watermarked/acw/without_rule45 \
  results/apps_human/watermarked/acw/without_rule45
add_without45 apps_human/detections/ruff/format/acw_without_rule45 \
  results/apps_human/ruff/format/acw_without_rule45/watermarked

echo "ACW batch 2/2: rule 45 excluded"
if python3 "$DETECTOR" --output-dir results --exclude-rule 45 "${without45[@]}"; then
  :
else
  status=$?
  if (( status >= 2 )); then
    exit "$status"
  fi
  had_errors=1
  echo "Batch 2 contains per-file errors; see the report and its .errors.jsonl companion." >&2
fi

if (( had_errors )); then
  echo "ACW detections completed with errors. Check the reports for rows with status=error." >&2
  exit 1
fi

echo "ACW detections complete. All reports have status=ok."
