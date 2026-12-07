"""Zadanie 12: 95% przedziały predykcji z klasycznego OLS na próbce 1000 wierszy."""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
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
rng = np.random.default_rng(42)
idx = rng.choice(len(y), size=1000, replace=False)
X, y = X.iloc[idx], y.iloc[idx]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)
pred = model.predict(X_test)
resid = y_train.to_numpy() - model.predict(X_train)
n, p = X_train.shape
design = np.column_stack([np.ones(n), X_train.to_numpy()])
sigma2 = np.sum(resid**2)/(n-p-1)
cov_beta = sigma2 * np.linalg.pinv(design.T @ design)
test_design = np.column_stack([np.ones(len(X_test)), X_test.to_numpy()])
se_mean = np.sqrt(np.einsum("ij,jk,ik->i", test_design, cov_beta, test_design))
# Prediction interval includes uncertainty of a future observation (residual variance).
se_pred = np.sqrt(se_mean**2 + sigma2)
z = normal_ppf(.975)
lower, upper = pred-z*se_pred, pred+z*se_pred
coverage = np.mean((y_test.to_numpy() >= lower) & (y_test.to_numpy() <= upper))*100
print(f"Pokrycie 95% przedziałów predykcji: {coverage:.1f}% ({len(y_test)} obserwacji).")
order = np.argsort(pred)
plt.figure(figsize=(10, 5)); plt.scatter(pred, y_test, s=18, alpha=.7, label="wartości rzeczywiste")
plt.plot(pred[order], pred[order], color="black", label="predykcja")
plt.fill_between(pred[order], lower[order], upper[order], color="steelblue", alpha=.2, label="95% przedział predykcji")
plt.xlabel("predykcja"); plt.ylabel("wartość rzeczywista"); plt.legend(); plt.tight_layout(); plt.show()
