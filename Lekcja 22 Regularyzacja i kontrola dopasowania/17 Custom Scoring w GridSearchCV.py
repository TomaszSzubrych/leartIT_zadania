"""Zadanie 17: własny scoring karzący za overfitting (R² - 0.5 * |train_R² - test_R²|) w GridSearchCV."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import Ridge
from sklearn.metrics import make_scorer, r2_score
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

data = fetch_california_housing()
X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42
)

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("ridge", Ridge()),
])
param_grid = {"ridge__alpha": [0.001, 0.01, 0.1, 1.0, 10.0, 100.0, 1000.0, 5000.0]}

# 1. Domyślny scoring R² (opakowany przez make_scorer dla porównania)
r2_scorer = make_scorer(r2_score)
grid_default = GridSearchCV(pipe, param_grid, cv=5, scoring=r2_scorer, return_train_score=True)
grid_default.fit(X_train, y_train)

# 2. Własna funkcja scoringu karząca za lukę między train_R² a val_R²:
#    score = val_R² - 0.5 * |train_R² - val_R²|
#    make_scorer przekazuje tylko (y_true, y_pred), więc aby uwzględnić train_R²,
#    używamy refit callable w GridSearchCV z return_train_score=True.
def select_penalized_best(cv_results):
    val_r2 = cv_results["mean_test_score"]
    train_r2 = cv_results["mean_train_score"]
    penalized = val_r2 - 0.5 * np.abs(train_r2 - val_r2)
    return int(np.argmax(penalized))


grid_custom = GridSearchCV(
    pipe,
    param_grid,
    cv=5,
    scoring=r2_scorer,
    return_train_score=True,
    refit=select_penalized_best,
)
grid_custom.fit(X_train, y_train)

# Tabela porównawcza
train_scores = grid_custom.cv_results_["mean_train_score"]
val_scores = grid_custom.cv_results_["mean_test_score"]
penalized_scores = val_scores - 0.5 * np.abs(train_scores - val_scores)

df = pd.DataFrame({
    "alpha": param_grid["ridge__alpha"],
    "Train R²": train_scores,
    "CV R²": val_scores,
    "Gap": np.abs(train_scores - val_scores),
    "Penalized Score": penalized_scores,
})

print("=== PORÓWNANIE SCORINGU: DOMYŚLNY R² VS KARZĄCY ZA OVERFITTING ===")
print(df.to_string(index=False, float_format=lambda v: f"{v:.5f}"))

print(f"\nDomyślny R² wybrał alpha:   {grid_default.best_params_['ridge__alpha']} "
      f"(Test R² = {r2_score(y_test, grid_default.predict(X_test)):.5f})")
print(f"Własny scorer wybrał alpha: {grid_custom.best_params_['ridge__alpha']} "
      f"(Test R² = {r2_score(y_test, grid_custom.predict(X_test)):.5f})")

print("\nWniosek:")
print("- Własny scorer karze różnicę |train_R² - val_R²|, więc preferuje nieco większe alpha (silniejszą regularyzację),")
print("  gdy pojawia się overfitting. Nie wybiera mniejszego alpha, bo mniejsze alpha zwykle zwiększa lukę train-test.")
