#!/usr/bin/env python3
"""Run grouped or per-rule Ruff fix ablations and rank their ACW impact."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load_jsonl(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def family(code: str) -> str:
    for prefix in ("ICN", "PERF", "PLR", "PLW", "RET", "RUF", "SIM", "UP", "EM", "PIE"):
        if code.startswith(prefix):
            return prefix
    if code.startswith("C4"):
        return "C4"
    return code[0]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--experiment", type=Path, required=True,
                        help="Output directory of run_acw_pipeline.py")
    parser.add_argument("--level", choices=("groups", "rules"), default="groups")
    parser.add_argument("--families", nargs="*", help="Limit rule-level run to these families")
    parser.add_argument("--ruff", type=Path, default=ROOT / "ACW/.tools/local/bin/ruff")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--transforms", type=int, default=46)
    parser.add_argument("--batch", type=int, default=5)
    args = parser.parse_args()
    experiment = args.experiment.resolve()
    base = experiment / "watermarked/acw/with_rule45"
    findings_path = experiment / "metadata/ruff/initial_findings_with_rule45.jsonl"
    baseline_path = experiment / "detections/watermarked/acw/with_rule45.jsonl"
    for required in (base, findings_path, baseline_path):
        if not required.exists():
            parser.error(f"Required experiment input is missing: {required}")

    rules_by_family: dict[str, set[str]] = {}
    for row in load_jsonl(findings_path):
        if "/watermarked/" not in row.get("filename", ""):
            continue
        fix = row.get("fix")
        code = row.get("code")
        if code and fix and fix.get("applicability") != "unsafe":
            rules_by_family.setdefault(family(code), set()).add(code)
    if args.level == "groups":
        candidates = {group: sorted(codes) for group, codes in rules_by_family.items()}
    else:
        candidates = {code: [code] for group, codes in rules_by_family.items()
                     if not args.families or group in args.families for code in codes}
    if not candidates:
        parser.error("No fixable rule candidates were found")

    baseline = {row["file"]: row.get("positive") for row in load_jsonl(baseline_path)
                if row.get("status") == "ok"}
    output_root = experiment / "ablation/ruff_fix"
    output_root.mkdir(parents=True, exist_ok=True)
    ablations = []
    detect_args = []
    for key, codes in sorted(candidates.items()):
        candidate = output_root / args.level / key / "watermarked"
        if candidate.exists():
            shutil.rmtree(candidate)
        shutil.copytree(base, candidate)
        command = [str(args.ruff), "check", "--isolated", "--select", key,
                   "--fix-only", "--fixable", key, str(candidate)]
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
        if result.returncode not in (0, 1):
            raise RuntimeError(f"Ruff ablation {key} failed: {result.stderr[-3000:]}")

        base_files = {p.relative_to(base): p for p in base.rglob("*.py")}
        candidate_files = {p.relative_to(candidate): p for p in candidate.rglob("*.py")}
        changed = {relative.as_posix() for relative, path in base_files.items()
                   if relative in candidate_files and path.read_bytes() != candidate_files[relative].read_bytes()}
        detection_label = f"{args.level}/{key}/acw_detections"
        detection_path = output_root / f"{detection_label}.jsonl"
        detect_args.extend(("--input", f"{detection_label}={candidate}"))
        ablations.append({"key": key, "codes": codes,
                          "detection_path": detection_path, "changed": changed,
                          "corpus_files": len(base_files)})

    # Keep one Python/injector startup, but apply ACW to each rule corpus
    # separately; the detector chunks every ACW application at 3000 files.
    detect_command = [
        sys.executable, str(ROOT / "scripts/acw/detection/run_detection_acw_batch.py"),
        "--output-dir", str(output_root), "--seed", str(args.seed),
        "--transforms", str(args.transforms), "--batch", str(args.batch), *detect_args,
    ]
    detected = subprocess.run(detect_command, cwd=ROOT, capture_output=True, text=True, check=False)
    if detected.returncode != 0:
        detail = (detected.stderr or detected.stdout or f"exit code {detected.returncode}").strip()
        raise RuntimeError(f"ACW batch detection failed: {detail[-3000:]}")

    summary = []
    for ablation in ablations:
        key = ablation["key"]
        codes = ablation["codes"]
        changed = ablation["changed"]
        detection_path = ablation["detection_path"]
        after = {row["file"]: row.get("positive") for row in load_jsonl(detection_path)
                 if row.get("status") == "ok"}
        previously_detected = {file for file in changed if baseline.get(file) == 1}
        losses = sum(after.get(file) == 0 for file in previously_detected)
        harm = losses / len(previously_detected) if previously_detected else None
        reach = len(changed) / ablation["corpus_files"] if ablation["corpus_files"] else 0
        summary.append({"level": args.level, "candidate": key, "rules": codes,
                        "changed_files": len(changed), "corpus_files": ablation["corpus_files"],
                        "changed_previously_detected": len(previously_detected),
                        "detection_losses": losses, "reach": reach,
                        "harm_fraction": harm,
                        "impact": reach * harm if harm is not None else None,
                        "detection_report": str(detection_path)})
        print(f"{key}: changed={len(changed)}, losses={losses}/"
              f"{len(previously_detected)} previously detected")

    summary.sort(key=lambda row: row["impact"] if row["impact"] is not None else -1,
                 reverse=True)
    with (output_root / f"summary_{args.level}.jsonl").open("w", encoding="utf-8") as stream:
        for row in summary:
            stream.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"Summary: {output_root / f'summary_{args.level}.jsonl'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
