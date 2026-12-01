#!/usr/bin/env python3
"""Copy a Python corpus and apply the project's single Ruff format pass."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

import sys
sys.path.insert(0, str(ROOT / "scripts/common"))

from operation_utils import add_io_arguments, copy_file, output_path, python_files, write_report  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    add_io_arguments(parser)
    parser.add_argument("--ruff", type=Path, default=ROOT / "ACW/.tools/local/bin/ruff")
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("--report", type=Path, help="Optional JSONL status report")
    args = parser.parse_args()

    executable = str(args.ruff) if args.ruff.is_file() else shutil.which("ruff")
    if not executable:
        parser.error("Ruff was not found; install it or pass --ruff /path/to/ruff")
    config = ROOT / "scripts/common/ruff/config/ruff.toml"
    rows = []
    files = python_files(args.input)
    for index, source in enumerate(files, 1):
        target = output_path(source, args.input, args.output)
        copy_file(source, target)
        command = [executable, "format", "--config", str(config), str(target)]
        try:
            result = subprocess.run(command, capture_output=True, text=True,
                                    timeout=args.timeout, check=False)
            row = {"input": str(source), "output": str(target), "condition": "format",
                   "status": "ok" if result.returncode == 0 else "error",
                   "changed": source.read_bytes() != target.read_bytes(),
                   "command": command, "returncode": result.returncode,
                   "stdout": result.stdout, "stderr": result.stderr}
        except (OSError, subprocess.TimeoutExpired) as error:
            row = {"input": str(source), "output": str(target), "condition": "format",
                   "status": "error", "error": f"{type(error).__name__}: {error}",
                   "command": command}
        rows.append(row)
        print(f"[{index}/{len(files)}] {source} -> {target}: {row['status']}")
    write_report(args.report, rows)
    return int(any(row["status"] != "ok" for row in rows))


if __name__ == "__main__":
    raise SystemExit(main())
