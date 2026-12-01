#!/usr/bin/env python3
"""Detect multiple ACW corpora, applying ACW separately to at most 3000 files."""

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

MAX_FILES_PER_APPLY = 3000
MAX_ERROR_FRACTION = 0.5


def chunks(files: list[Path], size: int):
    for start in range(0, len(files), size):
        yield files[start:start + size]


def normalize_errors(operation_errors: list[dict], candidate: Path) -> dict[str, list[dict]]:
    result: dict[str, list[dict]] = {}
    for original in operation_errors:
        row = dict(original)
        raw_path = row.get("file")
        if raw_path:
            try:
                relative = Path(raw_path).resolve().relative_to(candidate.resolve()).as_posix()
            except ValueError:
                relative = str(raw_path)
            row["file"] = relative
        result.setdefault(str(row.get("file") or "<directory>"), []).append(row)
    return result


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

    total_errors = total_detected = total_files = 0
    with tempfile.TemporaryDirectory(prefix="acw-detect-") as temporary:
        temp_root = Path(temporary)
        for label, source, files in inputs:
            rows = []
            for chunk_number, file_chunk in enumerate(chunks(files, MAX_FILES_PER_APPLY), 1):
                candidate = temp_root / f"candidate-{len(rows)}"
                candidate.mkdir()
                for source_file in file_chunk:
                    relative = source_file.relative_to(source)
                    target = candidate / relative
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(source_file, target)

                try:
                    injector.apply(str(candidate))
                    errors = normalize_errors(injector.operation_errors, candidate)
                    fatal_error = None
                except Exception as error:
                    fatal_error = f"{type(error).__name__}: {error}"
                    errors = {
                        path.relative_to(source).as_posix(): [{
                            "file": path.relative_to(source).as_posix(),
                            "scope": "directory", "error": fatal_error,
                        }]
                        for path in file_chunk
                    }

                candidate_files = {
                    path.relative_to(candidate).as_posix(): path
                    for path in candidate.rglob("*.py")
                }
                for source_file in file_chunk:
                    relative_name = source_file.relative_to(source).as_posix()
                    candidate_file = candidate_files.get(relative_name)
                    file_errors = errors.get(relative_name, [])
                    if candidate_file is None:
                        file_errors = file_errors or [{
                            "file": relative_name, "error": "file missing after ACW operation",
                        }]
                        row = {"file": relative_name, "status": "error", "positive": None,
                               "error": "file missing after ACW operation", "errors": file_errors}
                    elif file_errors:
                        messages = [str(error.get("error", "ACW operation error"))
                                    for error in file_errors]
                        row = {"file": relative_name, "status": "error", "positive": None,
                               "error": fatal_error or "; ".join(messages), "errors": file_errors}
                    else:
                        unchanged = source_file.read_bytes() == candidate_file.read_bytes()
                        row = {"file": relative_name, "status": "ok", "positive": int(unchanged),
                               "unchanged": unchanged}
                    rows.append(row)
                shutil.rmtree(candidate, ignore_errors=True)

                chunk_rows = rows[-len(file_chunk):]
                chunk_errors = sum(row["status"] != "ok" for row in chunk_rows)
                corpus_errors = sum(row["status"] != "ok" for row in rows)
                if corpus_errors / len(files) > MAX_ERROR_FRACTION:
                    report_path = output_dir / f"{label}.jsonl"
                    failures_path = report_path.with_name(f"{report_path.stem}.errors.jsonl")
                    write_jsonl(failures_path, [row for row in rows if row["status"] != "ok"])
                    print(f"ABORT: {label} has {corpus_errors}/{len(files)} errors (>50%). "
                          f"Existing detection report was left untouched.",
                          file=sys.stderr)
                    for failure in chunk_rows:
                        if failure["status"] == "error":
                            print(json.dumps(failure, ensure_ascii=False), file=sys.stderr)
                            break
                    return 2
                print(f"{label}: completed chunk {chunk_number}, {len(file_chunk)} files, "
                      f"{chunk_errors} errors")

            report_path = output_dir / f"{label}.jsonl"
            count_errors = sum(row["status"] != "ok" for row in rows)
            if count_errors / len(files) > MAX_ERROR_FRACTION:
                failures_path = report_path.with_name(f"{report_path.stem}.errors.jsonl")
                write_jsonl(failures_path, [row for row in rows if row["status"] != "ok"])
                print(f"ABORT: {label} has {count_errors}/{len(files)} errors (>50%). "
                      f"Existing detection report was left untouched.", file=sys.stderr)
                return 2
            write_jsonl(report_path, rows)
            failures_path = report_path.with_name(f"{report_path.stem}.errors.jsonl")
            failures = [row for row in rows if row["status"] != "ok"]
            if failures:
                write_jsonl(failures_path, failures)
            else:
                failures_path.unlink(missing_ok=True)
            count_detected = sum(row.get("positive") == 1 for row in rows)
            total_files += len(rows)
            total_errors += len(failures)
            total_detected += count_detected
            print(f"{label}: {len(rows)} files, {count_detected} detected, "
                  f"{len(failures)} errors -> {report_path}")

    print(json.dumps({"files": total_files, "detected": total_detected,
                      "errors": total_errors, "selected_rules": selected_rules}, ensure_ascii=False))
    return int(total_errors > 0)


if __name__ == "__main__":
    raise SystemExit(main())
