#!/usr/bin/env bash
# Warunek `ruff check --fix` (bezpieczne poprawki, konfiguracja kanoniczna scripts/common/ruff/config/ruff.toml),
# liczony tak samo jak warunek `ruff format`: na oryginalach (FP) i na kodzie oznakowanym (TPR).
#
# Uzycie (z dowolnego katalogu):
#   ./run_ruff_fix_experiment.sh                  # apply + detect, apps500 i apps_human
#   ./run_ruff_fix_experiment.sh apply apps500    # tylko zastosowanie poprawek na apps500
#   ./run_ruff_fix_experiment.sh detect apps_human
#
# Wynikowe katalogi z kodem:  results/<zbior>/ruff/fix/...
# Raporty detekcji:           results/<zbior>/detections/ruff/fix/...
# Sciezka do ruff mozna nadpisac:  RUFF=/sciezka/do/ruff ./run_ruff_fix_experiment.sh

set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

STAGE="${1:-all}"       # apply | detect | all
DATASET="${2:-all}"     # apps500 | apps_human | all
RUFF="${RUFF:-ACW/.tools/local/bin/ruff}"
CONFIG="scripts/common/ruff/config/ruff.toml"
ACW_DETECTOR="scripts/acw/detection/run_detection_acw_batch.py"
SEW_DETECTOR="scripts/sew/detection/run_detection_sew_batch.py"
LOG_DIR="results/metadata/ruff_fix"
mkdir -p "$LOG_DIR"

want() { [[ "$DATASET" == "all" || "$DATASET" == "$1" ]]; }

# Kopiuje korpus i stosuje na kopii tylko bezpieczne poprawki lintera.
# Kod wyjscia ruff 0 lub 1 jest poprawny (1 = zostaly niepoprawialne uwagi); 2 = awaria.
apply_fix() {
  local src="$1" dst="$2" name="$3"
  if [[ -d "$dst" ]]; then
    echo "[pomijam] $dst juz istnieje (usun go, aby przeliczyc)"
    return 0
  fi
  mkdir -p "$dst"
  cp -a "$src/." "$dst/"
  local status=0
  "$RUFF" check --config "$CONFIG" --fix-only --no-cache "$dst" \
      >"$LOG_DIR/$name.log" 2>&1 || status=$?
  if (( status > 1 )); then
    echo "Ruff zakonczyl sie kodem $status dla $dst; zobacz $LOG_DIR/$name.log" >&2
    return "$status"
  fi
  # liczba plikow zmienionych wzgledem zrodla (kontrola poprawnosci)
  local changed
  changed=$(diff -rq "$src" "$dst" 2>/dev/null | grep -c '^Files ' || true)
  echo "[ok] $dst: zmienionych plikow $changed (log: $LOG_DIR/$name.log)"
}

apply_apps500() {
  local a=results/apps500
  apply_fix "$a/raw" "$a/ruff/fix/raw" apps500_raw
  apply_fix "$a/watermarked/acw/with_rule45" "$a/ruff/fix/acw_with_rule45/watermarked" apps500_acw_with45
  apply_fix "$a/watermarked/acw/without_rule45" "$a/ruff/fix/acw_without_rule45/watermarked" apps500_acw_without45
  apply_fix "$a/watermarked/sew" "$a/ruff/fix/sew/watermarked" apps500_sew
}

apply_human() {
  local h=results/apps_human
  apply_fix "$h/raw" "$h/ruff/fix/raw" human_raw
  apply_fix "$h/watermarked/acw/without_rule45" "$h/ruff/fix/acw_without_rule45/watermarked" human_acw_without45
  apply_fix "$h/watermarked/sew" "$h/ruff/fix/sew/watermarked" human_sew
}

detect_apps500() {
  local a=results/apps500
  local with45=() without45=() sew=()
  # ACW z regula 45
  with45+=(--input "apps500/detections/ruff/fix/acw_with_rule45/raw=$a/ruff/fix/raw")
  with45+=(--input "apps500/detections/ruff/fix/acw_with_rule45/watermarked=$a/ruff/fix/acw_with_rule45/watermarked")
  # ACW bez reguly 45
  without45+=(--input "apps500/detections/ruff/fix/acw_without_rule45/raw=$a/ruff/fix/raw")
  without45+=(--input "apps500/detections/ruff/fix/acw_without_rule45/watermarked=$a/ruff/fix/acw_without_rule45/watermarked")
  echo "ACW apps500 z regula 45"
  python3 "$ACW_DETECTOR" --output-dir results "${with45[@]}"
  echo "ACW apps500 bez reguly 45"
  python3 "$ACW_DETECTOR" --output-dir results --exclude-rule 45 "${without45[@]}"
  # SEW (Llama i Qwen osobno, tak jak w warunku format)
  for model in llama qwen; do
    sew+=(--input "apps500/detections/ruff/fix/sew/raw/$model=$a/ruff/fix/raw/$model")
    sew+=(--input "apps500/detections/ruff/fix/sew/$model=$a/ruff/fix/sew/watermarked/$model")
  done
  echo "SEW apps500"
  python3 "$SEW_DETECTOR" --output-dir results "${sew[@]}"
}

detect_human() {
  local h=results/apps_human
  echo "ACW apps_human bez reguly 45"
  python3 "$ACW_DETECTOR" --output-dir results --exclude-rule 45 \
    --input "apps_human/detections/ruff/fix/acw_without_rule45_raw=$h/ruff/fix/raw" \
    --input "apps_human/detections/ruff/fix/acw_without_rule45=$h/ruff/fix/acw_without_rule45/watermarked"
  echo "SEW apps_human"
  python3 "$SEW_DETECTOR" --output-dir results \
    --input "apps_human/detections/ruff/fix/sew/raw=$h/ruff/fix/raw" \
    --input "apps_human/detections/ruff/fix/sew/watermarked=$h/ruff/fix/sew/watermarked"
}

if [[ "$STAGE" == "apply" || "$STAGE" == "all" ]]; then
  want apps500 && apply_apps500
  want apps_human && apply_human
fi
if [[ "$STAGE" == "detect" || "$STAGE" == "all" ]]; then
  want apps500 && detect_apps500
  want apps_human && detect_human
fi
echo "Gotowe."