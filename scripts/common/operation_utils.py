"""Shared command-line helpers for processing Python files in batches."""

from __future__ import annotations

import argparse
import contextlib
import importlib
import json
import os
import shutil
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]


@contextlib.contextmanager
def suppress_child_output():
    sys.stdout.flush()
    sys.stderr.flush()
    saved_stdout, saved_stderr = os.dup(1), os.dup(2)
    with open(os.devnull, "w") as sink:
        try:
            os.dup2(sink.fileno(), 1)
            os.dup2(sink.fileno(), 2)
            yield
        finally:
            os.dup2(saved_stdout, 1)
            os.dup2(saved_stderr, 2)
            os.close(saved_stdout)
            os.close(saved_stderr)


def add_io_arguments(parser: argparse.ArgumentParser, output_help: str = "Output directory") -> None:
    parser.add_argument("--input", required=True, type=Path, help="Python file or directory")
    parser.add_argument("--output", required=True, type=Path, help=output_help)


def setup_sew():
    sew_path = str(ROOT / "SEW")
    if sew_path not in sys.path:
        sys.path.insert(0, sew_path)
    local = ROOT / "ACW/.tools/local/lib"
    for package_path in local.glob("python*/*-packages"):
        package = str(package_path)
        if package not in sys.path:
            sys.path.insert(0, package)
        os.environ["PYTHONPATH"] = package + os.pathsep + os.environ.get("PYTHONPATH", "")
    return importlib.import_module("sew")


def progress(completed: int, total: int, interval: int = 250) -> None:
    if completed % interval == 0 or completed == total:
        print(f"{completed}/{total} próbek przebadanych")


def python_files(input_path: Path) -> list[Path]:
    if input_path.is_file():
        if input_path.suffix != ".py":
            raise ValueError(f"Input file must end in .py: {input_path}")
        return [input_path.resolve()]
    if not input_path.is_dir():
        raise FileNotFoundError(input_path)
    return sorted(path.resolve() for path in input_path.rglob("*.py") if path.is_file())


def output_path(source: Path, input_path: Path, output: Path) -> Path:
    input_path = input_path.resolve()
    output = output.resolve()
    target = output / relative_path(source, input_path)
    if target == source:
        raise ValueError("Output must not overwrite the input file")
    return target


def relative_path(source: Path, input_path: Path) -> Path:
    return Path(source.name) if input_path.is_file() else source.relative_to(input_path.resolve())


def write_report(path: Path | None, rows: list[dict[str, Any]]) -> None:
    if path is None:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")


def copy_file(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)


