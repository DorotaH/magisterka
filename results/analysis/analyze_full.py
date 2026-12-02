#!/usr/bin/env python3
"""Pelna analiza statystyczna eksperymentu ACW / SEW (apps500 + apps_human).

Uruchomienie z korzenia repozytorium:

    python3 scripts/common/analysis/analyze_full.py            # tabele + raport
    python3 scripts/common/analysis/analyze_full.py --compile-check   # + test skladni kodu

Wymaga numpy. Zapisuje CSV oraz report.md w results/analysis/full/.

Definicje
---------
* wykrycie  : ACW -> positive == 1 ; SEW -> werdykt "Watermark detected".
* "za malo dowodow" (SEW, -1) i bledy traktowane sa jako brak wykrycia w mianowniku
  "wszystkie pliki"; dodatkowo raportowana jest wykrywalnosc wsrod rozstrzygnietych.
* FP  = wykrycie na kodzie oryginalnym; TPR = wykrycie na kodzie oznakowanym.
* Przedzialy ufnosci: Wilson (proste proporcje) oraz cluster bootstrap po problem_id
  (pliki tego samego zadania nie sa niezalezne).
* Testy par: dokladny McNemar (dwustronny) + korekta Holma w obrebie rodziny testow.
"""

from __future__ import annotations

import argparse
import ast
import warnings
import csv
import hashlib
import io
import json
import math
import re
import tokenize
from collections import Counter, defaultdict
from decimal import Decimal, localcontext
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
RES = ROOT / "results"
A5 = RES / "apps500"
HU = RES / "apps_human"
BANDS = ((1, 10, "1-10"), (11, 25, "11-25"), (26, 50, "26-50"), (51, 100, "51-100"), (101, 10**9, "101+"))
PREVALENCE = (0.01, 0.10, 0.50)
Z = 1.959963984540054

# --------------------------------------------------------------------------- IO


def read_jsonl(path):
    return [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]


def outcome(row, sew):
    """1 wykryty, 0 niewykryty, -1 za malo dowodow (SEW), 'error'."""
    if sew:
        v = row.get("verdict")
        if row.get("status", "ok") != "ok" or v is None:
            return "error"
        return 1 if v == "Watermark detected" else (-1 if v == "Insufficient evidence" else 0)
    if row.get("status", "ok") != "ok":
        return "error"
    p = row.get("positive")
    return p if p in (0, 1) else "error"


def load_outcomes(paths, sew):
    """Zwraca {basename: wynik}. paths: sciezka lub lista sciezek (polaczone)."""
    if paths is None:
        return None
    paths = paths if isinstance(paths, list) else [paths]
    out = {}
    for p in paths:
        if not Path(p).exists():
            return None
        for r in read_jsonl(p):
            key = Path(r.get("input") or r.get("file")).name
            out[key] = outcome(r, sew)
    return out


def line_count(path):
    """Linie bez komentarzy-w-calej-linii; puste linie liczone (jak w analyze_results.py)."""
    try:
        src = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    lines = src.splitlines()
    skip = set()
    try:
        for t in tokenize.generate_tokens(io.StringIO(src).readline):
            if t.type == tokenize.COMMENT and not lines[t.start[0] - 1][: t.start[1]].strip():
                skip.add(t.start[0])
    except (IndentationError, tokenize.TokenError, SyntaxError):
        pass
    return sum(i not in skip for i in range(1, len(lines) + 1))


def write_csv(out_dir, name, rows):
    path = out_dir / name
    fields = []
    for r in rows:
        for k in r:
            if k not in fields:
                fields.append(k)
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    return path


# ------------------------------------------------------------------ statystyka


def wilson(k, n):
    if not n:
        return None, None
    p = k / n
    d = 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return c - h, c + h


def mcnemar_exact(b, c):
    """Dwustronny dokladny test McNemara; b,c = liczby par niezgodnych. Zwraca float."""
    n = b + c
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, k) for k in range(min(b, c) + 1))
    with localcontext() as ctx:
        ctx.prec = 60
        return float(min(Decimal(1), Decimal(2 * tail) / (Decimal(2) ** n)))


def holm(pvalues):
    """Korekta Holma-Bonferroniego; zwraca liste skorygowanych p w oryginalnej kolejnosci."""
    m = len(pvalues)
    order = sorted(range(m), key=lambda i: pvalues[i])
    adj = [0.0] * m
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * pvalues[i]))
        adj[i] = running
    return adj


