"""Zadanie 10: GridSearchCV dla Ridge na California Housing + wykres Train vs CV R²."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import Ridge
from sklearn.metrics import r2_score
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

param_grid = {"ridge__alpha": [0.001, 0.01, 0.1, 1, 10, 100, 1000]}
grid = GridSearchCV(pipe, param_grid, cv=5, scoring="r2", return_train_score=True, n_jobs=-1)
grid.fit(X_train, y_train)

best_alpha = grid.best_params_["ridge__alpha"]
test_r2 = r2_score(y_test, grid.predict(X_test))

print("=== GRID SEARCH DLA RIDGE ===")
print(f"Optymalne alpha: {best_alpha}")
print(f"Najlepszy CV R²: {grid.best_score_:.5f}")
print(f"Test R²:         {test_r2:.5f}\n")

res = pd.DataFrame({
    "alpha": param_grid["ridge__alpha"],
    "Train R²": grid.cv_results_["mean_train_score"],
    "CV R²": grid.cv_results_["mean_test_score"],
    "CV Std": grid.cv_results_["std_test_score"],
})
print(res.to_string(index=False, float_format=lambda v: f"{v:.5f}"))

# Wykres alpha (skala log) vs Train / CV R²
plt.figure(figsize=(8.5, 4.5))
plt.semilogx(res["alpha"], res["Train R²"], "b-o", label="Train R²")
plt.semilogx(res["alpha"], res["CV R²"], "r-s", label="CV R² (5-fold)")
plt.axvline(best_alpha, color="green", linestyle="--", label=f"Optymalne alpha = {best_alpha}")
plt.xlabel("Alpha (skala log)")
plt.ylabel("R² Score")
plt.title("GridSearchCV dla Ridge: Train R² vs CV R²")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
