#!/usr/bin/env bash
# Run the SIM300 control experiment from the VS Code integrated terminal.

set -Eeuo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
OUT="$ROOT/results/apps500/runs/acw_without_rules38_39_sim300"
LOG="$ROOT/results/apps500/runs/acw_without_rules38_39_sim300.log"

cd "$ROOT"
mkdir -p "$(dirname "$OUT")"
: > "$LOG"

pause_before_exit() {
  if [[ -t 0 ]]; then
    read -r -p "Naciśnij Enter, aby zamknąć to zadanie... " _ || true
  fi
}

on_error() {
  local status=$?
  trap - ERR
  echo
  echo "Eksperyment przerwany (kod $status). Ostatnie wpisy logu: $LOG"
  if [[ -f "$LOG" ]]; then
    tail -n 30 "$LOG"
  fi
  pause_before_exit
  exit "$status"
}
trap on_error ERR

echo "[1/4] ACW na apps500, bez reguł 38 i 39..."
rm -rf "$OUT"
python3 scripts/acw/run_acw_pipeline.py \
  --input results/apps500/raw \
  --output "$OUT" \
  --exclude-rule 38 \
  --exclude-rule 39 >> "$LOG" 2>&1

echo "[2/4] Sprawdzam raport bazowy ACW..."
python3 - "$OUT/detections/watermarked.jsonl" <<'PY'
import json
import sys
from pathlib import Path

path = Path(sys.argv[1])
rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]
errors = sum(row.get("status") != "ok" for row in rows)
print(f"Raport bazowy: {len(rows)} plików, {errors} błędów")
if len(rows) != 3000 or errors:
    raise SystemExit("Raport bazowy jest niekompletny; szczegóły są w logu.")
PY

echo "[3/4] Ruff SIM300 --fix..."
mkdir -p "$OUT/ruff/fix_sim300"
cp -a "$OUT/watermarked" "$OUT/ruff/fix_sim300/watermarked"
if ACW/.tools/local/bin/ruff check --isolated --select SIM300 \
  --fix-only --fixable SIM300 "$OUT/ruff/fix_sim300/watermarked" >> "$LOG" 2>&1; then
  :
else
  ruff_status=$?
  if (( ruff_status > 1 )); then
    echo "Ruff zakończył się kodem $ruff_status; szczegóły są w logu: $LOG" >&2
    exit "$ruff_status"
  fi
fi

echo "[4/4] Detekcja po Ruff i porównanie..."
python3 scripts/acw/detection/run_detection_acw_batch.py \
  --output-dir "$OUT/control_detections" \
  --exclude-rule 38 \
  --exclude-rule 39 \
  --input "sim300_fix=$OUT/ruff/fix_sim300/watermarked" >> "$LOG" 2>&1

python3 - "$OUT/detections/watermarked.jsonl" \
  "$OUT/control_detections/sim300_fix.jsonl" <<'PY'
import json
import sys
from pathlib import Path

def load(name: str) -> dict[str, dict]:
    path = Path(name)
    return {
        row["file"]: row
        for row in (json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line)
    }

before = load(sys.argv[1])
after = load(sys.argv[2])
errors_before = sum(row.get("status") != "ok" for row in before.values())
errors_after = sum(row.get("status") != "ok" for row in after.values())
print(f"Błędy detekcji: przed Ruff={errors_before}, po SIM300={errors_after}")
if errors_before or errors_after or before.keys() != after.keys():
    raise SystemExit("Porównanie niekompletne; szczegóły są w logu.")

detected = {file for file, row in before.items() if row.get("positive") == 1}
losses = sum(after[file].get("positive") == 0 for file in detected)
print(f"Wykryte przed Ruff: {len(detected)}")
print(f"Straty po SIM300: {losses}/{len(detected)}")
PY

echo "Wyniki: $OUT"
echo "Log: $LOG"
pause_before_exit
