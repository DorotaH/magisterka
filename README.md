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

Szczegóły przebiegu:
ACW
1. apps500
- bierze oryginały (apps500/raw/llama i apps500/raw/qwen) -> detekcja
- watermarkuje -> detekcja
- ruff format -> detekcja
- ruff format na oryginale -> detekcja

2. apps500 v2
- bierze oryginały (apps500/raw/llama i apps500/raw/qwen) -> detekcja bez reguły 45
- watermarkuje bez reguły 45 -> detekcja be zreguł← 45
- ruff format -> detekcja bez reguły 45
- ruff format na oryginale -> detekcja bez reguly 45

4. apps human
- bierze oryginały (apps_human) -> detekcja
- watermarkuje -> detekcja
- ruff format -> detekcja
- ruff format na oryginale -> detekcja

5. apps human v2
- bierze oryginały (apps_human) -> detekcja bez reguły 45
- watermarkuje bez reguły 45 -> detekcja bez reguly 45
- ruff format -> detekcja bez reguły 45
- ruff format na oryginale -> detekcja bez reguly 45


3. apps500 ablacja
- bierze watermarked gotowe warianty zbioru apps500 i puszcza na nich formatowanie z pojedynczą regułą z zestawu:
C420, F401, F541, F811, F841, I001, PIE808, PLR1711, PLR1716, PLR1730, PLR1733, PLR5501, PLW0120, RET502, RET505, RET506, RET507, RET508, RUF021, SIM114, SIM118, SIM300, SIM910, UP006, UP032, UP033, UP034.
gdzie zestaw został wybrany poprzez sprawdzenie jakie reguły są viable na watermarked kodach