class Boot:
    """Cluster bootstrap po problem_id. Rejestrujemy wektory na klaster, potem losujemy klastry."""

    def __init__(self, clusters, reps, seed):
        self.ids = sorted(set(clusters))
        self.index = {c: i for i, c in enumerate(self.ids)}
        rng = np.random.default_rng(seed)
        self.idx = rng.integers(0, len(self.ids), size=(reps, len(self.ids)))
        self.reps = reps

    def vec(self, keys, values, clusters):
        """Sumy values po klastrach (wektor dlugosci K)."""
        v = np.zeros(len(self.ids))
        for k, val in zip(keys, values):
            v[self.index[clusters[k]]] += val
        return v

    def sums(self, vec):
        return vec[self.idx].sum(axis=1)

    @staticmethod
    def ci(samples):
        s = samples[np.isfinite(samples)]
        if not len(s):
            return None, None
        return float(np.percentile(s, 2.5)), float(np.percentile(s, 97.5))


def ratio_ci(boot, num, den):
    with np.errstate(divide="ignore", invalid="ignore"):
        return Boot.ci(boot.sums(num) / boot.sums(den))


# ----------------------------------------------------------------- konfiguracje


def configs():
    d = "detections"
    return [
        dict(name="apps500: ACW z regula 45", ds="apps500", method="ACW", variant="z 45", sew=False,
             raw=A5 / d / "raw/acw/with_rule45.jsonl", wm=A5 / d / "watermarked/acw/with_rule45.jsonl",
             fraw=A5 / d / "ruff/format/acw_with_rule45/raw.jsonl",
             fwm=A5 / d / "ruff/format/acw_with_rule45/watermarked.jsonl"),
        dict(name="apps500: ACW bez reguly 45", ds="apps500", method="ACW", variant="bez 45", sew=False,
             raw=A5 / d / "raw/acw/without_rule45.jsonl", wm=A5 / d / "watermarked/acw/without_rule45.jsonl",
             fraw=A5 / d / "ruff/format/acw_without_rule45/raw.jsonl",
             fwm=A5 / d / "ruff/format/acw_without_rule45/watermarked.jsonl"),
        dict(name="apps500: SEW (Llama+Qwen)", ds="apps500", method="SEW", variant="Llama+Qwen", sew=True,
             raw=[A5 / d / f"raw/sew/{m}_generated.jsonl" for m in ("llama", "qwen")],
             wm=[A5 / d / f"watermarked/sew/{m}.jsonl" for m in ("llama", "qwen")],
             fraw=[A5 / d / f"ruff/format/sew/raw/{m}.jsonl" for m in ("llama", "qwen")],
             fwm=[A5 / d / f"ruff/format/sew/{m}.jsonl" for m in ("llama", "qwen")]),
        dict(name="apps_human: ACW bez reguly 45", ds="human", method="ACW", variant="bez 45", sew=False,
             raw=HU / d / "raw/acw/without_rule45.jsonl", wm=HU / d / "watermarked/acw/without_rule45.jsonl",
             fraw=None, fwm=HU / d / "ruff/format/acw_without_rule45.jsonl"),
        dict(name="apps_human: SEW", ds="human", method="SEW", variant="-", sew=True,
             raw=HU / d / "raw/sew.jsonl", wm=HU / d / "watermarked/sew.jsonl",
             fraw=HU / d / "ruff/format/sew/raw.jsonl", fwm=HU / d / "ruff/format/sew/watermarked.jsonl"),
    ]


def sample_info():
    """Mapowanie nazwa_pliku -> (problem_id, sciezka_raw) dla obu zbiorow."""
    info = {"apps500": {}, "human": {}}
    for model in ("llama", "qwen"):
        gens = read_jsonl(A5 / f"raw/{model}/metadata/generations.jsonl")
        for i, g in enumerate(gens, 1):
            info["apps500"][f"{model}_{i}.py"] = (g["problem_id"], A5 / f"raw/{model}/{model}_{i}.py")
    for r in read_jsonl(HU / "raw/manifest.jsonl"):
        name = Path(r["file"]).name
        info["human"][name] = (r["problem_id"], HU / "raw" / r["file"])
    return info


def content_hash(path):
    try:
        text = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    norm = "\n".join(l.rstrip() for l in text.replace("\r\n", "\n").split("\n")).strip()
    return hashlib.sha1(norm.encode("utf-8")).hexdigest()


# --------------------------------------------------------------------- analiza


