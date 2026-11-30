#!/usr/bin/env python3
"""Run the ACW fixed-point detector on an existing corpus without re-embedding."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from run_acw_pipeline import load_acw_injector, python_files, write_jsonl  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="Directory to detect")
    parser.add_argument("--output", required=True, type=Path, help="JSONL detection report")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--transforms", type=int, default=46)
    parser.add_argument("--batch", type=int, default=5)
    args = parser.parse_args()
    source, report = args.input.resolve(), args.output.resolve()
    files = python_files(source)
    if not files:
        parser.error(f"No Python files found under {source}")
    injector = load_acw_injector(args.batch, args.seed, args.transforms)
    selected_rules = list(injector.selected_rules)
    rows = []
    with tempfile.TemporaryDirectory(prefix="acw-detect-") as temporary:
        candidate = Path(temporary) / "candidate"
        shutil.copytree(source, candidate)
        try:
            injector.apply(str(candidate))
            errors = {Path(row["file"]).resolve() for row in injector.operation_errors
                      if row.get("file")}
        except Exception as error:
            errors = set(files)
            fatal_error = f"{type(error).__name__}: {error}"
        else:
            fatal_error = None
        candidate_files = {path.relative_to(candidate): path for path in candidate.rglob("*.py")}
        for source_file in files:
            relative = source_file.relative_to(source)
            changed = source_file.read_bytes() != candidate_files[relative].read_bytes()
            row = {"file": relative.as_posix(), "status": "ok", "positive": int(not changed),
                   "unchanged": not changed}
            if source_file in errors:
                row.update(status="error", positive=None, error=fatal_error or "ACW operation error")
            rows.append(row)
    write_jsonl(report, rows)
    print(json.dumps({"files": len(rows), "detected": sum(r.get("positive") == 1 for r in rows),
                      "errors": sum(r["status"] != "ok" for r in rows),
                      "selected_rules": selected_rules}, ensure_ascii=False))
    return int(any(row["status"] != "ok" for row in rows))


if __name__ == "__main__":
    raise SystemExit(main())
