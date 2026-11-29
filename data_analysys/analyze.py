#!/usr/bin/env python3
"""Reproducible exploratory analysis for the ACW/SEW experiment."""

import csv
from decimal import Decimal, localcontext
import json
import math
import random
import re
import tokenize
import io
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
MODELS = ("llama", "qwen")
METHODS = ("acw", "sew")
STAGES = ("original", "watermarked", "ruff_default", "ruff_strict")
OUTCOMES = (1, 0, -1, "error")
BOOTSTRAPS = 2000


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_report(path, model, expected):
    rows = {}
    for row in read_jsonl(path):
        sample_path = row.get("input") or row.get("file", "")
        match = re.search(r"(?:^|/)(llama|qwen)_(\d+)\.py$", sample_path)
        if not match:
            raise ValueError(f"Bad sample path in {path}: {sample_path}")
        if match.group(1) != model:
            continue
        sample = int(match.group(2))
        if sample in rows:
            raise ValueError(f"Duplicate sample {model}_{sample} in {path}")
        rows[sample] = row
    if set(rows) != set(range(1, expected + 1)):
        raise ValueError(f"{path}: expected exactly {expected} samples, found {len(rows)}")
    return rows


def outcome(row):
    if row.get("status", "ok") != "ok":
        return "error"
    if row.get("verdict") == "Insufficient evidence":
        return -1
    value = row.get("positive")
    return value if value in (0, 1) else "error"


def line_count(path):
    """Count lines excluding comment-only lines; retain blank lines."""
    source = path.read_text(encoding="utf-8")
    lines = source.splitlines()
    comments = set()
    try:
        for token in tokenize.generate_tokens(io.StringIO(source).readline):
            if token.type == tokenize.COMMENT:
                line, col = token.start
                if not lines[line - 1][:col].strip():
                    comments.add(line)
    except (IndentationError, tokenize.TokenError) as error:
        raise ValueError(f"Cannot tokenize {path}: {error}") from error
    return sum(i not in comments for i in range(1, len(lines) + 1))


def write_csv(filename, rows, fields=None):
    path = OUT / filename
    if fields is None:
        fields = list(rows[0]) if rows else []
    with path.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    return path


def wilson(successes, total, z=1.959963984540054):
    if not total:
        return "", ""
    p = successes / total
    den = 1 + z*z/total
    center = (p + z*z/(2*total)) / den
    half = z * math.sqrt(p*(1-p)/total + z*z/(4*total*total)) / den
    return center-half, center+half


def mcnemar_exact(a, b):
    """Two-sided exact McNemar p-value; a,b are discordant pair counts."""
    n = a + b
    if n == 0:
        return "1.000000e+00"
    tail = sum(math.comb(n, k) for k in range(min(a, b) + 1))
    with localcontext() as context:
        context.prec = 40
        p_value = min(Decimal(1), Decimal(2 * tail) / (Decimal(2) ** n))
        return f"{p_value:.6E}"


def bootstrap_diff(left, right, clusters, seed):
    """Cluster-bootstrap CI for right-minus-left detection rate."""
    grouped = defaultdict(list)
    for lval, rval, cluster in zip(left, right, clusters):
        if lval in (0, 1) and rval in (0, 1):
            grouped[cluster].append((lval, rval))
    keys = list(grouped)
    pairs = [pair for group in grouped.values() for pair in group]
    if not pairs:
        return 0, "", "", ""
    observed = sum(r-l for l, r in pairs) / len(pairs)
    rng = random.Random(seed)
    estimates = []
    for _ in range(BOOTSTRAPS):
        sample = [rng.choice(keys) for _ in keys]
        diffs = [r-l for key in sample for l, r in grouped[key]]
        if diffs:
            estimates.append(sum(diffs) / len(diffs))
    estimates.sort()
    low = estimates[int(0.025 * (len(estimates)-1))]
    high = estimates[int(0.975 * (len(estimates)-1))]
    return len(pairs), observed, low, high


def paired_test(label, model, method, stage, left, right, clusters, seed):
    valid = [(a, b) for a, b in zip(left, right) if a in (0, 1) and b in (0, 1)]
    n01 = sum(a == 0 and b == 1 for a, b in valid)
    n10 = sum(a == 1 and b == 0 for a, b in valid)
    n, diff, low, high = bootstrap_diff(left, right, clusters, seed)
    return {
        "comparison": label, "model": model, "method": method, "stage": stage,
        "n_conclusive_pairs": len(valid), "zero_to_one": n01, "one_to_zero": n10,
        "mcnemar_exact_p_unclustered": mcnemar_exact(n01, n10),
        "cluster_bootstrap_n": n, "rate_difference_right_minus_left": diff,
        "cluster_bootstrap_ci95_low": low, "cluster_bootstrap_ci95_high": high,
    }


