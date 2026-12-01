# Scripts

Run commands from the repository root. ACW and SEW tools are separated under
`scripts/acw/` and `scripts/sew/`; shared helpers are under `scripts/common/`.
All experiment outputs belong under `results/apps500/` or
`results/apps_human/`.

## ACW

`scripts/acw/run_acw_pipeline.py` embeds ACW, applies one `ruff format` pass,
and records detection before and after formatting. The single Ruff config is
`scripts/common/ruff/config/ruff.toml`; its lint rules are also used to collect
candidate diagnostics. ACW's upstream injector excludes rules 5 and 10; pass
`--exclude-rule 45` to omit rule 45 as well.
The root `run_acw_detections.sh` uses the batch wrapper to keep one Python
injector startup per rule set, while ACW itself is applied to separate chunks
of at most 3000 files. The wrapper records operation errors and refuses to
replace a detection report when more than half of a corpus errors.

Example: run ACW without rule 45 and only `ruff format` on all 3000 apps500
solutions:

```bash
python3 scripts/acw/run_acw_pipeline.py \
  --input results/apps500/raw \
  --output results/apps500/runs/acw_without_rule45_format \
  --exclude-rule 45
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
Run `./run_sew_detections.sh` from the repository root to regenerate SEW
detection reports for raw, watermarked, and Ruff-formatted corpora. It batches
all inputs into one detector process. SEW has no rule-45 variant. The apps500
formatted-raw corpus is shared with ACW because formatting acts on the same
original source files. For apps_human, the script creates Ruff-formatted copies
of raw and SEW-watermarked inputs if those copies do not exist yet. Files that
Ruff cannot parse remain in those copies unchanged; their errors are recorded
in `results/apps_human/metadata/sew/ruff_format_errors.jsonl`, and detection
continues for the whole corpus.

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
- The single Ruff formatter is `scripts/common/ruff/run_formatter.py`; it uses
  the canonical config at `scripts/common/ruff/config/ruff.toml`.
