"""Zadanie 9: ElasticNet z alpha=0.1 i różnymi wartościami l1_ratio na California Housing."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import ElasticNet
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = fetch_california_housing()
X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

l1_ratios = [0.0, 0.25, 0.5, 0.75, 1.0]
rows = []

warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=ConvergenceWarning)

for ratio in l1_ratios:
    model = ElasticNet(alpha=0.1, l1_ratio=ratio, max_iter=10000, random_state=42)
    model.fit(X_train_s, y_train)
    y_pred = model.predict(X_test_s)
    n_nonzero = int(np.sum(np.abs(model.coef_) > 1e-6))
    rows.append({
        "l1_ratio": ratio,
        "Test R²": r2_score(y_test, y_pred),
        "Niezerowe cechy": n_nonzero,
    })

df = pd.DataFrame(rows)
print("=== ELASTICNET (alpha = 0.1) — RÓŻNE L1_RATIO ===")
print(df.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

best_row = df.loc[df["Test R²"].idxmax()]
print(f"\nNajlepsze l1_ratio wg Test R²: {best_row['l1_ratio']} (R² = {best_row['Test R²']:.4f})")

# Wykres słupkowy porównujący Test R² i liczbę niezerowych cech
fig, ax1 = plt.subplots(figsize=(9, 4.5))
x = np.arange(len(df))
width = 0.35

ax1.bar(x - width / 2, df["Test R²"], width, color="steelblue", label="Test R²")
ax1.set_ylabel("Test R²", color="steelblue")
ax1.set_ylim(0, 0.8)
ax1.set_xticks(x)
ax1.set_xticklabels([f"l1={r}" for r in l1_ratios])

ax2 = ax1.twinx()
ax2.bar(x + width / 2, df["Niezerowe cechy"], width, color="darkorange", alpha=0.8, label="Niezerowe cechy")
ax2.set_ylabel("Liczba niezerowych cech", color="darkorange")
ax2.set_ylim(0, 10)

plt.title("ElasticNet (alpha=0.1): Test R² vs liczba niezerowych cech")
ax1.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

print("\nWnioski:")
print("- Wraz ze wzrostem l1_ratio (więcej kary L1) model zeruje coraz więcej cech.")
print("- Przy alpha=0.1 czysta kara L2 (l1_ratio=0) zachowuje wszystkie cechy i daje najwyższe R².")
print("- Większe l1_ratio upraszcza model kosztem niewielkiego spadku R².")
