#!/usr/bin/env python3
"""Run the ACW fixed-point detector on an existing corpus without re-embedding."""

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

MAX_ERROR_FRACTION = 0.5
MAX_FILES_PER_APPLY = 3000


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="Directory to detect")
    parser.add_argument("--output", required=True, type=Path, help="JSONL detection report")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--transforms", type=int, default=46)
    parser.add_argument("--batch", type=int, default=5)
    parser.add_argument("--exclude-rule", type=int, action="append", default=[],
                        help="Exclude an ACW transform ID (repeatable), e.g. --exclude-rule 45")
    args = parser.parse_args()
    source, report = args.input.resolve(), args.output.resolve()
    files = python_files(source)
    if not files:
        parser.error(f"No Python files found under {source}")
    if len(files) > MAX_FILES_PER_APPLY:
        parser.error(
            f"This detector applies ACW to one directory at a time (max {MAX_FILES_PER_APPLY} files); "
            "use run_detection_acw_batch.py to split larger corpora safely"
        )
    injector = load_acw_injector(args.batch, args.seed, args.transforms)
    injector.selected_rules = [
        rule for rule in injector.selected_rules if rule not in set(args.exclude_rule)
    ]
    selected_rules = list(injector.selected_rules)
    rows = []
    with tempfile.TemporaryDirectory(prefix="acw-detect-") as temporary:
        candidate = Path(temporary) / "candidate"
        shutil.copytree(source, candidate)
        try:
            injector.apply(str(candidate))
            errors: dict[str, list[dict]] = {}
            for row in injector.operation_errors:
                raw_path = row.get("file")
                if not raw_path:
                    continue
                try:
                    relative = Path(raw_path).resolve().relative_to(candidate.resolve())
                except ValueError:
                    continue
                normalized = dict(row)
                normalized["file"] = relative.as_posix()
                errors.setdefault(relative.as_posix(), []).append(normalized)
        except Exception as error:
            fatal_error = f"{type(error).__name__}: {error}"
            errors = {
                path.relative_to(source).as_posix(): [{
                    "file": path.relative_to(source).as_posix(),
                    "scope": "directory", "error": fatal_error,
                }]
                for path in files
            }
        else:
            fatal_error = None
        candidate_files = {path.relative_to(candidate): path for path in candidate.rglob("*.py")}
        for source_file in files:
            relative = source_file.relative_to(source)
            relative_name = relative.as_posix()
            candidate_file = candidate_files.get(relative)
            if candidate_file is None:
                row = {"file": relative_name, "status": "error", "positive": None,
                       "error": "file missing after ACW operation"}
            elif relative_name in errors:
                details = errors[relative_name]
                messages = [str(detail.get("error", "ACW operation error")) for detail in details]
                row = {"file": relative_name, "status": "error", "positive": None,
                       "error": fatal_error or "; ".join(messages), "errors": details}
            else:
                changed = source_file.read_bytes() != candidate_file.read_bytes()
                row = {"file": relative_name, "status": "ok", "positive": int(not changed),
                       "unchanged": not changed}
            rows.append(row)
    error_rows = [row for row in rows if row["status"] != "ok"]
    error_report = report.with_name(f"{report.stem}.errors.jsonl")
    if len(error_rows) / len(rows) > MAX_ERROR_FRACTION:
        write_jsonl(error_report, error_rows)
        print(f"ABORT: {len(error_rows)}/{len(rows)} errors (>50%). Existing report was left untouched.",
              file=sys.stderr)
        if error_rows:
            print(json.dumps(error_rows[0], ensure_ascii=False), file=sys.stderr)
        return 2
    write_jsonl(report, rows)
    if error_rows:
        write_jsonl(error_report, error_rows)
    else:
        error_report.unlink(missing_ok=True)
    print(json.dumps({"files": len(rows), "detected": sum(r.get("positive") == 1 for r in rows),
                      "errors": len(error_rows),
                      "selected_rules": selected_rules}, ensure_ascii=False))
    return int(bool(error_rows))


if __name__ == "__main__":
    raise SystemExit(main())
