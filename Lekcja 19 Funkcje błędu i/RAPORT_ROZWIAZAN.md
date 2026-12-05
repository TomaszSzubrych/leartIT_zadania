# Solution report - lesson 19

- Source PDF: `D:\learIT\Lekcja 19 Funkcje błędu i\lesson-19.pdf`
- Task count in PDF: 20
- Python files: 20
- Syntax: all scripts passed the previous syntax check.
- Execution: all 20 scripts exited with code 0.
- California Housing Grid Search evaluates all 27 requested combinations with 3-fold CV and creates the requested heatmap. Observed SGD scores are poor: CV R2 about 0.575, test R2 about 0.519, RMSE about 0.794 after setting regularization alpha=0.1 to stabilize SGD. This remains below the separate lesson-wide R2 > 0.55 challenge target, which applies to the complete ML pipeline task, not this grid-search task.
- Uses the official `fetch_california_housing` dataset loader.

| Task file | Title | Syntax | Execution |
|---|---|---|---|
| `Adaptive Learning Rate.py` | Adaptive Learning Rate | OK | PASS |
| `Batch vs Mini-batch vs Stochastic GD.py` | Batch vs Mini-batch vs Stochastic GD | OK | PASS |
| `Cross-Validation dla różnych modeli.py` | Cross-Validation dla różnych modeli | OK | PASS |
| `Custom Loss Function.py` | Custom Loss Function | OK | PASS |
| `Early Stopping Implementation.py` | Early Stopping Implementation | OK | PASS |
| `Gradient Descent dla f(x) = (x-3)².py` | Gradient Descent dla f(x) = (x-3)² | OK | PASS |
| `Grid Search dla hiperparametrów.py` | Grid Search dla hiperparametrów | OK | PASS; poor R2 reported above |
| `Implementacja Gradient Descent dla regresji liniowej.py` | Implementacja Gradient Descent dla regresji liniowej | OK | PASS |
| `Learning Curves Analysis.py` | Learning Curves Analysis | OK | PASS |
| `Learning Rate Schedules.py` | Learning Rate Schedules | OK | PASS |
| `Log Loss dla klasyfikacji.py` | Log Loss dla klasyfikacji | OK | PASS |
| `Momentum w Gradient Descent.py` | Momentum w Gradient Descent | OK | PASS |
| `Nested Cross-Validation.py` | Nested Cross-Validation | OK | PASS |
| `Obliczenie MSE ręcznie.py` | Obliczenie MSE ręcznie | OK | PASS |
| `Pełny Pipeline ML z walidacją.py` | Pełny Pipeline ML z walidacją | OK | PASS |
| `Podstawowa walidacja modelu.py` | Podstawowa walidacja modelu | OK | PASS |
| `Porównanie Learning Rates.py` | Porównanie Learning Rates | OK | PASS |
| `Standaryzacja danych.py` | Standaryzacja danych | OK | PASS |
| `Train-Test Split.py` | Train-Test Split | OK | PASS |
| `Wpływ outliera na MSE i MAE.py` | Wpływ outliera na MSE i MAE | OK | PASS |

## Publishing

No Git operations or GitHub publication were performed.
