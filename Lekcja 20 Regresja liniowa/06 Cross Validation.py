"""Zadanie 6: porównanie 5-fold i 10-fold CV."""
import numpy as np
import sys
sys.stdout.reconfigure(encoding="utf-8")
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, cross_val_score
from sklearn.datasets import fetch_california_housing
import pandas as pd

def california_data():
    dataset = fetch_california_housing()
    return pd.DataFrame(dataset.data, columns=dataset.feature_names), pd.Series(dataset.target, name="MedHouseVal")


X, y = california_data()
# Ta sama próbka i deterministyczne przetasowanie pozwalają szybko porównać K.
rng = np.random.default_rng(42)
idx = rng.choice(len(y), size=6000, replace=False)
X, y = X.iloc[idx], y.iloc[idx]
for k in (5, 10):
    scores = cross_val_score(LinearRegression(), X, y, cv=KFold(k, shuffle=True, random_state=42), scoring="r2", n_jobs=-1)
    print(f"{k}-fold: R²={scores.mean():.4f} ± {scores.std():.4f}; folds={np.round(scores, 4)}")
print("Mniejsze odchylenie standardowe oznacza stabilniejsze wyniki w tym porównaniu.")
