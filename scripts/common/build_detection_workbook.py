#!/usr/bin/env python3
"""Build the SEW/ACW detection workbook from JSONL reports."""

import html
import io
import json
import re
import tokenize
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODELS = ("llama", "qwen")
VARIANTS = ("original", "watermarked", "ruff_default", "ruff_strict")
HEADERS = ("model", "plik", "linie rozwiązania", "problem_id", "kod oryginalny", "zwatermarkowany", "Ruff normalny", "Ruff strict")
MAIN_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def read_report(path, model, count):
    if not path.exists():
        raise FileNotFoundError(f"Brak raportu detekcji: {path}")
    rows = {}
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        row = json.loads(line)
        sample_path = row.get("input") or row.get("file", "")
        match = re.search(r"(?:^|/)(llama|qwen)_(\d+)\.py$", sample_path)
        if not match:
            raise ValueError(f"{path}:{line_no}: nieprawidłowa nazwa pliku")
        if match.group(1) != model:
            continue
        sample = int(match.group(2))
        if sample in rows:
            raise ValueError(f"{path}:{line_no}: powtórzona próbka {model}_{sample}")
        rows[sample] = row
    if set(rows) != set(range(1, count + 1)):
        raise ValueError(f"{path}: oczekiwano {count} różnych próbek")
    return rows


def detection(row):
    if row.get("status", "ok") != "ok":
        return "error"
    verdict = row.get("verdict")
    if verdict == "Watermark detected":
        return 1
    if verdict == "No watermark evidence":
        return 0
    if verdict == "Insufficient evidence":
        return -1
    if verdict:
        return "error"
    positive = row.get("positive")
    return 1 if positive == 1 else 0 if positive == 0 else "error"


def solution_lines(path):
    """Count physical solution lines, excluding comment-only lines.

    Blank lines are retained because ACW and SEW watermark rules alter them.
    """
    source = path.read_text(encoding="utf-8")
    lines = source.splitlines()
    comment_only = set()
    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        if token.type == tokenize.COMMENT:
            line_no, column_no = token.start
            if not lines[line_no - 1][:column_no].strip():
                comment_only.add(line_no)
    return sum(line_no not in comment_only for line_no in range(1, len(lines) + 1))


def cell(ref, value):
    if isinstance(value, int):
        return f'<c r="{ref}"><v>{value}</v></c>'
    return f'<c r="{ref}" t="inlineStr"><is><t>{html.escape(str(value))}</t></is></c>'


def column(number):
    return chr(64 + number)


def worksheet_xml(records):
    last = len(records) + 1
    rows = ['<row r="1">' + "".join(cell(f"{column(i)}1", header) for i, header in enumerate(HEADERS, 1)) + cell("I1", "-1 = za mało danych") + "</row>"]
    for row_no, record in enumerate(records, 2):
        rows.append(f'<row r="{row_no}">')
        rows.extend(cell(f"{column(i)}{row_no}", value) for i, value in enumerate(record, 1))
        rows.append("</row>")
    widths = (12, 18, 19, 14, 23, 23, 20, 20, 28)
    cols = "".join(f'<col min="{i}" max="{i}" width="{w}" customWidth="1"/>' for i, w in enumerate(widths, 1))
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<worksheet xmlns="{MAIN_NS}"><dimension ref="A1:I{last}"/><sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><cols>{cols}</cols><sheetData>{''.join(rows)}</sheetData><autoFilter ref="A1:H{last}"/></worksheet>'''


def save_xlsx(path, sheets):
    types = ['<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
             '<Default Extension="xml" ContentType="application/xml"/>',
             '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>']
    types += [f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' for i in range(1, len(sheets) + 1)]
    workbook_sheets = "".join(f'<sheet name="{name}" sheetId="{i}" r:id="rId{i}"/>' for i, name in enumerate(sheets, 1))
    relationships = "".join(f'<Relationship Id="rId{i}" Type="{REL_NS}/worksheet" Target="worksheets/sheet{i}.xml"/>' for i in range(1, len(sheets) + 1))
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as xlsx:
        xlsx.writestr("[Content_Types].xml", '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">' + "".join(types) + "</Types>")
        xlsx.writestr("_rels/.rels", f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="{REL_NS}/officeDocument" Target="xl/workbook.xml"/></Relationships>')
        xlsx.writestr("xl/workbook.xml", f'<workbook xmlns="{MAIN_NS}" xmlns:r="{REL_NS}"><sheets>{workbook_sheets}</sheets></workbook>')
        xlsx.writestr("xl/_rels/workbook.xml.rels", f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{relationships}</Relationships>')
        for i, (name, records) in enumerate(sheets.items(), 1):
            xlsx.writestr(f"xl/worksheets/sheet{i}.xml", worksheet_xml(records))


def main():
    sheets = {method.upper(): [] for method in ("sew", "acw")}
    for model in MODELS:
        generations = [json.loads(line) for line in (ROOT / f"results/apps500/raw/{model}/metadata/generations.jsonl").read_text().splitlines() if line.strip()]
        counts = [solution_lines(ROOT / f"results/apps500/raw/{model}/{model}_{i}.py") for i in range(1, len(generations) + 1)]
        for method in ("sew", "acw"):
            if method == "acw":
                base = ROOT / "results/apps500/detections"
                paths = {
                    "original": base / "raw/acw/with_rule45.jsonl",
                    "watermarked": base / "watermarked/acw/with_rule45.jsonl",
                    "ruff_default": base / "ruff/default/acw_with_rule45.jsonl",
                    "ruff_strict": base / "ruff/strict/acw_with_rule45.jsonl",
                }
            else:
                paths = {
                    "original": ROOT / f"results/apps500/detections/raw/sew/{model}_generated.jsonl",
                    "watermarked": ROOT / f"results/apps500/detections/watermarked/sew/{model}.jsonl",
                    "ruff_default": ROOT / f"results/apps500/detections/ruff/default/sew/{model}.jsonl",
                    "ruff_strict": ROOT / f"results/apps500/detections/ruff/strict/sew/{model}.jsonl",
                }
            reports = {key: read_report(path, model, len(generations)) for key, path in paths.items()}
            for sample, generation in enumerate(generations, 1):
                sheets[method.upper()].append((
                    model, f"{model}_{sample}", counts[sample - 1], generation["problem_id"],
                    *(detection(reports[key][sample]) for key in VARIANTS),
                ))
    output = ROOT / "results/apps500/reports/watermark_detection.xlsx"
    save_xlsx(output, sheets)
    print(f"Created {output}")


if __name__ == "__main__":
    main()
