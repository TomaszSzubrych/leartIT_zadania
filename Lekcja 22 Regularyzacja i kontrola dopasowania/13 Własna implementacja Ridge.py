"""Zadanie 13: własna implementacja Ridge Regression od zera (pure NumPy) i porównanie ze sklearn."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import Ridge
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def ridge_manual_fit(X, y, alpha=1.0):
    """Rozwiązanie analityczne Ridge: w = (X^T X + alpha * I)^(-1) X^T y.

    Wyraz wolny (pierwsza kolumna z jedynkami) NIE jest regularyzowany, tak samo jak w sklearn.
    """
    n_samples, n_features = X.shape
    X_b = np.column_stack([np.ones(n_samples), X])
    I = np.eye(n_features + 1)
    I[0, 0] = 0.0  # nie karzemy wyrazu wolnego (intercept)
    w = np.linalg.inv(X_b.T @ X_b + alpha * I) @ (X_b.T @ y)
    return w[0], w[1:]


data = fetch_california_housing()
X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)

alpha = 10.0
intercept_manual, coef_manual = ridge_manual_fit(X_train_s, y_train, alpha=alpha)

sk_ridge = Ridge(alpha=alpha, solver="cholesky")
sk_ridge.fit(X_train_s, y_train)

max_coef_diff = np.max(np.abs(coef_manual - sk_ridge.coef_))
intercept_diff = abs(intercept_manual - sk_ridge.intercept_)

df = pd.DataFrame({
    "Cecha": data.feature_names,
    "NumPy (własny)": coef_manual,
    "sklearn Ridge": sk_ridge.coef_,
    "Różnica": np.abs(coef_manual - sk_ridge.coef_),
})

print(f"=== PORÓWNANIE WŁASNEGO RIDGE ZE SKLEARN (alpha = {alpha}) ===")
print(df.to_string(index=False, float_format=lambda v: f"{v:.8f}"))
print(f"\nIntercept — własny: {intercept_manual:.8f}, sklearn: {sk_ridge.intercept_:.8f}, różnica: {intercept_diff:.2e}")
print(f"Maksymalna różnica współczynników: {max_coef_diff:.2e}")

assert max_coef_diff < 1e-6, "Różnica przekroczyła 1e-6!"
assert intercept_diff < 1e-6, "Różnica intercept przekroczyła 1e-6!"
print("Weryfikacja (< 1e-6): ZALICZONA!")
