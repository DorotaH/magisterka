# Scripts

Run commands from the repository root. ACW and SEW tools are separated under
`scripts/acw/` and `scripts/sew/`; shared helpers are under `scripts/common/`.
All experiment outputs belong under `results/apps500/` or
`results/apps_human/`.

## ACW

`scripts/acw/run_acw_pipeline.py` embeds ACW, records detection before and after
Ruff, and writes raw, watermarked, Ruff, detection, error, and run metadata
outputs. ACW's upstream injector excludes rules 5 and 10; pass
`--exclude-rule 45` to omit rule 45 as well. Choose Ruff conditions with the
repeatable `--ruff-condition` option (`format`, `fix`, `fix_format`); omitting
it runs all three.

Example: run ACW without rule 45 and only `ruff format` on all 3000 apps500
solutions:

```bash
python3 scripts/acw/run_acw_pipeline.py \
  --input results/apps500/raw \
  --output results/apps500/runs/acw_without_rule45_format \
  --exclude-rule 45 \
  --ruff-condition format
```

The output directory must be new. It contains `original/`, `watermarked/`,
`ruff/format/{original,watermarked}/`, `detections/`, and metadata. The
checked-in runs are organized under the corresponding `raw/`, `watermarked/`,
`ruff/`, `detections/`, and `metadata/` categories in the dataset directory.
The command uses the local ACW Sourcery runtime and needs its authenticated
session.

`scripts/acw/run_ruff_ablation.py` runs grouped or single-rule Ruff fixes on
the apps500 ACW-watermarked corpus and writes its reports under
`results/apps500/ablation/ruff_fix/`:

```bash
python3 scripts/acw/run_ruff_ablation.py --experiment results/apps500
python3 scripts/acw/run_ruff_ablation.py --experiment results/apps500 \
  --level rules --families SIM RET PLR UP
```

## SEW

Watermark or detect SEW on a file or directory; outputs preserve relative
paths. `--key` defaults to the experiment key and accepts hexadecimal input.

```bash
python3 scripts/sew/watermarking/run_watermarking_sew.py \
  --input results/apps500/raw/llama \
  --output results/apps500/watermarked/sew/llama

python3 scripts/sew/detection/run_detection_sew.py \
  --input results/apps500/watermarked/sew/llama \
  --output results/apps500/detections/watermarked/sew/llama.jsonl
```

## Shared tools

- `scripts/common/prepare_apps_solutions.py` extracts human APPS solutions to
  `results/apps_human/raw/` by default.
- `scripts/common/build_detection_workbook.py` writes
  `results/apps500/reports/watermark_detection.xlsx`.
- `scripts/common/analysis/analyze_results.py` writes tables to
  `results/analysis/`.
- Ruff CLI wrappers and configs are in `scripts/common/ruff/`.
