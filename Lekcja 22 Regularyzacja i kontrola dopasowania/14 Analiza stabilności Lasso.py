"""Zadanie 14: analiza stabilności selekcji cech przez Lasso (100 powtórzeń z różnymi random_state)."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import Lasso
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = fetch_california_housing()
X, y = data.data, data.target
feature_names = data.feature_names

n_runs = 100
alpha = 0.05
nonzero_counts = np.zeros(len(feature_names), dtype=int)

for seed in range(n_runs):
    X_train, _, y_train, _ = train_test_split(X, y, test_size=0.2, random_state=seed)
    scaler = StandardScaler()
    X_train_s = scaler.fit_transform(X_train)
    model = Lasso(alpha=alpha, max_iter=10000)
    model.fit(X_train_s, y_train)
    nonzero_counts += (np.abs(model.coef_) > 1e-6).astype(int)

pct_selected = (nonzero_counts / n_runs) * 100.0
df = pd.DataFrame({
    "Cecha": feature_names,
    "Liczba_wyborów": nonzero_counts,
    "Procent_%": pct_selected,
}).sort_values("Procent_%", ascending=False)

print(f"=== STABILNOŚĆ CECH W LASSO (alpha={alpha}, {n_runs} powtórzeń) ===")
print(df.to_string(index=False))

plt.figure(figsize=(9, 5))
colors = ["green" if p >= 95 else ("orange" if p >= 30 else "gray") for p in df["Procent_%"]]
plt.barh(df["Cecha"], df["Procent_%"], color=colors, alpha=0.85)
plt.xlabel("% powtórzeń, w których cecha była niezerowa")
plt.title(f"Stabilność wyboru cech przez Lasso (alpha={alpha}, 100 splitów)")
plt.xlim(0, 108)
plt.gca().invert_yaxis()
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.show()

stable = df[df["Procent_%"] >= 95]["Cecha"].tolist()
unstable = df[(df["Procent_%"] > 0) & (df["Procent_%"] < 95)]["Cecha"].tolist()
print("\nAnaliza stabilności:")
print(f"- Cechy stabilnie wybierane (>=95%): {stable}")
print(f"- Cechy niestabilne (1–94%):         {unstable}")
print("- Skorelowane lub słabsze cechy mogą raz znikać, a raz zostawać w zależności od podziału danych.")
