"""Zadanie 20: Pipeline PolynomialFeatures + StandardScaler + ElasticNet z GridSearchCV."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import warnings
import numpy as np
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import ElasticNet
from sklearn.metrics import r2_score
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

warnings.filterwarnings("ignore", category=ConvergenceWarning)

data = fetch_california_housing()
# Próbka 2500 wierszy, aby GridSearch dla degree=1, 2, 3 był szybki
rng = np.random.default_rng(42)
idx = rng.choice(len(data.target), size=2500, replace=False)
X, y = data.data[idx], data.target[idx]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

pipe = Pipeline([
    ("poly", PolynomialFeatures(degree=2, include_bias=False)),
    ("scaler", StandardScaler()),
    ("enet", ElasticNet(max_iter=3000, random_state=42)),
])

param_grid = {
    "poly__degree": [1, 2, 3],
    "enet__alpha": [0.001, 0.01, 0.1, 1.0],
    "enet__l1_ratio": [0.2, 0.5, 0.8],
}

grid = GridSearchCV(pipe, param_grid, cv=5, scoring="r2", n_jobs=-1)
grid.fit(X_train, y_train)

print("=== PIPELINE: POLYNOMIAL + SCALER + ELASTICNET ===")
print("Najlepsze parametry:", grid.best_params_)
print(f"Najlepszy CV R²:    {grid.best_score_:.4f}")
print(f"Test R²:            {r2_score(y_test, grid.predict(X_test)):.4f}\n")

# Analiza jak stopień wielomianu (degree) wpływa na optymalne alpha
res_df = pd.DataFrame(grid.cv_results_)
print("Najlepsze alpha i CV R² dla każdego stopnia wielomianu:")
for deg in [1, 2, 3]:
    sub = res_df[res_df["param_poly__degree"] == deg]
    best_row = sub.loc[sub["mean_test_score"].idxmax()]
    print(
        f"  degree={deg} -> optymalne alpha={best_row['param_enet__alpha']}, "
        f"l1_ratio={best_row['param_enet__l1_ratio']}, CV R²={best_row['mean_test_score']:.4f}"
    )

print("\nWnioski:")
print("- Wyższy stopień wielomianu (degree=2, 3) tworzy bardzo dużo nowych cech (interakcji i potęg).")
print("- Przy wyższym degree silniejsza regularyzacja (większe alpha) staje się kluczowa, aby uniknąć")
print("  eksplozji współczynników i silnego overfittingu.")
