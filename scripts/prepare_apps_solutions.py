#!/usr/bin/env python3
"""Extract each solution from the Apps train/test JSONL files into a .py file."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]


def get_solutions(value: Any, source: Path, line_number: int) -> list[str]:
    """Accept the Apps format (a JSON-encoded list) and already-decoded lists."""
    if isinstance(value, str):
        if not value.strip():
            return []
        try:
            value = json.loads(value)
        except json.JSONDecodeError as error:
            raise ValueError(
                f"{source}:{line_number}: 'solutions' is not valid JSON: {error}"
            ) from error
    if not isinstance(value, list):
        raise ValueError(f"{source}:{line_number}: expected 'solutions' to be a list")
    if any(not isinstance(solution, str) for solution in value):
        raise ValueError(f"{source}:{line_number}: every solution must be a string")
    return value


def extract_split(
    source: Path, split: str, output: Path, manifest, selected_ids: set[str] | None
) -> tuple[int, int, set[str]]:
    if not source.is_file():
        raise FileNotFoundError(f"Input file does not exist: {source}")

    written = skipped = 0
    matched_ids: set[str] = set()
    split_output = output / split
    split_output.mkdir(parents=True, exist_ok=True)
    with source.open(encoding="utf-8") as input_file:
        for line_number, line in enumerate(input_file, start=1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(f"{source}:{line_number}: invalid JSON: {error}") from error
            if not isinstance(record, dict):
                raise ValueError(f"{source}:{line_number}: expected a JSON object")
            if "id" not in record:
                raise ValueError(f"{source}:{line_number}: missing problem 'id'")
            problem_id = str(record["id"])
            if selected_ids is not None and problem_id not in selected_ids:
                continue
            matched_ids.add(problem_id)

            solutions = get_solutions(record.get("solutions"), source, line_number)
            if not solutions:
                manifest.write(json.dumps({
                    "file": None,
                    "split": split,
                    "problem_id": record["id"],
                    "solution_number": None,
                    "status": "no_solutions",
                }, ensure_ascii=False) + "\n")
                skipped += 1
                continue
            for solution_number, code in enumerate(solutions, start=1):
                if not code.strip():
                    skipped += 1
                    manifest.write(json.dumps({
                        "file": None,
                        "split": split,
                        "problem_id": record["id"],
                        "solution_number": solution_number,
                        "status": "empty_solution",
                    }, ensure_ascii=False) + "\n")
                    continue
                filename = f"apps_{split}_{record['id']}_s{solution_number:03d}.py"
                relative_file = Path(split) / filename
                target = output / relative_file
                with target.open("w", encoding="utf-8", newline="") as python_file:
                    python_file.write(code)

                manifest.write(json.dumps({
                    "file": relative_file.as_posix(),
                    "split": split,
                    "problem_id": record["id"],
                    "solution_number": solution_number,
                }, ensure_ascii=False) + "\n")
                written += 1
    return written, skipped, matched_ids


def load_problem_ids(mapping_path: Path) -> set[str]:
    mapping = json.loads(mapping_path.read_text(encoding="utf-8"))
    if not isinstance(mapping, list):
        raise ValueError(f"Expected a list in mapping file: {mapping_path}")
    ids = {str(row["problem_id"]) for row in mapping if isinstance(row, dict) and "problem_id" in row}
    if not ids:
        raise ValueError(f"No problem_id values found in mapping file: {mapping_path}")
    return ids


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-dir", type=Path, default=ROOT / "source_data/apps",
        help="Directory containing train.jsonl and test.jsonl",
    )
    parser.add_argument(
        "--output-dir", type=Path, default=ROOT / "source_data/apps/python_solutions",
        help="Output directory for per-solution .py files and manifest.jsonl",
    )
    parser.add_argument(
        "--mapping", type=Path,
        default=ROOT / "source_data/apps500_llama/generated_mapping.json",
        help="generated_mapping.json used to select problem IDs",
    )
    parser.add_argument(
        "--all-problems", action="store_true",
        help="Extract every problem in the selected split instead of filtering by the mapping",
    )
    parser.add_argument(
        "--split", choices=("train", "test", "both"), default="test",
        help="Apps split to search; this mapping refers to the Apps test split",
    )
    args = parser.parse_args()
    selected_ids = None if args.all_problems else load_problem_ids(args.mapping)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = args.output_dir / "manifest.jsonl"
    total_written = total_skipped = 0
    found_ids: set[str] = set()
    with manifest_path.open("w", encoding="utf-8", newline="") as manifest:
        splits = ("train", "test") if args.split == "both" else (args.split,)
        for split in splits:
            written, skipped, matched_ids = extract_split(
                args.input_dir / f"{split}.jsonl", split, args.output_dir, manifest, selected_ids
            )
            total_written += written
            total_skipped += skipped
            found_ids.update(matched_ids)
            print(f"{split}: zapisano {written} plików, brak/puste rozwiązania: {skipped}", flush=True)
    missing_ids = selected_ids - found_ids if selected_ids is not None else set()
    problem_count = f"{len(found_ids)}/{len(selected_ids)}" if selected_ids is not None else str(len(found_ids))
    print(f"Razem: {problem_count} problemów; zapisano {total_written} plików .py; ", end="", flush=True)
    print(f"brak/puste rozwiązania: {total_skipped}; manifest: {manifest_path}", flush=True)
    if missing_ids:
        print(f"UWAGA: {len(missing_ids)} problem_id nie znaleziono: {', '.join(sorted(missing_ids)[:20])}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
