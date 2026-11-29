# Watermark detection experiment

Projekt porównuje wykrywanie watermarków ACW i SEW w kodzie generowanym przez modele Llama i Qwen.

## Pipeline

1. `source_data/apps500_{llama,qwen}/generations.jsonl` zawiera wygenerowane rozwiązania. Wersje `.py` są w `generated/`, a `generated_mapping.json` łączy nazwy plików z `problem_id`.
2. Oryginalny kod jest sprawdzany detektorami ACW i SEW. Raporty bazowe trafiają do `results/detections/raw/*_generated_*.jsonl`.
3. Każdy oryginał jest watermarkowany osobno metodą ACW i SEW. Kody wynikowe są w `acw/` i `sew/`, a raporty operacji opisują status osadzania.
4. Detektory sprawdzają kod po watermarkowaniu; raporty są w `results/detections/raw/`.
5. Ruff formatuje osobno wersje ACW i SEW w profilach `default` i `strict`. Wyniki są w `ruff/{default,strict}/{acw,sew}/`.
6. ACW i SEW ponownie wykrywają watermark w kodzie po Ruff. Raporty są w `results/detections/after_ruff/`.
7. `scripts/build_detection_workbook.py` składa raporty do `results/watermark_detection.xlsx`: karty `SEW` i `ACW`, po 1500 próbek Llama i Qwen na kartę.

## Wyniki

W Excelu `1` oznacza wykrycie, `0` brak wykrycia, a `-1` (dla SEW) za mało danych detekcyjnych. Liczba linii rozwiązania pomija komentarze, ale uwzględnia puste linie, które mogą przenosić sygnał watermarka.

Jedna próbka Qwen (`qwen_1305.py`) nie otrzymała watermarka SEW: osadzanie zakończyło się statusem `abstain:not_converged`. Statusy watermarkowania znajdują się w raportach JSONL przy plikach źródłowych.

Skrypty CLI i szczegóły uruchamiania są opisane w [`scripts/README.md`](scripts/README.md).