def analyze(args, out_dir):
    info = sample_info()
    stats = {"detection": [], "format": [], "yj": [], "bands": [], "compare": [], "dups": []}
    data = {}  # (config_name, subset) -> dict stage -> {key: outcome}
    unique_keys = {}
    for ds in info:
        seen, keep = set(), set()
        for name in sorted(info[ds]):
            h = content_hash(info[ds][name][1])
            if h is None or h not in seen:
                keep.add(name)
            seen.add(h)
        unique_keys[ds] = keep
        stats["dups"].append({"dataset": ds, "files": len(info[ds]), "unique_content": len(keep),
                              "duplicates": len(info[ds]) - len(keep)})

    boots = {}
    cfgs = configs()
    for cfg in cfgs:
        stages = {s: load_outcomes(cfg[s], cfg["sew"]) for s in ("raw", "wm", "fraw", "fwm")}
        for subset in ("wszystkie", "unikalne"):
            keys_all = set(stages["wm"])
            if subset == "unikalne":
                keys_all &= unique_keys[cfg["ds"]]
            keys = sorted(keys_all)
            clusters = {k: info[cfg["ds"]][k][0] for k in keys}
            bkey = (cfg["ds"], subset)
            if bkey not in boots:
                boots[bkey] = Boot(clusters.values(), args.bootstrap, args.seed)
            boot = boots[bkey]
            st = {s: ({k: v[k] for k in keys if k in v} if v is not None else None) for s, v in stages.items()}
            data[cfg["name"], subset] = dict(cfg=cfg, st=st, keys=keys, clusters=clusters, boot=boot)

    # ---- 1) liczności i wskaźniki
    labels = {"raw": "oryginal", "wm": "oznakowany", "fraw": "oryginal + ruff format", "fwm": "oznakowany + ruff format"}
    for (name, subset), d in data.items():
        cfg, boot, keys, clusters = d["cfg"], d["boot"], d["keys"], d["clusters"]
        for s, lab in labels.items():
            o = d["st"][s]
            row = {"konfiguracja": name, "podzbior": subset, "stan": lab,
                   "typ": "FP" if s in ("raw", "fraw") else "TPR"}
            if not o:
                row["uwaga"] = "brak danych"
                stats["detection"].append(row)
                continue
            ks = [k for k in keys if k in o]
            c = Counter(o[k] for k in ks)
            n, k1 = len(ks), c[1]
            conc = c[0] + c[1]
            lo, hi = wilson(k1, n)
            num = boot.vec(ks, [o[k] == 1 for k in ks], clusters)
            den = boot.vec(ks, [1] * len(ks), clusters)
            blo, bhi = ratio_ci(boot, num, den)
            clo, chi = wilson(k1, conc)
            row.update({"n": n, "wykryte": k1, "niewykryte": c[0], "za_malo_dowodow": c[-1], "bledy": c["error"],
                        "odsetek_wszystkie": k1 / n, "wilson_low": lo, "wilson_high": hi,
                        "cluster_boot_low": blo, "cluster_boot_high": bhi,
                        "rozstrzygniete_n": conc,
                        "odsetek_rozstrzygniete": k1 / conc if conc else None,
                        "wilson_rozstr_low": clo, "wilson_rozstr_high": chi})
            stats["detection"].append(row)

    # ---- 2) wplyw ruff format (pary), Youden, PPV
    fam = []
    for (name, subset), d in data.items():
        cfg, boot, keys, clusters, st = d["cfg"], d["boot"], d["keys"], d["clusters"], d["st"]
        wm, fwm, raw, fraw = st["wm"], st["fwm"], st["raw"], st["fraw"]
        n = len(keys)
        one = lambda o, ks: [1.0 if o[k] == 1 else 0.0 for k in ks]
        den_all = boot.vec(keys, [1] * n, clusters)
        row = {"konfiguracja": name, "podzbior": subset}
        if wm and fwm:
            ks = [k for k in keys if k in fwm]
            lost = sum(wm[k] == 1 and fwm[k] != 1 for k in ks)
            gain = sum(wm[k] != 1 and fwm[k] == 1 for k in ks)
            before = sum(wm[k] == 1 for k in ks)
            vl = boot.vec(ks, [wm[k] == 1 and fwm[k] != 1 for k in ks], clusters)
            vg = boot.vec(ks, [wm[k] != 1 and fwm[k] == 1 for k in ks], clusters)
            vb = boot.vec(ks, [wm[k] == 1 for k in ks], clusters)
            vden = boot.vec(ks, [1] * len(ks), clusters)
            dlo, dhi = Boot.ci((boot.sums(vg) - boot.sums(vl)) / boot.sums(vden))
            llo, lhi = ratio_ci(boot, vl, vb)
            row.update({"TPR_przed": before / len(ks), "wykryte_przed": before, "utracone": lost, "zyskane": gain,
                        "wykryte_po": before - lost + gain,
                        "strata_wzgledna": lost / before if before else None,
                        "strata_wzgledna_low": llo, "strata_wzgledna_high": lhi,
                        "zmiana_TPR_pp": 100 * (gain - lost) / len(ks),
                        "zmiana_TPR_low_pp": 100 * dlo, "zmiana_TPR_high_pp": 100 * dhi,
                        "mcnemar_p": mcnemar_exact(gain, lost)})
            if cfg["sew"]:
                row["utracone_do_za_malo_dowodow"] = sum(wm[k] == 1 and fwm[k] == -1 for k in ks)
                row["utracone_do_brak_znaku"] = sum(wm[k] == 1 and fwm[k] == 0 for k in ks)
            fam.append(row)
        if raw and fraw:
            ks = [k for k in keys if k in fraw]
            up = sum(raw[k] != 1 and fraw[k] == 1 for k in ks)
            down = sum(raw[k] == 1 and fraw[k] != 1 for k in ks)
            vu = boot.vec(ks, [raw[k] != 1 and fraw[k] == 1 for k in ks], clusters)
            vd = boot.vec(ks, [raw[k] == 1 and fraw[k] != 1 for k in ks], clusters)
            vden = boot.vec(ks, [1] * len(ks), clusters)
            flo, fhi = Boot.ci((boot.sums(vu) - boot.sums(vd)) / boot.sums(vden))
            row.update({"FP_przed": sum(raw[k] == 1 for k in ks) / len(ks),
                        "FP_po": sum(fraw[k] == 1 for k in ks) / len(ks),
                        "FP_nowe": up, "FP_zniknelo": down,
                        "zmiana_FP_pp": 100 * (up - down) / len(ks),
                        "zmiana_FP_low_pp": 100 * flo, "zmiana_FP_high_pp": 100 * fhi,
                        "mcnemar_FP_p": mcnemar_exact(up, down)})
        stats["format"].append(row)

        # Youden i PPV (TPR i FP na tych samych plikach, wiec bootstrap wspolny)
        if wm and raw:
            for stage, tprs, fps in (("bez formatu", wm, raw), ("po ruff format", fwm, fraw)):
                if not tprs or not fps:
                    continue
                ks = [k for k in keys if k in tprs and k in fps]
                if not ks:
                    continue
                tn = boot.vec(ks, [tprs[k] == 1 for k in ks], clusters)
                fn = boot.vec(ks, [fps[k] == 1 for k in ks], clusters)
                dn = boot.vec(ks, [1] * len(ks), clusters)
                tpr_b = boot.sums(tn) / boot.sums(dn)
                fp_b = boot.sums(fn) / boot.sums(dn)
                tpr, fp = tn.sum() / dn.sum(), fn.sum() / dn.sum()
                jlo, jhi = Boot.ci(tpr_b - fp_b)
                r = {"konfiguracja": name, "podzbior": subset, "stan": stage, "TPR": tpr, "FP": fp,
                     "Youden_J": tpr - fp, "J_low": jlo, "J_high": jhi}
                for pi in PREVALENCE:
                    f = lambda t, p: t * pi / (t * pi + p * (1 - pi)) if (t * pi + p * (1 - pi)) else float("nan")
                    lo, hi = Boot.ci(np.array([f(t, p) for t, p in zip(tpr_b, fp_b)]))
                    r[f"PPV_{int(pi * 100)}pct"] = f(tpr, fp)
                    r[f"PPV_{int(pi * 100)}pct_low"], r[f"PPV_{int(pi * 100)}pct_high"] = lo, hi
                stats["yj"].append(r)

        # pasma dlugosci (opis; nie test przyczynowy)
        for s, lab in labels.items():
            o = st[s]
            if not o:
                continue
            bands = {b: Counter() for _, _, b in BANDS}
            for k in keys:
                if k not in o:
                    continue
                lc = line_count(info[cfg["ds"]][k][1])
                if lc is None:
                    continue
                b = next(lbl for lo, hi, lbl in BANDS if lo <= lc <= hi)
                bands[b][o[k]] += 1
            for _, _, b in BANDS:
                c = bands[b]
                n_b = sum(c.values())
                conc = c[0] + c[1]
                stats["bands"].append({"konfiguracja": name, "podzbior": subset, "stan": lab, "pasmo_linii": b,
                                       "n": n_b, "wykryte": c[1], "za_malo_dowodow": c[-1],
                                       "odsetek_wszystkie": c[1] / n_b if n_b else None,
                                       "odsetek_rozstrzygniete": c[1] / conc if conc else None,
                                       "udzial_za_malo_dowodow": c[-1] / n_b if n_b else None})

    adj = holm([r["mcnemar_p"] for r in fam])
    for r, a in zip(fam, adj):
        r["mcnemar_p_holm"] = a
    fp_rows = [r for r in stats["format"] if "mcnemar_FP_p" in r]
    for r, a in zip(fp_rows, holm([r["mcnemar_FP_p"] for r in fp_rows])):
        r["mcnemar_FP_p_holm"] = a

    # ---- 3) porownania miedzy metodami / wariantami / zbiorami
    def paired_compare(label, ds, left, right, stage, left_name, right_name, subset="wszystkie"):
        dl, dr = data[left, subset], data[right, subset]
        ol, orr = dl["st"][stage], dr["st"][stage]
        if not ol or not orr:
            return None
        ks = [k for k in dl["keys"] if k in orr and k in ol]
        b = sum(ol[k] != 1 and orr[k] == 1 for k in ks)
        c = sum(ol[k] == 1 and orr[k] != 1 for k in ks)
        boot, clusters = dl["boot"], dl["clusters"]
        vb = boot.vec(ks, [ol[k] != 1 and orr[k] == 1 for k in ks], clusters)
        vc = boot.vec(ks, [ol[k] == 1 and orr[k] != 1 for k in ks], clusters)
        vd = boot.vec(ks, [1] * len(ks), clusters)
        lo, hi = Boot.ci((boot.sums(vb) - boot.sums(vc)) / boot.sums(vd))
        return {"porownanie": label, "zbior": ds, "stan": {"raw": "oryginal (FP)", "wm": "oznakowany (TPR)",
                "fraw": "oryginal+format (FP)", "fwm": "oznakowany+format (TPR)"}[stage],
                "lewa": left_name, "prawa": right_name, "n": len(ks),
                "lewa_wykryte": sum(ol[k] == 1 for k in ks), "prawa_wykryte": sum(orr[k] == 1 for k in ks),
                "tylko_prawa": b, "tylko_lewa": c,
                "roznica_pp_prawa_minus_lewa": 100 * (b - c) / len(ks),
                "cluster_boot_low_pp": 100 * lo, "cluster_boot_high_pp": 100 * hi,
                "mcnemar_p": mcnemar_exact(b, c)}

    A45, AN45, SEW5 = "apps500: ACW z regula 45", "apps500: ACW bez reguly 45", "apps500: SEW (Llama+Qwen)"
    HA, HS = "apps_human: ACW bez reguly 45", "apps_human: SEW"
    comp = []
    for stage in ("raw", "wm", "fraw", "fwm"):
        comp.append(paired_compare("ACW z 45 vs ACW bez 45", "apps500", A45, AN45, stage, "ACW z 45", "ACW bez 45"))
        comp.append(paired_compare("ACW z 45 vs SEW", "apps500", A45, SEW5, stage, "ACW z 45", "SEW"))
        comp.append(paired_compare("ACW bez 45 vs SEW", "apps500", AN45, SEW5, stage, "ACW bez 45", "SEW"))
        comp.append(paired_compare("ACW bez 45 vs SEW", "apps_human", HA, HS, stage, "ACW bez 45", "SEW"))
    comp = [c for c in comp if c]
    for r, a in zip(comp, holm([r["mcnemar_p"] for r in comp])):
        r["mcnemar_p_holm"] = a
    stats["compare"].extend(comp)

    # AI vs czlowiek (niezalezne zbiory): roznica wskaznikow, bootstrap niezalezny
    cross = []
    for (a, b, method) in ((AN45, HA, "ACW bez 45"), (SEW5, HS, "SEW")):
        da, db = data[a, "wszystkie"], data[b, "wszystkie"]
        for stage, lab in (("raw", "FP oryginal"), ("wm", "TPR oznakowany"), ("fwm", "TPR po formacie")):
            oa, ob = da["st"][stage], db["st"][stage]
            if not oa or not ob:
                continue
            res = []
            for (o, d) in ((oa, da), (ob, db)):
                ks = list(d["keys"])
                num = d["boot"].vec(ks, [o.get(k) == 1 for k in ks], d["clusters"])
                den = d["boot"].vec(ks, [1] * len(ks), d["clusters"])
                res.append((num, den, d["boot"]))
            ra = res[0][2].sums(res[0][0]) / res[0][2].sums(res[0][1])
            rb = res[1][2].sums(res[1][0]) / res[1][2].sums(res[1][1])
            pa = res[0][0].sum() / res[0][1].sum()
            pb = res[1][0].sum() / res[1][1].sum()
            lo, hi = Boot.ci(rb - ra)  # niezalezne replikacje w indeksie
            cross.append({"porownanie": f"AI (apps500) vs czlowiek, {method}", "miara": lab,
                          "AI": pa, "czlowiek": pb, "roznica_pp_czlowiek_minus_AI": 100 * (pb - pa),
                          "cluster_boot_low_pp": 100 * lo, "cluster_boot_high_pp": 100 * hi,
                          "uwaga": "zbiory roznia sie dlugoscia i stylem kodu; patrz length_bands.csv"})
    stats["cross"] = cross

    # ---- 4) ablacja
    stats["ablation_rules"] = ablation("rules", boots, info)
    stats["ablation_groups"] = ablation("groups", boots, info)
    stats["sim300"] = sim300_control(info)

    # ---- 5) kompilacja
    if args.compile_check:
        stats["compile"] = compile_check()
    return stats


