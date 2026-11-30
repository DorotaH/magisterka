# Scripts

This folder contains command-line tools for watermarking Python files, detecting
watermarks, and applying Ruff formatting profiles. Commands accept either a
Python file or a directory, as described below.

## Watermarking

Outputs are written under `--output`, preserving original filenames and
relative directory layout. The console shows errors and progress every 250
files.

```bash
python watermarking/run_watermarking_sew.py --input path/to/input.py --output path/to/watermarked
```

For directory input, pass directory paths to both flags. SEW accepts `--key`
as a hexadecimal key. For ACW research runs, use the original repository's
`WatermarkInjector` through the combined pipeline below; it requires the
Sourcery CLI with an authenticated session.

### ACW research pipeline

The combined script preserves the original input and writes separate copies
for the ACW watermark, Ruff default, and Ruff strict stages. It applies the
upstream ACW injector to whole directories, then saves a per-file fixed-point
comparison for the original, watermarked, and Ruff-formatted versions. It uses
ACW's default seed and transform count unless overridden; the upstream
`WatermarkInjector` itself excludes rules 5 and 10.

```bash
python scripts/run_acw_pipeline.py \
  --input source_data/apps/python_solutions \
  --output results/apps500_acw_pipeline
```

The output directory must not already exist. It contains `original/`,
`watermarked/`, `ruff/default/`, `ruff/strict/`, `detections/`, and
`run_info.json`. Detection JSONL files contain one entry per Python file;
`status: error` rows have no binary verdict. ACW and Ruff failures are recorded
separately under `errors/`. The ACW changes add error reporting and connect
`refactor.py` to its existing `one_rule_format.reformatting_process`; they do
not change the transformation definitions. To exclude an ACW transform without
editing its rule implementation, pass `--exclude-rule ID` (for example,
`--exclude-rule 45`). Ruff parse failures are recorded per file; the other
files and the remaining pipeline stages continue.

## Detection

`--output` is the JSONL report path, with one record per input file. Positive
detections use `positive: 1`; negative detections or insufficient evidence use
`positive: 0`.

```bash
python detection/run_detection_sew.py --input path/to/watermarked.py --output sew-detection.jsonl
```

SEW accepts the same hexadecimal `--key` used for embedding. The old standalone
ACW wrappers have been removed; use the combined pipeline above for ACW
watermarking and per-file fixed-point reports using the original
`WatermarkInjector` flow.

## Ruff attack experiment

The ACW pipeline runs all three Ruff conditions in one invocation on both the
original and ACW-watermarked corpus: `format`, `fix`, and `fix_format` (lint
autofixes followed by formatting). It uses the strict rule set for `check
--fix`; there is no default/strict comparison. Unsafe fixes are disabled. The
output includes Ruff version, one pre-condition JSON scan over both input
corpora (`code` plus a non-null `fix` object identifies fixable findings), post-condition JSON
diagnostics, parse errors, and ACW fixed-point detections for every variant.

```bash
python scripts/run_acw_pipeline.py \
  --input results/apps500_acw_pipeline/original \
  --watermarked-input results/apps500_acw_pipeline/watermarked \
  --output results/apps500_ruff_experiment
```

This reuses existing ACW watermarking and skips re-embedding. If starting from
raw generations, omit `--watermarked-input`; the pipeline will watermark the
input first. `detections/original.jsonl` is the baseline false-positive
check; the `detections/{condition}_{original,watermarked}.jsonl` reports cover
the three Ruff conditions. `ruff_diagnostics/` preserves Ruff's JSON findings.
Run APPS tests on `ruff/{fix,fix_format}/watermarked/` if these fixes are to be
treated as enabled transformations in the experiment.

For the rule ablation, first collect the set of fixable codes with one Ruff
JSON scan on the unmodified corpus (restrict to the codes that are enabled by
`ruff.strict.toml`):

```bash
ruff check --config scripts/formatting/config/ruff.strict.toml \
  --output-format json results/apps500_acw_pipeline/watermarked \
  > results/ruff_ablation_findings.json
```

For each distinct code with `fixable: true`, make a fresh copy of the same
watermarked corpus, run `ruff check --isolated --select CODE --fix-only --fixable CODE`
on that copy (without `--unsafe-fixes`), then run ACW detection on that whole
copy using the existing pipeline's ACW fixed-point detector. Always start
each rule from the same baseline; do not chain rule fixes. The report should
count changed files, and among those detected before the rule, count detection
losses; impact is `(changed files / corpus size) * (detection losses / changed
files that were detected before)`. For SEW, also report the change in p-value
and hit count. This scan plus per-rule detector passes is the only extra ACW
work required after the main three-condition run; no ACW re-embedding is
needed. Record the exact Ruff version and keep `--unsafe-fixes` off.

The grouped-first workflow is automated by `scripts/run_ruff_ablation.py`.
It creates a separate candidate for each Ruff family, applies only fixes from
that family, runs one ACW detection pass on the candidate, and ranks groups by
the impact formula above. Refine harmful groups to individual rules with
`--level rules --families SIM C4` (replace those family names with the groups
that ranked as harmful). Candidates and JSONL rankings are written under
`<experiment>/ablation/`.

```bash
python3 scripts/run_ruff_ablation.py --experiment results/apps500_ruff_experiment
python3 scripts/run_ruff_ablation.py --experiment results/apps500_ruff_experiment \
  --level rules --families SIM C4
```

## Ruff command wrappers (legacy)

Both commands take `--input` as a file or directory and `--output` as a
directory. Original filenames and directory structure are preserved. Actions
are `check` (copy and report), `fix` (Ruff lint autofixes), `format` (Ruff
formatter), and `fix-format`.

```bash
python formatting/run_formatter_default.py --input path/to/source --output path/to/formatted --action format
python formatting/run_formatter_strict.py --input path/to/source --output path/to/fixed --action fix-format --report ruff.jsonl
```

The default profile uses `formatting/config/ruff.default.toml`; the strict
profile uses `formatting/config/ruff.strict.toml`. The supplied rule set is
retained as `ruff.extended.toml` for an optional third profile. Use `--ruff` to
override the Ruff executable path, which defaults to `ACW/.tools/local/bin/ruff`.
