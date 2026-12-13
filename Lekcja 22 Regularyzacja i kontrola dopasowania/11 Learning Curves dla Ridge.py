"""Zadanie 11: Learning Curves dla Ridge (alpha=1) na California Housing."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import Ridge
from sklearn.model_selection import learning_curve
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

data = fetch_california_housing()
X, y = data.data, data.target

pipe = make_pipeline(StandardScaler(), Ridge(alpha=1.0))

train_sizes, train_scores, val_scores = learning_curve(
    pipe,
    X,
    y,
    cv=5,
    scoring="r2",
    train_sizes=[0.1, 0.3, 0.5, 0.7, 0.9],
    n_jobs=-1,
)

train_mean = train_scores.mean(axis=1)
train_std = train_scores.std(axis=1)
val_mean = val_scores.mean(axis=1)
val_std = val_scores.std(axis=1)

print(f"{'Rozmiar':>8} | {'Train R²':>10} | {'CV R²':>10} | {'Luka':>8}")
print("-" * 44)
for size, tr, va in zip(train_sizes, train_mean, val_mean):
    print(f"{size:>8d} | {tr:>10.4f} | {va:>10.4f} | {tr - va:>8.4f}")

plt.figure(figsize=(8.5, 5))
plt.plot(train_sizes, train_mean, "b-o", label="Train R²")
plt.fill_between(train_sizes, train_mean - train_std, train_mean + train_std, alpha=0.15, color="blue")
plt.plot(train_sizes, val_mean, "r-s", label="CV R² (5-fold)")
plt.fill_between(train_sizes, val_mean - val_std, val_mean + val_std, alpha=0.15, color="red")
plt.xlabel("Wielkość zbioru treningowego")
plt.ylabel("R² Score")
plt.title("Learning Curves — Ridge (alpha=1) na California Housing")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

print("\nInterpretacja:")
print("- Krzywe train i CV są blisko siebie, ale obie stabilizują się na umiarkowanym R² (~0.55–0.60).")
print("- Mała luka między train a CV oznacza brak overfittingu.")
print("- Relatywnie niskie R² na obu zbiorach wskazuje na lekki underfitting (model liniowy nie chwyta zależności nieliniowych).")
