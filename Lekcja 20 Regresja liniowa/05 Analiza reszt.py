"""Zadanie 5: histogram, reszty vs predykcje i Q-Q plot."""
import numpy as np
import sys
sys.stdout.reconfigure(encoding="utf-8")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.datasets import fetch_california_housing
import pandas as pd

def california_data():
    dataset = fetch_california_housing()
    return pd.DataFrame(dataset.data, columns=dataset.feature_names), pd.Series(dataset.target, name="MedHouseVal")

import math

def normal_ppf(p):
    """Kwantyl rozk?adu standardowego N(0, 1), wyznaczony metod? bisekcji."""
    if not 0 < p < 1:
        return -math.inf if p <= 0 else math.inf
    lo, hi = -10.0, 10.0
    for _ in range(60):
        mid = (lo + hi) / 2
        cdf = 0.5 * (1 + math.erf(mid / math.sqrt(2)))
        if cdf < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2

def jarque_bera(x):
    import numpy as np
    x = np.asarray(x, dtype=float)
    deviations = x - x.mean()
    scale = np.sqrt(np.mean(deviations**2))
    if scale == 0:
        return 0.0, 1.0
    skew = np.mean((deviations / scale)**3)
    excess = np.mean((deviations / scale)**4) - 3
    statistic = len(x) / 6 * (skew**2 + excess**2 / 4)
    return statistic, math.exp(-statistic / 2)


X, y = california_data()
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)
pred = model.predict(X_test)
resid = y_test.to_numpy() - pred
jb, p = jarque_bera(resid)
print(f"Średnia reszt={resid.mean():.4f}; Jarque-Bera={jb:.2f}, p≈{p:.3g}.")
print("Wniosek:", "odrzucamy normalność reszt (p < 0.05)." if p < .05 else "brak podstaw do odrzucenia normalności (p ≥ 0.05).")
fig, ax = plt.subplots(1, 3, figsize=(15, 4))
ax[0].hist(resid, bins=40, edgecolor="white"); ax[0].set(title="Histogram reszt", xlabel="reszta")
ax[1].scatter(pred, resid, s=8, alpha=.3); ax[1].axhline(0, color="red", ls="--"); ax[1].set(title="Reszty vs predykcje", xlabel="predykcja", ylabel="reszta")
sorted_r = np.sort((resid-resid.mean())/resid.std())
q = np.array([normal_ppf((i+.5)/len(sorted_r)) for i in range(len(sorted_r))])
ax[2].scatter(q, sorted_r, s=8, alpha=.3); ax[2].plot([q.min(), q.max()], [q.min(), q.max()], "r--"); ax[2].set(title="Q-Q plot", xlabel="kwantyl normalny", ylabel="kwantyl reszt")
fig.tight_layout(); plt.show()
