"""Wspólne, deterministyczne narzędzia dla zadań lekcji 20."""
from __future__ import annotations

import math
from functools import lru_cache

import numpy as np
import pandas as pd
from sklearn.datasets import fetch_california_housing


@lru_cache(maxsize=1)
def california_data():
    data = fetch_california_housing()
    return pd.DataFrame(data.data, columns=data.feature_names), pd.Series(data.target, name="MedHouseVal")


def normal_ppf(p: float) -> float:
    """Kwantyl N(0,1), bisekcja oparta na math.erf (bez scipy)."""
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
    x = np.asarray(x, dtype=float)
    d = x - x.mean()
    scale = np.sqrt(np.mean(d**2))
    if scale == 0:
        return 0.0, 1.0
    skew = np.mean((d / scale) ** 3)
    excess = np.mean((d / scale) ** 4) - 3
    statistic = len(x) / 6 * (skew**2 + excess**2 / 4)
    return statistic, math.exp(-statistic / 2)


def vif_table(X: pd.DataFrame) -> pd.DataFrame:
    from sklearn.linear_model import LinearRegression

    out = []
    for feature in X.columns:
        others = X.drop(columns=feature)
        r2 = LinearRegression().fit(others, X[feature]).score(others, X[feature])
        out.append({"feature": feature, "vif": 1 / (1 - r2) if r2 < 1 else np.inf})
    return pd.DataFrame(out).sort_values("vif", ascending=False).reset_index(drop=True)