def ablation(level, boots, info):
    base_path = A5 / "detections/watermarked/acw/with_rule45.jsonl"
    base = load_outcomes(base_path, False)
    summary = read_jsonl(A5 / f"ablation/ruff_fix/summary_{level}.jsonl")
    clusters = {k: info["apps500"][k][0] for k in base}
    boot = boots[("apps500", "wszystkie")]
    keys = sorted(base)
    det = sum(base[k] == 1 for k in keys)
    rows = []
    for s in summary:
        name = s["candidate"]
        path = A5 / f"ablation/ruff_fix/{level}/{name}/acw_detections.jsonl"
        if not path.exists():
            continue
        after = load_outcomes(path, False)
        lost = sum(base[k] == 1 and after.get(k) != 1 for k in keys)
        gain = sum(base[k] != 1 and after.get(k) == 1 for k in keys)
        vl = boot.vec(keys, [base[k] == 1 and after.get(k) != 1 for k in keys], clusters)
        vg = boot.vec(keys, [base[k] != 1 and after.get(k) == 1 for k in keys], clusters)
        lo, hi = Boot.ci((boot.sums(vl) - boot.sums(vg)) / sum(base[k] == 1 for k in keys))
        changed = s["changed_files"]
        prev = s["changed_previously_detected"]
        rows.append({"poziom": level, "kandydat": name, "reguly": ",".join(s["rules"]),
                     "pliki_zmienione": changed, "reach": changed / s["corpus_files"],
                     "zmienione_wczesniej_wykryte": prev, "utracone": lost, "zyskane": gain,
                     "harm": lost / prev if prev else None,
                     "netto_utrata_wzgl_wykrytych": (lost - gain) / det,
                     "netto_utrata_low": lo, "netto_utrata_high": hi,
                     "mcnemar_p": mcnemar_exact(gain, lost)})
    total_loss = sum(r["utracone"] for r in rows)
    for r, a in zip(rows, holm([r["mcnemar_p"] for r in rows])):
        r["mcnemar_p_holm"] = a
        r["udzial_w_sumie_strat"] = r["utracone"] / total_loss if total_loss else None
    rows.sort(key=lambda r: (-r["utracone"], r["kandydat"]))
    return rows


