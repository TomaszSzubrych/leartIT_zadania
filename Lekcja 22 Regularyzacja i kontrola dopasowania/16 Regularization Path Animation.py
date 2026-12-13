"""Zadanie 16: seria 20 wykresów słupkowych pokazujących wyłączanie cech przez Lasso (alpha 0.001 -> 10)."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import Lasso
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = fetch_california_housing()
feature_names = data.feature_names

X_train, _, y_train, _ = train_test_split(data.data, data.target, test_size=0.2, random_state=42)
X_train_s = StandardScaler().fit_transform(X_train)

# 20 kroków alpha od 0.001 do 10 w skali logarytmicznej
alphas = np.logspace(-3, 1, 20)

fig, axes = plt.subplots(4, 5, figsize=(18, 12), sharey=True)
axes = axes.ravel()

print("Krok |   alpha   | Aktywne cechy")
print("-" * 36)
for i, (ax, alpha) in enumerate(zip(axes, alphas), 1):
    model = Lasso(alpha=alpha, max_iter=10000)
    model.fit(X_train_s, y_train)
    coefs = model.coef_
    n_active = int(np.sum(np.abs(coefs) > 1e-6))
    print(f"{i:4d} | {alpha:9.5f} | {n_active}/{len(feature_names)}")

    colors = ["green" if abs(c) > 1e-6 else "lightgray" for c in coefs]
    ax.barh(feature_names, coefs, color=colors)
    ax.axvline(0, color="black", linewidth=0.7)
    ax.set_title(f"α={alpha:.4f} ({n_active} akt.)", fontsize=9)
    ax.set_xlim(-1.0, 1.0)
    ax.tick_params(axis="both", labelsize=7)
    ax.grid(axis="x", alpha=0.25)

plt.suptitle("Ścieżka regularyzacji Lasso — 20 kroków (alpha od 0.001 do 10)", fontsize=14)
plt.tight_layout()
plt.show()
