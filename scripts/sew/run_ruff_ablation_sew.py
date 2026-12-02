#!/usr/bin/env python3
"""Ablacja Ruff `check --fix` dla SEW na apps500 (odpowiednik scripts/acw/run_ruff_ablation.py).

Dla kazdej grupy (rodziny) lub pojedynczej reguly:
  1. kopiuje pliki oznakowane przez SEW (llama + qwen, razem 3000),
  2. uruchamia na kopii tylko ta regule: ruff check --isolated --select X --fixable X --fix-only,
  3. uruchamia detekcje SEW (ten sam klucz co w eksperymencie),
  4. porownuje plik po pliku z detekcja bazowa na plikach oznakowanych.

Kandydaci to reguly z BEZPIECZNA poprawka, ktore faktycznie wystepuja w plikach oznakowanych
(skan `ruff check --select ALL`). Wyniki: results/apps500/ablation/ruff_fix_sew/.

Przyklady (z korzenia repo):
  python3 scripts/sew/run_ruff_ablation_sew.py --level groups
  python3 scripts/sew/run_ruff_ablation_sew.py --level rules --families SIM RET PLR UP
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "SEW"))
sys.path.insert(0, str(ROOT / "scripts/common"))
from operation_utils import setup_sew  # noqa: E402

APPS500 = ROOT / "results/apps500"
MODELS = ("llama", "qwen")
PREFIXES = ("ICN", "PERF", "PLR", "PLW", "RET", "RUF", "SIM", "UP", "EM", "PIE", "FURB", "COM")


def family(code: str) -> str:
    for prefix in PREFIXES:
        if code.startswith(prefix):
            return prefix
    if code.startswith("C4"):
        return "C4"
    return code[0]


def verdict_positive(row: dict) -> int | None:
    return int(row["verdict"] == "Watermark detected") if row.get("status", "ok") == "ok" and "verdict" in row else None


def detect_dir(sew, directory: Path, key: bytes) -> dict[str, int | None]:
    out = {}
    for path in sorted(directory.rglob("*.py")):
        rel = path.relative_to(directory).as_posix()
        try:
            out[rel] = verdict_positive(sew.detect(path.read_text(encoding="utf-8"), "python", key))
        except Exception:  # noqa: BLE001 - blad = brak wyniku
            out[rel] = None
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--level", choices=("groups", "rules"), default="groups")
    parser.add_argument("--families", nargs="*", help="Ogranicz poziom 'rules' do tych rodzin")
    parser.add_argument("--ruff", type=Path, default=ROOT / "ACW/.tools/local/bin/ruff")
    parser.add_argument("--output", type=Path, default=APPS500 / "ablation/ruff_fix_sew")
    args = parser.parse_args()

    sew = setup_sew()
    key = sew.EXPERIMENT_KEY
    out_root = args.output
    base = out_root / "baseline_watermarked"
    if not base.exists():
        for model in MODELS:
            shutil.copytree(APPS500 / f"watermarked/sew/{model}", base / model)

    # baza: detekcja bazowa liczona od nowa na tej samej kopii (spojnosc kluczy i klucza)
    baseline = detect_dir(sew, base, key)
    print(f"baza: {sum(v == 1 for v in baseline.values())}/{len(baseline)} wykrytych", flush=True)

    findings = out_root / "initial_findings_all.json"
    if not findings.exists():
        res = subprocess.run([str(args.ruff), "check", "--isolated", "--select", "ALL", "--no-cache",
                              "--output-format", "json", str(base)], capture_output=True, text=True, cwd=ROOT)
        if res.returncode not in (0, 1):
            raise RuntimeError(res.stderr[-2000:])
        findings.write_text(res.stdout, encoding="utf-8")
    by_family: dict[str, set[str]] = {}
    for row in json.loads(findings.read_text(encoding="utf-8")):
        fix, code = row.get("fix"), row.get("code")
        if code and fix and fix.get("applicability") == "safe":
            by_family.setdefault(family(code), set()).add(code)
    if args.level == "groups":
        candidates = {f: sorted(c) for f, c in by_family.items()}
    else:
        candidates = {c: [c] for f, cs in by_family.items() if not args.families or f in args.families for c in cs}

    rows = []
    for key_name, codes in sorted(candidates.items()):
        work = out_root / args.level / key_name / "watermarked"
        if work.exists():
            shutil.rmtree(work)
        shutil.copytree(base, work)
        select = ",".join(codes)
        res = subprocess.run([str(args.ruff), "check", "--isolated", "--no-cache", "--select", select,
                              "--fixable", select, "--fix-only", str(work)],
                             capture_output=True, text=True, cwd=ROOT)
        if res.returncode not in (0, 1):
            raise RuntimeError(f"Ruff {key_name}: {res.stderr[-2000:]}")
        changed = [rel for rel in baseline if (work / rel).read_bytes() != (base / rel).read_bytes()]
        if changed:
            after = detect_dir(sew, work, key)
        else:
            after = dict(baseline)
        det_changed = [r for r in changed if baseline[r] == 1]
        lost = sum(baseline[r] == 1 and after.get(r) != 1 for r in baseline)
        gained = sum(baseline[r] != 1 and after.get(r) == 1 for r in baseline)
        row = {"level": args.level, "candidate": key_name, "rules": codes, "changed_files": len(changed),
               "corpus_files": len(baseline), "changed_previously_detected": len(det_changed),
               "detection_losses": lost, "detection_gains": gained,
               "reach": len(changed) / len(baseline),
               "harm_fraction": lost / len(det_changed) if det_changed else 0.0}
        rows.append(row)
        (work.parent / "sew_detections.json").write_text(json.dumps(after), encoding="utf-8")
        print(f"{key_name}: zmienione {len(changed)}, utracone {lost}, zyskane {gained}", flush=True)

    rows.sort(key=lambda r: -r["detection_losses"])
    summary = out_root / f"summary_{args.level}.jsonl"
    summary.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    print(f"Podsumowanie: {summary}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())