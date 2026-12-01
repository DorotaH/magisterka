#!/usr/bin/env bash
# Run from any directory; SEW has no ACW rule-45 variant.

set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

DETECTOR="scripts/sew/detection/run_detection_sew_batch.py"
RUFF="ACW/.tools/local/bin/ruff"
RUFF_CONFIG="scripts/common/ruff/config/ruff.toml"
RUFF_ERRORS="results/apps_human/metadata/sew/ruff_format_errors.jsonl"
inputs=()
add_sew() {
  inputs+=(--input "$1=$2")
}

ensure_formatted_copy() {
  local source_dir="$1"
  local formatted_dir="$2"
  local log_file
  if [[ ! -d "$formatted_dir" ]]; then
    mkdir -p "$formatted_dir"
    cp -a "$source_dir/." "$formatted_dir/"
  fi

  log_file="$(mktemp)"
  if "$RUFF" format --config "$RUFF_CONFIG" "$formatted_dir" >"$log_file" 2>&1; then
    cat "$log_file"
  else
    local status=$?
    if ! grep -q '^error: Failed to parse ' "$log_file"; then
      cat "$log_file" >&2
      rm -f "$log_file"
      return "$status"
    fi
    cat "$log_file" >&2
    python3 - "$log_file" "$formatted_dir" "$formatted_dir" "$RUFF_ERRORS" <<'PY'
import json
import re
import sys
from pathlib import Path

log_path, formatted_dir, stage_root, report_path = map(Path, sys.argv[1:])
pattern = re.compile(r"^error: Failed to parse (.*):(\d+):(\d+): (.*)$")
rows = []
for line in log_path.read_text(encoding="utf-8", errors="replace").splitlines():
    match = pattern.match(line)
    if not match:
        continue
    raw_path, row, column, message = match.groups()
    path = Path(raw_path)
    if not path.is_absolute():
        path = (Path.cwd() / path).resolve()
    try:
        relative = path.relative_to(stage_root.resolve()).as_posix()
    except ValueError:
        relative = path.name
    rows.append({"condition": "format", "file": relative, "status": "error",
                 "line": int(row), "column": int(column), "error": message})
report_path.parent.mkdir(parents=True, exist_ok=True)
with report_path.open("a", encoding="utf-8") as report:
    for row in rows:
        report.write(json.dumps(row, ensure_ascii=False) + "\n")
PY
    rm -f "$log_file"
    return 0
  fi
  rm -f "$log_file"
}

# README apps500: raw original and SEW-watermarked Llama/Qwen.
for model in llama qwen; do
  add_sew "apps500/detections/raw/sew/${model}_generated" \
    "results/apps500/raw/$model"
  add_sew "apps500/detections/watermarked/sew/$model" \
    "results/apps500/watermarked/sew/$model"

  # Ruff format of raw code is watermark-independent; reuse the existing
  # formatted-original corpus. Detect the formatted SEW-watermarked corpus too.
  add_sew "apps500/detections/ruff/format/sew/raw/$model" \
    "results/apps500/ruff/format/acw_with_rule45/raw/$model"
  add_sew "apps500/detections/ruff/format/sew/$model" \
    "results/apps500/ruff/format/sew/watermarked/$model"
done

# README apps_human: create the one Ruff-format variant for both raw and
# SEW-watermarked inputs if it has not already been prepared, then detect them.
mkdir -p "$(dirname "$RUFF_ERRORS")"
: > "$RUFF_ERRORS"
ensure_formatted_copy results/apps_human/raw results/apps_human/ruff/format/sew/raw
ensure_formatted_copy results/apps_human/watermarked/sew \
  results/apps_human/ruff/format/sew/watermarked

add_sew apps_human/detections/raw/sew results/apps_human/raw
add_sew apps_human/detections/watermarked/sew results/apps_human/watermarked/sew
add_sew apps_human/detections/ruff/format/sew/raw \
  results/apps_human/ruff/format/sew/raw
add_sew apps_human/detections/ruff/format/sew/watermarked \
  results/apps_human/ruff/format/sew/watermarked

python3 "$DETECTOR" --output-dir results "${inputs[@]}"
