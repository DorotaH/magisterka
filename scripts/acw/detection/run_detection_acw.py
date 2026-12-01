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
            errors = set()
            for row in injector.operation_errors:
                raw_path = row.get("file")
                if not raw_path:
                    continue
                try:
                    relative = Path(raw_path).resolve().relative_to(candidate.resolve())
                except ValueError:
                    continue
                errors.add(relative.as_posix())
        except Exception as error:
            errors = {path.relative_to(source).as_posix() for path in files}
            fatal_error = f"{type(error).__name__}: {error}"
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
                row = {"file": relative_name, "status": "error", "positive": None,
                       "error": fatal_error or "ACW operation error"}
            else:
                changed = source_file.read_bytes() != candidate_file.read_bytes()
                row = {"file": relative_name, "status": "ok", "positive": int(not changed),
                       "unchanged": not changed}
            rows.append(row)
    write_jsonl(report, rows)
    print(json.dumps({"files": len(rows), "detected": sum(r.get("positive") == 1 for r in rows),
                      "errors": sum(r["status"] != "ok" for r in rows),
                      "selected_rules": selected_rules}, ensure_ascii=False))
    return int(any(row["status"] != "ok" for row in rows))


if __name__ == "__main__":
    raise SystemExit(main())