def summarize():
    detection_rows, transition_rows, problem_rows = [], [], []
    tests = []
    operation_rows, ruff_rows, line_rows, embedding_rows = [], [], [], []
    loaded = {}

    for model in MODELS:
        generations_path = ROOT / f"source_data/apps500_{model}/generations.jsonl"
        generations = read_jsonl(generations_path)
        sample_count = len(generations)
        ids = [row["problem_id"] for row in generations]
        if sample_count != 1500:
            raise ValueError(f"Expected 1500 generations for {model}, found {sample_count}")
        for method in METHODS:
            if method == "acw":
                pipeline = ROOT / "results/apps500_acw_pipeline"
                sources = {
                    stage: pipeline / f"detections/{filename}"
                    for stage, filename in (
                        ("original", "original.jsonl"),
                        ("watermarked", "watermarked.jsonl"),
                        ("ruff_default", "ruff_default.jsonl"),
                        ("ruff_strict", "ruff_strict.jsonl"),
                    )
                }
                reports = {stage: load_report(path, model, sample_count) for stage, path in sources.items()}
                operations = {}
                for sample in range(1, sample_count + 1):
                    name = f"{model}_{sample}.py"
                    original = pipeline / "original" / model / name
                    watermarked = pipeline / "watermarked" / model / name
                    original_report = reports["original"][sample]
                    operations[name] = {
                        "input": str(original),
                        "status": original_report.get("status", "ok"),
                        "changed": original.read_bytes() != watermarked.read_bytes(),
                    }
                out_files = {
                    stage: {i: pipeline / "ruff" / profile / model / f"{model}_{i}.py"
                            for i in range(1, sample_count + 1)}
                    for stage, profile in (("ruff_default", "default"), ("ruff_strict", "strict"))
                }
            else:
                sources = {
                    "original": ROOT / f"results/detections/raw/{model}_generated_sew.jsonl",
                    "watermarked": ROOT / f"results/detections/raw/{model}_sew.jsonl",
                    "ruff_default": ROOT / f"results/detections/after_ruff/{model}_sew_default.jsonl",
                    "ruff_strict": ROOT / f"results/detections/after_ruff/{model}_sew_strict.jsonl",
                }
                reports = {stage: load_report(path, model, sample_count) for stage, path in sources.items()}
                op_path = ROOT / f"source_data/apps500_{model}/sew_report.jsonl"
                operations = {Path(row["input"]).name: row for row in read_jsonl(op_path)}
                if len(operations) != sample_count:
                    raise ValueError(f"{op_path}: expected {sample_count} operation records")
                out_files = {
                    stage: {i: ROOT / f"source_data/apps500_{model}/ruff/{'default' if stage == 'ruff_default' else 'strict'}/sew/{model}_{i}.py"
                            for i in range(1, sample_count+1)}
                    for stage in ("ruff_default", "ruff_strict")
                }
            result_map = {stage: {i: outcome(row) for i, row in report.items()} for stage, report in reports.items()}
            loaded[model, method] = {"ids": ids, "reports": reports, "outcomes": result_map, "operations": operations}

            # Outcome summaries with both all-sample and conclusive denominators.
            for stage in STAGES:
                vals = [result_map[stage][i] for i in range(1, sample_count+1)]
                counts = Counter(vals)
                conclusive = counts[0] + counts[1]
                lo_all, hi_all = wilson(counts[1], sample_count)
                lo_con, hi_con = wilson(counts[1], conclusive)
                detection_rows.append({
                    "model": model, "method": method.upper(), "stage": stage,
                    "n": sample_count, "detected_1": counts[1], "not_detected_0": counts[0],
                    "insufficient_-1": counts[-1], "errors": counts["error"],
                    "detected_rate_all": counts[1]/sample_count,
                    "wilson95_all_low": lo_all, "wilson95_all_high": hi_all,
                    "conclusive_n": conclusive,
                    "detected_rate_conclusive": counts[1]/conclusive if conclusive else "",
                    "wilson95_conclusive_low": lo_con, "wilson95_conclusive_high": hi_con,
                })

                # Detection by original-code line-count band.
                bins = ((1,10,"1-10"),(11,25,"11-25"),(26,50,"26-50"),(51,100,"51-100"),(101,10**9,"101+"))
                band_counts = {label: Counter() for _,_,label in bins}
                for sample in range(1, sample_count+1):
                    code_path = ROOT / f"source_data/apps500_{model}/generated/{model}_{sample}.py"
                    count_lines = line_count(code_path)
                    band = next(label for low,high,label in bins if low <= count_lines <= high)
                    band_counts[band][result_map[stage][sample]] += 1
                for _,_,band in bins:
                    c = band_counts[band]
                    n = sum(c.values()); con = c[0]+c[1]
                    line_rows.append({
                        "model":model,"method":method.upper(),"stage":stage,"line_band":band,
                        "n":n,"detected_1":c[1],"not_detected_0":c[0],"insufficient_-1":c[-1],
                        "errors":c["error"],"detected_rate_conclusive":c[1]/con if con else "",
                        "insufficient_rate":c[-1]/n if n else "",
                    })

                # Keep per-problem triplets; this is a consistency view, not an aggregate label.
                grouped = defaultdict(list)
                for sample, pid in enumerate(ids, 1):
                    grouped[pid].append(result_map[stage][sample])
                for pid, vals_for_problem in grouped.items():
                    pattern = "|".join(str(v) for v in vals_for_problem)
                    problem_rows.append({
                        "model":model,"method":method.upper(),"stage":stage,"problem_id":pid,
                        "n_generations":len(vals_for_problem),"sample_outcomes":pattern,
                        "all_same":int(len(set(vals_for_problem))==1),
                    })

            # Watermark operation success, no-op and failure are separate from detection.
            op_counts = Counter(row.get("status") for row in operations.values())
            changed_counts = Counter(bool(row.get("changed")) for row in operations.values())
            failures = [name for name,row in operations.items() if row.get("status") != "ok"]
            operation_rows.append({
                "model":model,"method":method.upper(),"n":sample_count,
                "status_ok":op_counts["ok"],"status_fail":sample_count-op_counts["ok"],
                "changed_true":changed_counts[True],"unchanged":changed_counts[False],
                "failure_samples":";".join(failures),
            })
            for subset, keep in (
                ("status_ok", lambda row: row.get("status") == "ok"),
                ("changed_true", lambda row: row.get("status") == "ok" and row.get("changed")),
            ):
                selected={i for i in range(1,sample_count+1) if keep(operations[f"{model}_{i}.py"])}
                for stage in ("watermarked","ruff_default","ruff_strict"):
                    counts=Counter(result_map[stage][i] for i in selected)
                    n=len(selected); con=counts[0]+counts[1]
                    embedding_rows.append({
                        "model":model,"method":method.upper(),"subset":subset,"stage":stage,
                        "n":n,"detected_1":counts[1],"not_detected_0":counts[0],
                        "insufficient_-1":counts[-1],"errors":counts["error"],
                        "detected_rate_conclusive":counts[1]/con if con else "",
                    })

            # Check whether default and strict are distinct outputs and detections.
            same_code = same_detection = 0
            for sample in range(1, sample_count+1):
                default_path=out_files["ruff_default"][sample]
                strict_path=out_files["ruff_strict"][sample]
                same_code += default_path.read_bytes()==strict_path.read_bytes()
                same_detection += result_map["ruff_default"][sample]==result_map["ruff_strict"][sample]
            ruff_rows.append({"model":model,"method":method.upper(),"n":sample_count,
                              "byte_identical_default_vs_strict":same_code,
                              "different_code_files":sample_count-same_code,
                              "same_detection_outcome":same_detection,
                              "different_detection_outcome":sample_count-same_detection})

            # Paired transitions within the same sample.
            for left_stage,right_stage in (("original","watermarked"),("watermarked","ruff_default"),
                                           ("watermarked","ruff_strict"),("ruff_default","ruff_strict")):
                left=[result_map[left_stage][i] for i in range(1,sample_count+1)]
                right=[result_map[right_stage][i] for i in range(1,sample_count+1)]
                pairs=Counter((a,b) for a,b in zip(left,right))
                transition_rows.append({"model":model,"method":method.upper(),"from_stage":left_stage,
                                        "to_stage":right_stage,"transitions":json.dumps({f"{a}->{b}":n for (a,b),n in sorted(pairs.items(),key=lambda x:str(x[0]))},ensure_ascii=False)})
                tests.append(paired_test("stage_change",model,method.upper(),f"{left_stage}->{right_stage}",left,right,ids,
                                         seed=1000+len(tests)))

    # Cross-method and cross-model paired comparisons at each pipeline stage.
    for model in MODELS:
        ids=loaded[model,"acw"]["ids"]
        for stage in STAGES:
            left=[loaded[model,"acw"]["outcomes"][stage][i] for i in range(1,1501)]
            right=[loaded[model,"sew"]["outcomes"][stage][i] for i in range(1,1501)]
            tests.append(paired_test("method_difference",model,"ACW_vs_SEW",stage,left,right,ids,seed=2000+len(tests)))
    for method in METHODS:
        for stage in STAGES:
            ids=loaded["llama",method]["ids"]
            if ids != loaded["qwen",method]["ids"]:
                raise ValueError(f"problem_id order differs across models for {method}")
            left=[loaded["llama",method]["outcomes"][stage][i] for i in range(1,1501)]
            right=[loaded["qwen",method]["outcomes"][stage][i] for i in range(1,1501)]
            tests.append(paired_test("model_difference","llama_vs_qwen",method.upper(),stage,left,right,ids,seed=3000+len(tests)))

    # Main sample-level table preserves every generated file and its problem_id.
    sample_rows=[]
    for model in MODELS:
        ids=loaded[model,"acw"]["ids"]
        for i,pid in enumerate(ids,1):
            record={"model":model,"file":f"{model}_{i}","problem_id":pid,
                    "lines_without_comments_including_blanks":line_count(ROOT/f"source_data/apps500_{model}/generated/{model}_{i}.py")}
            for method in METHODS:
                data=loaded[model,method]
                op=data["operations"][f"{model}_{i}.py"]
                record[f"{method}_embed_status"]=op.get("status")
                record[f"{method}_changed"]=int(bool(op.get("changed")))
                for stage in STAGES:
                    record[f"{method}_{stage}"]=data["outcomes"][stage][i]
            sample_rows.append(record)

    write_csv("sample_data.csv",sample_rows)
    write_csv("detection_summary.csv",detection_rows)
    write_csv("paired_transitions.csv",transition_rows)
    write_csv("paired_tests.csv",tests)
    write_csv("problem_consistency.csv",problem_rows)
    write_csv("line_count_bands.csv",line_rows)
    write_csv("watermark_operations.csv",operation_rows)
    write_csv("embedding_subsets.csv",embedding_rows)
    write_csv("ruff_profile_comparison.csv",ruff_rows)
    make_report(detection_rows,operation_rows,ruff_rows,tests)


