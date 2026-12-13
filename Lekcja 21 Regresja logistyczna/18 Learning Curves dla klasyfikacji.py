"""Zadanie 18: krzywe uczenia (Learning Curves) dla regresji logistycznej."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, learning_curve
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

data = load_breast_cancer()
X, y = data.data, data.target

pipe = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=42))
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

train_sizes, train_scores, val_scores = learning_curve(
    pipe,
    X,
    y,
    cv=cv,
    scoring="accuracy",
    train_sizes=np.linspace(0.1, 1.0, 10),
    n_jobs=-1,
)

train_mean = train_scores.mean(axis=1)
train_std = train_scores.std(axis=1)
val_mean = val_scores.mean(axis=1)
val_std = val_scores.std(axis=1)

print(f"{'Rozmiar':>8} | {'Train Acc':>10} | {'Val Acc':>10} | {'Luka':>8}")
print("-" * 44)
for size, tr, va in zip(train_sizes, train_mean, val_mean):
    print(f"{size:>8d} | {tr:>10.4f} | {va:>10.4f} | {tr - va:>8.4f}")

# Wykres krzywych uczenia
plt.figure(figsize=(8.5, 5))
plt.plot(train_sizes, train_mean, "o-", color="blue", label="Train score")
plt.fill_between(train_sizes, train_mean - train_std, train_mean + train_std, alpha=0.15, color="blue")
plt.plot(train_sizes, val_mean, "s-", color="green", label="Validation score (5-fold CV)")
plt.fill_between(train_sizes, val_mean - val_std, val_mean + val_std, alpha=0.15, color="green")
plt.xlabel("Liczba próbek treningowych")
plt.ylabel("Accuracy")
plt.title("Learning Curves — Regresja logistyczna (Breast Cancer)")
plt.ylim(0.85, 1.02)
plt.legend(loc="lower right")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

print("\nAnaliza bias/variance:")
print("- Dla małej liczby próbek train score jest blisko 1.0, a validation score wyraźnie niższy (początkowy overfitting).")
print("- Wraz ze wzrostem zbioru obie krzywe zbiegają się blisko ~0.97–0.98 z małą luką.")
print("- Oznacza to brak silnego overfittingu i brak underfittingu — model dobrze generalizuje.")
