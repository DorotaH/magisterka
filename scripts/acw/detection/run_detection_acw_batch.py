#!/usr/bin/env python3
"""Detect ACW fixed points across several corpora with one injector startup."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts/acw"))

from run_acw_pipeline import load_acw_injector, python_files, write_jsonl  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", action="append", required=True, metavar="LABEL=DIR",
                        help="Corpus to detect; repeat for each corpus, using a unique label")
    parser.add_argument("--output-dir", required=True, type=Path,
                        help="Directory for one JSONL report per input label")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--transforms", type=int, default=46)
    parser.add_argument("--batch", type=int, default=5)
    parser.add_argument("--exclude-rule", type=int, action="append", default=[])
    args = parser.parse_args()

    inputs: list[tuple[str, Path, list[Path]]] = []
    seen: set[str] = set()
    for spec in args.input:
        if "=" not in spec:
            parser.error(f"Input must be LABEL=DIR: {spec}")
        label, raw_dir = spec.split("=", 1)
        label_path = Path(label)
        if (not label or label in seen or label_path.is_absolute()
                or any(part in {"", ".", ".."} for part in label_path.parts)):
            parser.error(f"Invalid or duplicate label: {label!r}")
        source = Path(raw_dir).resolve()
        if not source.is_dir():
            parser.error(f"Input directory does not exist: {source}")
        files = python_files(source)
        if not files:
            parser.error(f"No Python files found under {source}")
        seen.add(label)
        inputs.append((label, source, files))

    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    injector = load_acw_injector(args.batch, args.seed, args.transforms)
    excluded = set(args.exclude_rule)
    injector.selected_rules = [rule for rule in injector.selected_rules if rule not in excluded]
    selected_rules = list(injector.selected_rules)

    with tempfile.TemporaryDirectory(prefix="acw-detect-batch-") as temporary:
        root = Path(temporary)
        candidate_root = root / "candidate"
        candidate_root.mkdir()
        for label, source, _ in inputs:
            shutil.copytree(source, candidate_root / label)

        try:
            injector.apply(str(candidate_root))
            errors: set[str] = set()
            for error in injector.operation_errors:
                raw_path = error.get("file")
                if not raw_path:
                    continue
                try:
                    relative = Path(raw_path).resolve().relative_to(candidate_root.resolve())
                except ValueError:
                    continue
                errors.add(relative.as_posix())
            fatal_error = None
        except Exception as error:
            errors = {
                (Path(label) / path.relative_to(source)).as_posix()
                for label, source, files in inputs for path in files
            }
            fatal_error = f"{type(error).__name__}: {error}"

        candidate_files = {
            path.relative_to(candidate_root).as_posix(): path
            for path in candidate_root.rglob("*.py")
        }
        total_errors = total_detected = total_files = 0
        for label, source, files in inputs:
            rows = []
            for source_file in files:
                relative = source_file.relative_to(source)
                relative_name = relative.as_posix()
                key = (Path(label) / relative).as_posix()
                candidate_file = candidate_files.get(key)
                if candidate_file is None:
                    row = {"file": relative_name, "status": "error", "positive": None,
                           "error": "file missing after ACW operation"}
                elif key in errors:
                    row = {"file": relative_name, "status": "error", "positive": None,
                           "error": fatal_error or "ACW operation error"}
                else:
                    unchanged = source_file.read_bytes() == candidate_file.read_bytes()
                    row = {"file": relative_name, "status": "ok", "positive": int(unchanged),
                           "unchanged": unchanged}
                rows.append(row)
            report_path = output_dir / f"{label}.jsonl"
            write_jsonl(report_path, rows)
            total_files += len(rows)
            total_errors += sum(row["status"] != "ok" for row in rows)
            total_detected += sum(row.get("positive") == 1 for row in rows)
            print(f"{label}: {len(rows)} files, {sum(r.get('positive') == 1 for r in rows)} detected, "
                  f"{sum(r['status'] != 'ok' for r in rows)} errors -> {report_path}")

    print(json.dumps({"files": total_files, "detected": total_detected,
                      "errors": total_errors, "selected_rules": selected_rules}, ensure_ascii=False))
    return int(total_errors > 0)


if __name__ == "__main__":
    raise SystemExit(main())