def sim300_control(info):
    run = A5 / "runs/acw_without_rules38_39_sim300"
    p_base, p_after = run / "detections/watermarked.jsonl", run / "control_detections/sim300_fix.jsonl"
    if not (p_base.exists() and p_after.exists()):
        return []
    base, after = load_outcomes(p_base, False), load_outcomes(p_after, False)
    ks = sorted(base)
    wm_dir, fx_dir = run / "watermarked", run / "ruff/fix_sim300/watermarked"
    changed = 0
    if wm_dir.exists() and fx_dir.exists():
        for p in wm_dir.rglob("*.py"):
            q = fx_dir / p.relative_to(wm_dir)
            changed += (not q.exists()) or p.read_bytes() != q.read_bytes()
    lost = sum(base[k] == 1 and after.get(k) != 1 for k in ks)
    gain = sum(base[k] != 1 and after.get(k) == 1 for k in ks)
    rows = [{"wariant": "ACW bez regul 38 i 39 (kontrola)", "wykryte_przed": sum(base[k] == 1 for k in ks),
             "pliki_zmienione_SIM300": changed, "utracone": lost, "zyskane": gain,
             "mcnemar_p": mcnemar_exact(gain, lost)}]
    main = RES / "apps500/ablation/ruff_fix/summary_rules.jsonl"
    if main.exists():
        for s in read_jsonl(main):
            if s["candidate"] == "SIM300":
                full = load_outcomes(RES / "apps500/ablation/ruff_fix/rules/SIM300/acw_detections.jsonl", False)
                base_full = load_outcomes(A5 / "detections/watermarked/acw/with_rule45.jsonl", False)
                rows.insert(0, {"wariant": "ACW pelny (ablacja SIM300)",
                                "zyskane": sum(base_full[k] != 1 and full.get(k) == 1 for k in base_full),
                                "wykryte_przed": sum(1 for v in load_outcomes(
                                    A5 / "detections/watermarked/acw/with_rule45.jsonl", False).values() if v == 1),
                                "pliki_zmienione_SIM300": s["changed_files"], "utracone": s["detection_losses"]})
    return rows


