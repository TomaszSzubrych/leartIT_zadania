"""Zadanie 18: porównanie BayesianRidge z RidgeCV na California Housing + przedziały ufności (CI)."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import BayesianRidge, RidgeCV
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = fetch_california_housing()
feature_names = data.feature_names

X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

# 1. BayesianRidge (bez ręcznego strojenia hiperparametrów)
bayes = BayesianRidge()
bayes.fit(X_train_s, y_train)
y_pred_bayes, y_std_bayes = bayes.predict(X_test_s, return_std=True)

# 2. RidgeCV
ridge_cv = RidgeCV(alphas=np.logspace(-3, 4, 100), cv=5)
ridge_cv.fit(X_train_s, y_train)
y_pred_ridge = ridge_cv.predict(X_test_s)

print("=== PORÓWNANIE: BAYESIAN RIDGE VS RIDGECV ===")
print(f"BayesianRidge -> Test R²: {r2_score(y_test, y_pred_bayes):.5f}, MSE: {mean_squared_error(y_test, y_pred_bayes):.5f}")
print(f"RidgeCV       -> Test R²: {r2_score(y_test, y_pred_ridge):.5f}, MSE: {mean_squared_error(y_test, y_pred_ridge):.5f} (alpha={ridge_cv.alpha_:.4f})")
print(f"Średnie odchylenie niepewności (std) BayesianRidge: {y_std_bayes.mean():.4f}\n")

coef_df = pd.DataFrame({
    "Cecha": feature_names,
    "BayesianRidge": bayes.coef_,
    "RidgeCV": ridge_cv.coef_,
    "Różnica": np.abs(bayes.coef_ - ridge_cv.coef_),
})
print("Porównanie współczynników:")
print(coef_df.to_string(index=False, float_format=lambda v: f"{v:.5f}"))

# Wykres pierwszych 40 próbek testowych z 95% przedziałem ufności (± 1.96 * std)
n_show = 40
idx = np.arange(n_show)
y_true_sub = y_test[:n_show]
y_pred_sub = y_pred_bayes[:n_show]
ci_95 = 1.96 * y_std_bayes[:n_show]

plt.figure(figsize=(11, 5))
plt.errorbar(idx, y_pred_sub, yerr=ci_95, fmt="o", color="steelblue", ecolor="lightblue",
             elinewidth=2, capsize=3, label="Predykcja BayesianRidge ± 95% CI")
plt.scatter(idx, y_true_sub, color="red", s=25, zorder=5, label="Wartość rzeczywista")
plt.xlabel("Indeks próbki testowej")
plt.ylabel("Cena domu (100 tys. USD)")
plt.title("BayesianRidge: predykcje z 95% przedziałami ufności (CI)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
