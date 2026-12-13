"""Zadanie 15: Nested Cross-Validation (outer 5-fold, inner 3-fold) dla ElasticNet na California Housing."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import ElasticNet
from sklearn.model_selection import GridSearchCV, KFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

data = fetch_california_housing()
# Próbka 3000 wierszy, aby Nested CV wykonał się sprawnie
rng = np.random.default_rng(42)
idx = rng.choice(len(data.target), size=3000, replace=False)
X, y = data.data[idx], data.target[idx]

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("enet", ElasticNet(max_iter=5000, random_state=42)),
])

param_grid = {
    "enet__alpha": [0.001, 0.01, 0.1, 1.0],
    "enet__l1_ratio": [0.2, 0.5, 0.8, 1.0],
}

outer_cv = KFold(n_splits=5, shuffle=True, random_state=42)
inner_cv = KFold(n_splits=3, shuffle=True, random_state=42)

# Proste (non-nested) CV — wybór hiperparametrów na tym samym zbiorze, co ocena
simple_grid = GridSearchCV(pipe, param_grid, cv=outer_cv, scoring="r2", n_jobs=-1)
simple_grid.fit(X, y)
simple_score = simple_grid.best_score_

# Nested CV — zewnętrzna pętla ocenia, wewnętrzna dobiera hiperparametry
inner_grid = GridSearchCV(pipe, param_grid, cv=inner_cv, scoring="r2", n_jobs=-1)
nested_scores = cross_val_score(inner_grid, X, y, cv=outer_cv, scoring="r2", n_jobs=-1)

print("=== PORÓWNANIE: SIMPLE CV VS NESTED CV (ElasticNet) ===")
print(f"Simple CV (best_score_): {simple_score:.5f}  (parametry: {simple_grid.best_params_})")
print(f"Nested CV (5 foldów):    {nested_scores.round(4)}")
print(f"Nested CV średnia ± std: {nested_scores.mean():.5f} ± {nested_scores.std():.5f}")
print(f"Różnica (Simple - Nested): {simple_score - nested_scores.mean():+.5f}")

print("\nWniosek:")
print("- Nested CV daje bardziej konserwatywne (często lekko niższe / pesymistyczne) i uczciwe oszacowanie,")
print("  ponieważ hiperparametry są wybierane wyłącznie wewnątrz foldów treningowych, bez przecieku informacji.")