def compile_check():
    dirs = {
        "apps500 oznakowane ACW z 45": A5 / "watermarked/acw/with_rule45",
        "apps500 oznakowane ACW bez 45": A5 / "watermarked/acw/without_rule45",
        "apps500 oznakowane SEW": A5 / "watermarked/sew",
        "apps500 ACW z 45 + format": A5 / "ruff/format/acw_with_rule45/watermarked",
        "apps500 ACW bez 45 + format": A5 / "ruff/format/acw_without_rule45/watermarked",
        "apps500 SEW + format": A5 / "ruff/format/sew/watermarked",
        "human oznakowane ACW bez 45": HU / "watermarked/acw/without_rule45",
        "human oznakowane SEW": HU / "watermarked/sew",
        "human ACW bez 45 + format": HU / "ruff/format/acw_without_rule45/watermarked",
        "human SEW + format": HU / "ruff/format/sew/watermarked",
        "apps500 oryginaly": A5 / "raw",
        "human oryginaly": HU / "raw/test",
    }
    warnings.simplefilter("ignore")
    rows = []
    for label, d in dirs.items():
        if not d.exists():
            continue
        n = bad = 0
        for p in d.rglob("*.py"):
            n += 1
            try:
                ast.parse(p.read_text(encoding="utf-8"))
            except (SyntaxError, ValueError, UnicodeDecodeError, MemoryError, RecursionError):
                bad += 1
        rows.append({"katalog": label, "pliki": n, "bledy_skladni": bad, "odsetek_bledow": bad / n if n else None})
        print(f"compile-check {label}: {bad}/{n}", flush=True)
    return rows


