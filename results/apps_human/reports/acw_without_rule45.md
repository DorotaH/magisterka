# Przebieg ACW bez reguły 45 — rozwiązania ludzkie

Dane znajdują się w `results/apps_human/{raw,watermarked,ruff,detections}/`. Przebieg objął 18 955 plików. Reguła 45 była wyłączona; użyto pozostałych 42 reguł ACW. Pipeline zakończył się statusem `complete`, ale część operacji zapisała błędy w osobnych raportach.

## Co oznaczają błędy

- `results/apps_human/metadata/runs/acw_without_rule45/errors/acw_errors.jsonl` zawiera 1 błąd operacji ACW. Przy błędzie pojedynczej reguły ACW zapisuje wyjątek i kontynuuje przetwarzanie pliku kolejnymi regułami. Dlatego plik wyjściowy może nadal zawierać inne udane zmiany.
- `results/apps_human/metadata/runs/acw_without_rule45/errors/ruff_errors.jsonl` zawiera 58 wpisów: 29 plików nie dało się sparsować przez Ruff w profilu `default` i te same 29 w profilu `strict`. W 13 z tych plików oryginał był poprawny składniowo, a po ACW pojawił się błąd składni. Pozostałe 16 miało błąd już w oryginale. Ruff nie mógł ich sformatować; błędy nie zatrzymały całego przebiegu.

## Trzy przykłady

1. **Błąd reguły ACW:** `test/apps_test_1266_s011.py` — reguła 38 zgłosiła `CSTValidationError: Must have at least one space after 'if' keyword.` Wygenerowany fragment nie spełnił wymagań parsera CST. ACW zapisało błąd tej reguły i kontynuowało pozostałe operacje; w pliku widać też inne zmiany, np. przestawienie `10 ** 9 + 1` na `1 + 10 ** 9`.
2. **Składnia uszkodzona przez transformację ACW:** `test/apps_test_105_s002.py` — oryginał przechodzi parser Pythona. Po ACW w bloku zagnieżdżonym linie mają niespójne wcięcia (tabulatory i spacje), więc Ruff zgłasza `unindent does not match any outer indentation level` i nie formatuje pliku.
3. **Błąd obecny już w oryginale:** `test/apps_test_1369_s018.py` — oryginalny i zwatermarkowany plik zawierają `print((*args))`, którego parser użyty przez Ruff nie akceptuje (`Starred expression cannot be used here`). Ta linia nie została naprawiona ani utworzona przez ACW; problem wejściowy pozostał po watermarkowaniu.

Raporty detekcji są w `results/apps_human/detections/`. Status `error` oznacza, że danego przypadku nie udało się ocenić w tym etapie; nie należy traktować go jako wyniku `0`.
