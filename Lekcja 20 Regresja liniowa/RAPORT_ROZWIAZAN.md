# Raport rozwiązań — lekcja 20: regresja liniowa

- Źródło: `lesson-20.pdf` (20 zadań).
- Opracowano 20 skryptów Python oraz notebook dla pełnego projektu z zadania 20.
- Kontrola składni: wszystkie 21 plików `.py` przeszły `ast.parse`.
- Uruchomienie: wszystkie 20 zadań zakończyły się kodem 0; notebook wykonał się i został zapisany z wynikami.
- Dane California Housing pobiera `sklearn.datasets.fetch_california_housing`.
- Dodano wspólne narzędzia `lesson20_common.py` dla datasetu, kwantyla normalnego, Jarque–Bera i VIF.

## Najważniejsze wyniki

- Zadanie 2 odzyskuje współczynniki syntetycznego procesu: cena `-1.9288`, reklama `0.4988`, sezon `95.6216`. Dodatkowe 1000 budżetu reklamowego odpowiada wzrostowi przewidywanej sprzedaży o około `498.81`.
- Zadanie 3: LinearRegression osiąga testowe `R² = 0.5758`, czyli wyjaśnia około 57.6% wariancji w teście.
- Zadanie 4: LinearRegression redukuje testowe MSE o `57.59%` względem baseline przewidującego średnią.
- Zadanie 5: reszty nie są normalne według testu Jarque–Bera (przybliżone `p ≈ 0`); zapisano histogram, wykres reszt i Q-Q.
- Zadanie 6: na powtarzalnej próbce 6000 wierszy 5-fold miał mniejsze odchylenie R² (`0.1187`) niż 10-fold (`0.1726`). Jedna z dziesięciu foldów ma nietypowo niskie R², więc porównanie stabilności zależy od zastosowanego podziału.
- Zadanie 9: SGD po standaryzacji ma testowe `R² = 0.5875`, OLS `0.5758`; pomiar czasu pokazuje wynik dla tego konkretnego środowiska i uruchomienia.
- Zadanie 10: największy VIF w danych podstawowych ma `Latitude` (`9.30`). Po jej usunięciu R² test spada z `0.5758` do `0.5103`; ogranicza to współliniowość geograficzną kosztem jakości predykcji.
- Zadanie 12: 95-procentowy przedział predykcji pokrył `93.0%` obserwacji w próbce testowej liczącej 200 wierszy.
- Zadanie 13: feature engineering podniósł testowe R² z `0.5758` do `0.6245` (`+8.45%` względnie); największy pojedynczy wkład w tej próbie wniósł `Log_AveOccup`.
- Zadanie 14: przy sztucznie dodanych wysokich cenach Huber uzyskał mniejszy MAE niż OLS (`0.9105` vs `1.1354`) na skażonym teście. Na czystych obserwacjach Huber ma lepsze metryki w tym konkretnym podziale.
- Zadanie 16: ręczne OLS, sklearn i `np.linalg.lstsq` zgadzają się w granicy `1e-6` na próbce California Housing. Macierz prawie współliniowa ma `cond(X'X) ≈ 2.24e10`, co ilustruje ryzyko odwracania `X'X`.
- Zadanie 17: logarytmowanie targetu daje `R² = 0.6006` na skali logarytmicznej. Tego R² nie należy porównywać wprost z R² na oryginalnej skali targetu. W kodzie jest jawnie zaznaczone, że `n·R²_aux` to uproszczona diagnostyczna aproksymacja.
- Zadanie 19: najwyższe testowe R² w tym losowym podziale uzyskał stopień 3 (`0.9423`); stopień 10 ma nieco większą lukę train-test.
- Zadanie 20: notebook porównuje baseline, LinearRegression i SGDRegressor w 5-fold CV. Na pełnym teście wybrana LinearRegression po dodaniu trzech cech pochodnych osiąga `R² = 0.6535` (cel `> 0.6` spełniony). CV przeprowadzono na ustalonej próbce 6000 wierszy dla krótszego czasu; wynik holdout liczony jest na standardowym podziale 80/20 całego zbioru.

## Zawartość

Każde zadanie ma własny skrypt `01`–`20`. Zadanie 20 ma też edytowalny notebook `20 Pelny projekt regresji.ipynb` z zapisanymi wynikami i wykresami. Polskie znaki w nazwie notebooka pominięto, by uniknąć problemu z argumentami ścieżek w lokalnej powłoce Windows.

## Publikacja

Nie wykonywano operacji Git ani publikacji na GitHub.
