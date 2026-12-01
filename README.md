# Watermark detection experiment

Projekt porównuje detekcję watermarków ACW i SEW w rozwiązaniach Llama i Qwen
oraz w rozwiązaniach ludzkich APPS.

## Układ repozytorium

- `results/apps500/` — 1500 rozwiązań Llama i 1500 Qwen, wersje raw,
  watermarkowane ACW/SEW, warianty Ruff, detekcje, ablacje i raporty.
- `results/apps_human/` — rozwiązania ludzkie APPS i wyniki ACW/SEW.
- `results/analysis/` — tabele i raport z analizy.
- `scripts/acw/` i `scripts/sew/` — pipeline'y, watermarkowanie i detektory
  rozdzielone według metody.
- `scripts/common/` — wspólne narzędzia, Ruff, przygotowanie danych i analiza.
- `source_data/apps/` — wejściowe pliki APPS; wyniki ekstrakcji są w
  `results/apps_human/raw/`.

W każdym zbiorze `raw/` przechowuje kod przed watermarkowaniem,
`watermarked/acw/` i `watermarked/sew/` zawierają osobne wersje metod, a
`ruff/` dzieli wyniki według warunku formatowania. W apps500 nazwy
`with_rule45` i `without_rule45` oznaczają wariant ACW.

Szczegóły uruchamiania skryptów są w [`scripts/README.md`](scripts/README.md).