def make_report(detection_rows, operation_rows, ruff_rows, tests):
    lines=["# Exploratory analysis", "", "Generated by `analyze.py` using Python's standard library.",
           "All sample rows are retained; `problem_id` is used only to cluster bootstrap samples and inspect triplets.",
           "", "## Detection rates", "", "| Model | Method | Stage | 1 | 0 | -1 | Rate 1 / conclusive |", "|---|---|---|---:|---:|---:|---:|"]
    for r in detection_rows:
        rate="—" if r['detected_rate_conclusive']=="" else f"{r['detected_rate_conclusive']:.1%}"
        lines.append(f"| {r['model']} | {r['method']} | {r['stage']} | {r['detected_1']} | {r['not_detected_0']} | {r['insufficient_-1']} | {rate} |")
    lines += ["", "## Watermark operation status", "", "| Model | Method | OK | Failed | Changed | Unchanged |", "|---|---|---:|---:|---:|---:|"]
    for r in operation_rows:
        lines.append(f"| {r['model']} | {r['method']} | {r['status_ok']} | {r['status_fail']} | {r['changed_true']} | {r['unchanged']} |")
    lines += ["", "## Ruff default vs strict", "", "| Model | Method | Byte-identical files | Different detection outcomes |", "|---|---|---:|---:|"]
    for r in ruff_rows:
        lines.append(f"| {r['model']} | {r['method']} | {r['byte_identical_default_vs_strict']}/{r['n']} | {r['different_detection_outcome']} |")
    key_tests=[r for r in tests if r["comparison"]=="stage_change" and r["stage"] in ("original->watermarked","watermarked->ruff_default")]
    lines += ["", "## Paired changes", "", "Differences are percentage-point changes among conclusive pairs; intervals use a problem-ID cluster bootstrap.",
              "| Model | Method | Change | Difference (pp) | Cluster-bootstrap 95% CI (pp) | Exact McNemar p |",
              "|---|---|---|---:|---:|---:|"]
    for r in key_tests:
        diff=100*r["rate_difference_right_minus_left"]
        low=100*r["cluster_bootstrap_ci95_low"]
        high=100*r["cluster_bootstrap_ci95_high"]
        lines.append(f"| {r['model']} | {r['method']} | {r['stage']} | {diff:.1f} | [{low:.1f}, {high:.1f}] | {r['mcnemar_exact_p_unclustered']} |")
    lines += ["", "## Interpretation notes", "",
              "- `-1` means the SEW detector reported insufficient evidence; it is not an embedding failure.",
              "- `abstain:not_converged` is recorded separately in `watermark_operations.csv` and the sample-level table.",
              "- McNemar p-values in `paired_tests.csv` are exact, unclustered, and unadjusted for 32 comparisons; cluster-bootstrap intervals resample the 500 problem IDs.",
              "- Baseline positives are detector positives on unwatermarked generated code; treat them as empirical false-positive observations.",
              "- Line-count bands are descriptive; blank lines are included because ACW/SEW rules can modify them.",
              "- See the CSV files for per-sample transitions and per-problem generation patterns."]
    (OUT/"analysis_report.md").write_text("\n".join(lines)+"\n",encoding="utf-8")


if __name__ == "__main__":
    summarize()
