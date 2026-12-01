#!/usr/bin/env python3
"""Run the ACW repository's own watermark transform flow on directory snapshots.

This orchestrates ACW's WatermarkInjector without changing its rule definitions.
Sourcery is invoked on whole directories, while fixed-point outcomes are written
per Python file for the original, watermarked, and Ruff-formatted stages.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
ACW_ROOT = ROOT / "ACW"


def load_acw_injector(batch: int, seed: int, transforms: int):
    """Import the upstream ACW implementation and prepare its local runtime."""
    source = ACW_ROOT / "source"
    local = ACW_ROOT / ".tools/local"
    os.environ["PATH"] = str(local / "bin") + os.pathsep + os.environ.get("PATH", "")
    if str(source) not in sys.path:
        sys.path.insert(0, str(source))
    for package_path in local.joinpath("lib").glob("python*/*-packages"):
        package = str(package_path)
        if package not in sys.path:
            sys.path.insert(0, package)
        os.environ["PYTHONPATH"] = package + os.pathsep + os.environ.get("PYTHONPATH", "")

    if not shutil.which("sourcery"):
        raise FileNotFoundError("Sourcery CLI was not found on PATH")

    from refactor import WatermarkInjector

    return WatermarkInjector(
        num_transforms=transforms,
        seed=seed,
        random_rules=True,
        batch=batch,
    )


def python_files(directory: Path) -> list[Path]:
    return sorted(path for path in directory.rglob("*.py") if path.is_file())


def copy_tree(source: Path, destination: Path) -> None:
    shutil.copytree(source, destination)


def relative_py_files(directory: Path) -> dict[str, Path]:
    return {path.relative_to(directory).as_posix(): path for path in python_files(directory)}


def write_jsonl(path: Path, records: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        for record in records:
            stream.write(json.dumps(record, ensure_ascii=False) + "\n")


def compare_files(
    before_dir: Path,
    after_dir: Path,
    report: Path,
    stage: str,
    errors_by_file: dict[str, list[dict[str, Any]]] | None = None,
) -> None:
    before = relative_py_files(before_dir)
    after = relative_py_files(after_dir)
    rows = []
    for relative in sorted(before.keys() | after.keys()):
        before_file, after_file = before.get(relative), after.get(relative)
        if before_file is None or after_file is None:
            rows.append({"file": relative, "stage": stage, "status": "error",
                         "error": "file missing from one side of comparison"})
            continue
        operation_errors = (errors_by_file or {}).get(relative, [])
        if operation_errors:
            rows.append({"file": relative, "stage": stage, "status": "error",
                         "positive": None, "errors": operation_errors})
            continue
        unchanged = before_file.read_bytes() == after_file.read_bytes()
        rows.append({"file": relative, "stage": stage, "status": "ok",
                     "positive": int(unchanged), "unchanged": unchanged})
    write_jsonl(report, rows)


def apply_acw_with_errors(
    injector,
    directory: Path,
    stage: str,
    errors_report: Path,
    all_errors: list[dict[str, Any]],
) -> dict[str, list[dict[str, Any]]]:
    try:
        injector.apply(str(directory))
    except Exception as error:
        injector.operation_errors = [
            {"file": str(path), "scope": "file", "error": f"{type(error).__name__}: {error}"}
            for path in python_files(directory)
        ]
    errors_by_file: dict[str, list[dict[str, Any]]] = {}
    for error in injector.operation_errors:
        row = dict(error)
        raw_path = row.pop("file", None)
        if raw_path:
            try:
                relative = Path(raw_path).resolve().relative_to(directory.resolve()).as_posix()
            except ValueError:
                relative = str(raw_path)
        else:
            relative = "<directory>"
        row.update({"file": relative, "stage": stage})
        errors_by_file.setdefault(relative, []).append(row)
        all_errors.append(row)
    write_jsonl(errors_report, all_errors)
    return errors_by_file


def detect_stage(
    injector,
    stage_dir: Path,
    report: Path,
    stage: str,
    scratch_root: Path,
    errors_report: Path,
    all_errors: list[dict[str, Any]],
    upstream_errors: dict[str, list[dict[str, Any]]] | None = None,
) -> None:
    """Apply ACW once to a full temporary directory and compare per file."""
    with tempfile.TemporaryDirectory(prefix=f"acw-{stage}-", dir=scratch_root) as temporary:
        candidate = Path(temporary) / "candidate"
        copy_tree(stage_dir, candidate)
        errors = apply_acw_with_errors(injector, candidate, stage, errors_report, all_errors)
        for file, file_errors in (upstream_errors or {}).items():
            errors.setdefault(file, []).extend(file_errors)
        compare_files(stage_dir, candidate, report, stage, errors)


def resolve_ruff(value: str | None) -> str:
    if value:
        path = Path(value)
        if path.is_file():
            return str(path)
        found = shutil.which(value)
    else:
        preferred = ACW_ROOT / ".tools/local/bin/ruff"
        found = str(preferred) if preferred.is_file() else shutil.which("ruff")
    if not found:
        raise FileNotFoundError("Ruff was not found; install it or pass --ruff /path/to/ruff")
    return found


def format_directory(ruff: str, condition: str, directory: Path,
                     diagnostics_report: Path) -> dict[str, list[dict[str, Any]]]:
    # The strict file is the experiment's fixed lint rule set, not a profile.
    config = ROOT / "scripts/common/ruff/config/ruff.strict.toml"
    commands = []
    if condition in ("fix", "fix_format"):
        commands.append([ruff, "check", "--config", str(config), "--fix", str(directory)])
    if condition in ("format", "fix_format"):
        commands.append([ruff, "format", "--config", str(config), str(directory)])
    failures: dict[str, list[dict[str, Any]]] = {}
    for command in commands:
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
        output = (result.stdout or "") + "\n" + (result.stderr or "")
        for line in output.splitlines():
            match = re.search(r"error: Failed to parse (.*):(\d+):(\d+): (.+)$", line)
            if match:
                path = Path(match.group(1))
                try:
                    relative = path.resolve().relative_to(directory.resolve()).as_posix()
                except ValueError:
                    relative = path.name
                failures.setdefault(relative, []).append({
                    "file": relative, "stage": f"ruff_{condition}", "status": "error",
                    "line": int(match.group(2)), "column": int(match.group(3)),
                    "error": match.group(4),
                })
        if (result.returncode not in (0, 1) and not failures) or (
                result.returncode == 1 and "check" not in command):
            detail = output.strip() or f"exit code {result.returncode}"
            raise RuntimeError(f"Ruff {condition} failed: {detail[-4000:]}")
    # Capture diagnostics once, before/after fixes according to the requested stage.
    check_command = [ruff, "check", "--config", str(config), "--output-format", "json", str(directory)]
    checked = subprocess.run(check_command, cwd=ROOT, capture_output=True, text=True, check=False)
    try:
        diagnostics = json.loads(checked.stdout or "[]")
    except json.JSONDecodeError:
        diagnostics = []
    write_jsonl(diagnostics_report, [{"condition": condition, "diagnostic": item}
                                     for item in diagnostics])
    return failures


def collect_initial_diagnostics(ruff: str, directories: list[Path], report: Path) -> None:
    """Record the fixable Ruff rules present before any experiment condition."""
    config = ROOT / "scripts/common/ruff/config/ruff.strict.toml"
    command = [ruff, "check", "--config", str(config), "--output-format", "json",
               *(str(directory) for directory in directories)]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
    if result.returncode not in (0, 1):
        detail = (result.stderr or result.stdout or f"exit code {result.returncode}").strip()
        raise RuntimeError(f"Initial Ruff scan failed: {detail[-4000:]}")
    try:
        diagnostics = json.loads(result.stdout or "[]")
    except json.JSONDecodeError as error:
        raise RuntimeError("Initial Ruff scan did not return valid JSON") from error
    write_jsonl(report, diagnostics)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="Directory containing original .py files")
    parser.add_argument("--watermarked-input", type=Path,
                        help="Reuse an existing ACW-watermarked directory; skips re-embedding")
    parser.add_argument("--output", required=True, type=Path, help="New output directory; must not already exist")
    parser.add_argument("--seed", type=int, default=42, help="ACW seed (same default as refactor.py)")
    parser.add_argument("--transforms", type=int, default=46,
                        help="Number of transforms (default selects all rules in ACW's default pool)")
    parser.add_argument("--batch", type=int, default=5,
                        help="ACW's worker count for local rules, matching refactor.py")
    parser.add_argument("--exclude-rule", type=int, action="append", default=[],
                        help="Exclude an ACW transform ID (repeatable), e.g. --exclude-rule 45")
    parser.add_argument("--ruff-condition", choices=("format", "fix", "fix_format"),
                        action="append", dest="ruff_conditions",
                        help="Ruff condition to run (repeatable; default: all three)")
    parser.add_argument("--ruff", help="Optional Ruff executable path")
    args = parser.parse_args()

    source = args.input.resolve()
    output = args.output.resolve()
    if not source.is_dir():
        parser.error(f"--input must be a directory: {source}")
    watermarked_source = args.watermarked_input.resolve() if args.watermarked_input else None
    if watermarked_source and not watermarked_source.is_dir():
        parser.error(f"--watermarked-input must be a directory: {watermarked_source}")
    if watermarked_source and set(relative_py_files(source)) != set(relative_py_files(watermarked_source)):
        parser.error("--input and --watermarked-input must contain the same relative .py files")
    if source == output or source in output.parents:
        parser.error("--output must not be inside --input")
    if output.exists():
        parser.error(f"--output already exists; choose a new directory: {output}")
    if not python_files(source):
        parser.error(f"No .py files found under --input: {source}")
    if args.batch < 1 or args.transforms < 1:
        parser.error("--batch and --transforms must be positive")
    ruff_conditions = list(dict.fromkeys(args.ruff_conditions or ("format", "fix", "fix_format")))

    injector = load_acw_injector(args.batch, args.seed, args.transforms)
    selected_before_exclusion = list(injector.selected_rules)
    injector.selected_rules = [rule for rule in injector.selected_rules if rule not in set(args.exclude_rule)]
    excluded_rules = sorted(set(selected_before_exclusion) - set(injector.selected_rules))
    ruff = resolve_ruff(args.ruff)
    output.mkdir(parents=True)
    try:
        run_info = {
            "engine": "ACW/source/refactor.py:WatermarkInjector",
            "seed": args.seed,
            "requested_transforms": args.transforms,
            "selected_rule_ids_in_order": injector.selected_rules,
            "selected_rule_count": len(injector.selected_rules),
            "excluded_rule_ids": excluded_rules,
            "batch": args.batch,
            "ruff_executable": ruff,
            "ruff_conditions": ruff_conditions,
            "ruff_version": subprocess.run([ruff, "--version"], capture_output=True, text=True,
                                             check=False).stdout.strip(),
            "unsafe_fixes": False,
            "detection": "byte equality before/after one application of the same ACW injector",
            "pipeline_status": "in_progress",
        }
        run_info_path = output / "run_info.json"
        run_info_path.write_text(
            json.dumps(run_info, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        errors_report = output / "errors/acw_errors.jsonl"
        all_errors: list[dict[str, Any]] = []
        all_ruff_errors: list[dict[str, Any]] = []

        original_dir = output / "original"
        watermarked_dir = output / "watermarked"
        copy_tree(source, original_dir)
        copy_tree(original_dir, watermarked_dir)

        # The original ACW injector applies its selected rules to a directory.
        embedding_errors = {}
        if watermarked_source:
            shutil.rmtree(watermarked_dir)
            copy_tree(watermarked_source, watermarked_dir)
            run_info["watermarked_input_reused"] = str(watermarked_source)
            detect_stage(injector, original_dir,
                         output / "detections/original.jsonl", "original", output,
                         errors_report, all_errors)
        else:
            embedding_errors = apply_acw_with_errors(
                injector, watermarked_dir, "embedding", errors_report, all_errors
            )
            compare_files(original_dir, watermarked_dir,
                          output / "detections/original.jsonl", "original", embedding_errors)

        collect_initial_diagnostics(
            ruff, [original_dir, watermarked_dir],
            output / "ruff_diagnostics/initial_findings.jsonl",
        )

        # A watermark is detected when one further application of the same ACW
        # injector leaves the code unchanged.
        detect_stage(injector, watermarked_dir,
                     output / "detections/watermarked.jsonl", "watermarked", output,
                     errors_report, all_errors)

        for condition in ruff_conditions:
            for label, source_dir in (("original", original_dir), ("watermarked", watermarked_dir)):
                variant = output / "ruff" / condition / label
                copy_tree(source_dir, variant)
                try:
                    ruff_errors_by_file = format_directory(
                        ruff, condition, variant,
                        output / f"ruff_diagnostics/{condition}_{label}.jsonl",
                    )
                except Exception as error:
                    all_ruff_errors.append({"stage": f"ruff_{condition}_{label}", "status": "error",
                                            "error": f"{type(error).__name__}: {error}"})
                    write_jsonl(output / "errors/ruff_errors.jsonl", all_ruff_errors)
                    raise
                for file_errors in ruff_errors_by_file.values():
                    all_ruff_errors.extend(file_errors)
                write_jsonl(output / "errors/ruff_errors.jsonl", all_ruff_errors)
                detect_stage(injector, variant,
                             output / f"detections/{condition}_{label}.jsonl",
                             f"{condition}_{label}", output, errors_report, all_errors,
                             ruff_errors_by_file)
        run_info["pipeline_status"] = "complete"
        run_info_path.write_text(
            json.dumps(run_info, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    except Exception:
        run_info["pipeline_status"] = "error"
        run_info_path.write_text(
            json.dumps(run_info, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        print(f"Pipeline stopped; inspect partial outputs under {output}", file=sys.stderr)
        raise

    print(f"ACW pipeline complete. Outputs: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