# --------------------------------------------------------------------- raport


def pct(x, d=1):
    return "–" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{100 * x:.{d}f}%"


def pfmt(p):
    if p is None:
        return "–"
    return "<1e-300" if p == 0 else (f"{p:.2e}" if p < 0.001 else f"{p:.3f}")


def report(stats, out_dir, args):
    L = ["# Pelna analiza statystyczna ACW / SEW", "",
         f"Cluster bootstrap: {args.bootstrap} replikacji po problem_id, seed {args.seed}. "
         "FP = wykrycie na oryginale, TPR = wykrycie na kodzie oznakowanym; za malo dowodow i bledy = brak wykrycia.", "",
         "## Wykrywalnosc i fałszywe alarmy (wszystkie pliki)", "",
         "| Konfiguracja | Stan | n | Wykryte | Odsetek | Wilson 95% | Cluster 95% | Za malo dowodow |",
         "|---|---|---:|---:|---:|---|---|---:|"]
    for r in stats["detection"]:
        if r["podzbior"] != "wszystkie" or "n" not in r:
            continue
        L.append(f"| {r['konfiguracja']} | {r['stan']} | {r['n']} | {r['wykryte']} | {pct(r['odsetek_wszystkie'])} | "
                 f"[{pct(r['wilson_low'])}, {pct(r['wilson_high'])}] | [{pct(r['cluster_boot_low'])}, "
                 f"{pct(r['cluster_boot_high'])}] | {r['za_malo_dowodow']} |")
    L += ["", "## Wplyw `ruff format` (pary plik po pliku)", "",
          "| Konfiguracja | Wykryte przed | Utracone | Zyskane | Strata | Cluster 95% straty | McNemar p (Holm) | FP przed → po | Zmiana FP (pp) |",
          "|---|---:|---:|---:|---:|---|---:|---|---:|"]
    for r in stats["format"]:
        if r["podzbior"] != "wszystkie" or "utracone" not in r:
            continue
        fp = f"{pct(r.get('FP_przed'))} → {pct(r.get('FP_po'))}" if "FP_po" in r else "brak danych"
        zf = f"{r['zmiana_FP_pp']:+.1f}" if "zmiana_FP_pp" in r else "–"
        L.append(f"| {r['konfiguracja']} | {r['wykryte_przed']} | {r['utracone']} | {r['zyskane']} | "
                 f"{pct(r['strata_wzgledna'])} | [{pct(r['strata_wzgledna_low'])}, {pct(r['strata_wzgledna_high'])}] | "
                 f"{pfmt(r['mcnemar_p_holm'])} | {fp} | {zf} |")
    L += ["", "## Youden J i wartosc predykcyjna (PPV) przy udziale kodu oznakowanego 1% / 10% / 50%", "",
          "| Konfiguracja | Stan | TPR | FP | J (95%) | PPV 1% | PPV 10% | PPV 50% |", "|---|---|---:|---:|---|---:|---:|---:|"]
    for r in stats["yj"]:
        if r["podzbior"] != "wszystkie":
            continue
        L.append(f"| {r['konfiguracja']} | {r['stan']} | {pct(r['TPR'])} | {pct(r['FP'])} | {r['Youden_J']:.3f} "
                 f"[{r['J_low']:.3f}, {r['J_high']:.3f}] | {pct(r['PPV_1pct'])} | {pct(r['PPV_10pct'])} | {pct(r['PPV_50pct'])} |")
    L += ["", "## Porownania par (te same pliki)", "",
          "| Porownanie | Zbior | Stan | Lewa | Prawa | Roznica (pp) | Cluster 95% | p (Holm) |", "|---|---|---|---:|---:|---:|---|---:|"]
    for r in stats["compare"]:
        L.append(f"| {r['porownanie']} | {r['zbior']} | {r['stan']} | {r['lewa_wykryte']} | {r['prawa_wykryte']} | "
                 f"{r['roznica_pp_prawa_minus_lewa']:+.1f} | [{r['cluster_boot_low_pp']:+.1f}, {r['cluster_boot_high_pp']:+.1f}] | "
                 f"{pfmt(r['mcnemar_p_holm'])} |")
    if stats.get("cross"):
        L += ["", "## AI vs kod ludzki (niezalezne zbiory; roznice sa niezgodne co do dlugosci kodu)", "",
              "| Porownanie | Miara | AI | Czlowiek | Roznica (pp) | Cluster 95% |", "|---|---|---:|---:|---:|---|"]
        for r in stats["cross"]:
            L.append(f"| {r['porownanie']} | {r['miara']} | {pct(r['AI'])} | {pct(r['czlowiek'])} | "
                     f"{r['roznica_pp_czlowiek_minus_AI']:+.1f} | [{r['cluster_boot_low_pp']:+.1f}, {r['cluster_boot_high_pp']:+.1f}] |")
    L += ["", "## Ablacja `ruff check --fix` na plikach oznakowanych ACW (z regula 45), po jednej regule", "",
          "| Regula | Pliki zmienione | Utracone | Zyskane | Harm | Udzial w stratach | Netto utrata (95%) | p (Holm) |",
          "|---|---:|---:|---:|---:|---:|---|---:|"]
    for r in stats["ablation_rules"]:
        if r["pliki_zmienione"] == 0 and r["utracone"] == 0 and r["zyskane"] == 0:
            continue
        L.append(f"| {r['kandydat']} | {r['pliki_zmienione']} | {r['utracone']} | {r['zyskane']} | {pct(r['harm'])} | "
                 f"{pct(r['udzial_w_sumie_strat'])} | {pct(r['netto_utrata_wzgl_wykrytych'], 2)} "
                 f"[{pct(r['netto_utrata_low'], 2)}, {pct(r['netto_utrata_high'], 2)}] | {pfmt(r['mcnemar_p_holm'])} |")
    if stats.get("sim300"):
        L += ["", "## Kontrola mechanizmu SIM300", "", "| Wariant | Wykryte przed | Pliki zmienione | Utracone | Zyskane |", "|---|---:|---:|---:|---:|"]
        for r in stats["sim300"]:
            L.append(f"| {r['wariant']} | {r.get('wykryte_przed', '–')} | {r.get('pliki_zmienione_SIM300', '–')} | "
                     f"{r.get('utracone', '–')} | {r.get('zyskane', '–')} |")
    L += ["", "## Duplikaty tresci (po normalizacji bialych znakow)", "", "| Zbior | Pliki | Unikalne | Duplikaty |", "|---|---:|---:|---:|"]
    for r in stats["dups"]:
        L.append(f"| {r['dataset']} | {r['files']} | {r['unique_content']} | {r['duplicates']} |")
    if stats.get("compile"):
        L += ["", "## Poprawnosc skladni (ast.parse)", "", "| Katalog | Pliki | Bledy | Odsetek |", "|---|---:|---:|---:|"]
        for r in stats["compile"]:
            L.append(f"| {r['katalog']} | {r['pliki']} | {r['bledy_skladni']} | {pct(r['odsetek_bledow'], 2)} |")
    L += ["", "## Uwagi metodologiczne", "",
          "- Przedzialy 'cluster' uwzgledniaja zaleznosc plikow tego samego zadania; Wilson zaklada niezaleznosc.",
          "- McNemar jest dokladny, dwustronny i nieklasterowany; p skorygowano metoda Holma w obrebie rodziny testow.",
          "- Zbiory 'unikalne' (dedup. tresci) sa w CSV w kolumnie `podzbior`.",
          "- PPV przy FP = 0 wynosi 100% z definicji; to oszacowanie punktowe, a nie gwarancja (patrz gorna granica przedzialu FP).",
          "- Seed ACW (42) i klucz SEW sa jedne; rozrzut miedzy seedami nie jest tu mierzony.",
          "- Pasma dlugosci sa opisowe, nie sa testem przyczynowym.",
          "- Kontrola SIM300 dotyczy wariantu ACW z regula 45 i bezpiecznych poprawek ruff check."]
    (out_dir / "report.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bootstrap", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=20260101)
    ap.add_argument("--out", type=Path, default=RES / "analysis/full")
    ap.add_argument("--compile-check", action="store_true", help="ast.parse na wszystkich plikach (dluzej)")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    stats = analyze(args, args.out)
    files = {"detection_summary.csv": "detection", "format_effect.csv": "format", "youden_ppv.csv": "yj",
             "length_bands.csv": "bands", "comparisons.csv": "compare", "ai_vs_human.csv": "cross",
             "ablation_rules.csv": "ablation_rules", "ablation_groups.csv": "ablation_groups",
             "sim300_control.csv": "sim300", "duplicates.csv": "dups", "compile_check.csv": "compile"}
    for name, key in files.items():
        if stats.get(key):
            write_csv(args.out, name, stats[key])
    report(stats, args.out, args)
    print(f"Zapisano wyniki w {args.out}")


if __name__ == "__main__":
    main()