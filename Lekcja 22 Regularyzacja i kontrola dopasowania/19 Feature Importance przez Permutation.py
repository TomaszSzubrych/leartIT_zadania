"""Zadanie 19: Feature Importance przez Permutation vs współczynniki dla Ridge i Lasso."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LassoCV, RidgeCV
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

# Modele z optymalnymi hiperparametrami
ridge = RidgeCV(alphas=np.logspace(-3, 3, 50), cv=5).fit(X_train_s, y_train)
lasso = LassoCV(cv=5, max_iter=10000, random_state=42).fit(X_train_s, y_train)

# Permutation importance na zbiorze testowym (n_repeats=10)
perm_ridge = permutation_importance(ridge, X_test_s, y_test, n_repeats=10, random_state=42, scoring="r2")
perm_lasso = permutation_importance(lasso, X_test_s, y_test, n_repeats=10, random_state=42, scoring="r2")

df = pd.DataFrame({
    "Cecha": feature_names,
    "|Ridge_coef|": np.abs(ridge.coef_),
    "Ridge_perm": perm_ridge.importances_mean,
    "|Lasso_coef|": np.abs(lasso.coef_),
    "Lasso_perm": perm_lasso.importances_mean,
}).sort_values("Ridge_perm", ascending=False)

print("=== RANKING CECH: WSPÓŁCZYNNIKI VS PERMUTATION IMPORTANCE ===")
print(df.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

# Dwa wykresy porównujące oba podejścia dla Ridge i Lasso
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

order_r = np.argsort(perm_ridge.importances_mean)
ax1.barh([feature_names[i] for i in order_r], perm_ridge.importances_mean[order_r],
         xerr=perm_ridge.importances_std[order_r], color="steelblue", alpha=0.8)
ax1.set_title(f"Ridge (α={ridge.alpha_:.2f}) — Permutation Importance")
ax1.set_xlabel("Spadek R² po permutacji cechy")
ax1.grid(axis="x", alpha=0.3)

order_l = np.argsort(perm_lasso.importances_mean)
ax2.barh([feature_names[i] for i in order_l], perm_lasso.importances_mean[order_l],
         xerr=perm_lasso.importances_std[order_l], color="seagreen", alpha=0.8)
ax2.set_title(f"Lasso (α={lasso.alpha_:.4f}) — Permutation Importance")
ax2.set_xlabel("Spadek R² po permutacji cechy")
ax2.grid(axis="x", alpha=0.3)

plt.tight_layout()
plt.show()

print("\nAnaliza:")
print("- Same współczynniki modelu liniowego bywają wrażliwe na współliniowość (np. Latitude i Longitude).")
print("- Permutation importance mierzy realny spadek jakości (R²) na zbiorze testowym po wymieszaniu cechy,")
print("  dlatego lepiej odzwierciedla praktyczny wpływ cechy na predykcję.")
