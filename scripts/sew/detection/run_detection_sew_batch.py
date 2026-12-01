#!/usr/bin/env python3
"""Detect SEW watermarks across several corpora in one Python process."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "SEW"))
sys.path.insert(0, str(ROOT / "scripts/common"))

from operation_utils import progress, python_files, setup_sew, write_report  # noqa: E402


def main() -> int:
    sew = setup_sew()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", action="append", required=True, metavar="LABEL=DIR",
                        help="Corpus to detect; repeat for each corpus, using a unique label")
    parser.add_argument("--output-dir", required=True, type=Path,
                        help="Directory for one JSONL report per input label")
    parser.add_argument("--language", default="python")
    parser.add_argument("--key", default=sew.EXPERIMENT_KEY.hex(), help="Watermark key in hex")
    args = parser.parse_args()
    key = bytes.fromhex(args.key)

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
    total, errors, detected = 0, 0, 0
    for label, source, files in inputs:
        rows = []
        for index, file_path in enumerate(files, 1):
            try:
                result = sew.detect(file_path.read_text(encoding="utf-8"), args.language, key)
                row = {"input": str(file_path), "status": "ok",
                       "positive": int(result.get("verdict") == "Watermark detected"), **result}
            except Exception as error:
                row = {"input": str(file_path), "status": "error",
                       "error": f"{type(error).__name__}: {error}"}
                print(f"ERROR {file_path}: {row['error']}", file=sys.stderr)
            rows.append(row)
            progress(index, len(files))

        report = output_dir / f"{label}.jsonl"
        write_report(report, rows)
        total += len(rows)
        errors += sum(row["status"] != "ok" for row in rows)
        detected += sum(row.get("positive") == 1 for row in rows)
        print(f"{label}: {len(rows)} files, {sum(r.get('positive') == 1 for r in rows)} detected, "
              f"{sum(r['status'] != 'ok' for r in rows)} errors -> {report}")

    print(json.dumps({"files": total, "detected": detected, "errors": errors}, ensure_ascii=False))
    return int(errors > 0)


if __name__ == "__main__":
    raise SystemExit(main())
