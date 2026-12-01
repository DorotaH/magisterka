# Data analysis

Run from the repository root:

```bash
python3 scripts/common/analysis/analyze_results.py
```

The script uses Python's standard library and writes generated tables under
`results/analysis/`. It validates that every detection report contains the
1500 expected samples before writing results.

## Files

- `sample_data.csv` — one row per generated file, with problem ID, line count, embedding status, and detector outcome at each stage.
- `detection_summary.csv` — counts and rates for `1` detected, `0` not detected, and `-1` insufficient evidence, with Wilson intervals.
- `embedding_subsets.csv` — detection outcomes restricted to successful embedding and to files whose code changed.
- `paired_transitions.csv` — per-sample outcome transitions between pipeline stages.
- `paired_tests.csv` — exact McNemar tests and 95% cluster-bootstrap intervals for paired detection-rate differences.
- `problem_consistency.csv` — outcome triplets for each problem ID; it does not replace the individual sample rows.
- `line_count_bands.csv` — outcomes by original-code line-count band.
- `watermark_operations.csv` — embed success, failure, changed, and unchanged counts.
- `ruff_profile_comparison.csv` — byte-level and detection-outcome comparison of Ruff default and strict.
- `analysis_report.md` — high-level summary.

Blank lines are included in line counts because ACW/SEW can watermark them; comment-only lines are excluded. McNemar p-values are unclustered and unadjusted for the 32 comparisons, so interpret them alongside the problem-ID cluster-bootstrap intervals. Line-count bands are descriptive, not a causal test.
