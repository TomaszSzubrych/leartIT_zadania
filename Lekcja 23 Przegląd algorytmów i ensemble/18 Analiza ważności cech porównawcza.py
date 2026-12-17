# Zadanie 18: Porównawcza analiza ważności cech (Random Forest, Gradient Boosting, Logistic Regression)
import sys
sys.stdout.reconfigure(encoding="utf-8")

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression

cancer = load_breast_cancer()
feature_names = cancer.feature_names
X_train, X_test, y_train, y_test = train_test_split(
    cancer.data, cancer.target, test_size=0.2, random_state=42, stratify=cancer.target
)

# 1. Random Forest
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
imp_rf = rf.feature_importances_

# 2. Gradient Boosting
gb = GradientBoostingClassifier(n_estimators=100, random_state=42)
gb.fit(X_train, y_train)
imp_gb = gb.feature_importances_

# 3. Logistic Regression (po standaryzacji)
scaler = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
lr = LogisticRegression(max_iter=1000, random_state=42)
lr.fit(X_train_sc, y_train)
imp_lr = np.abs(lr.coef_[0])

# Tabela ważności i korelacja Spearmana między rankingami
imp_df = pd.DataFrame({
    "RandomForest": imp_rf,
    "GradientBoosting": imp_gb,
    "LogisticRegression": imp_lr,
}, index=feature_names)

print("=== KORELACJA SPEARMANA MIĘDZY RANKINGAMI CECH ===")
print(imp_df.corr(method="spearman").round(4))

# Wspólne cechy w Top 10 wszystkich 3 metod
top10_rf = set(imp_df["RandomForest"].nlargest(10).index)
top10_gb = set(imp_df["GradientBoosting"].nlargest(10).index)
top10_lr = set(imp_df["LogisticRegression"].nlargest(10).index)
common_top = sorted(top10_rf & top10_gb & top10_lr)

print(f"\nCechy obecne w Top 10 WSZYSTKICH 3 metod ({len(common_top)}):")
for feat in common_top:
    print(" -", feat)

# 3 wykresy obok siebie (subplots 1x3) z Top 10 cech
fig, axes = plt.subplots(1, 3, figsize=(18, 5))
titles = ["Random Forest", "Gradient Boosting", "Logistic Regression (|coef|)"]
cols = ["RandomForest", "GradientBoosting", "LogisticRegression"]
colors = ["seagreen", "darkorange", "steelblue"]

for ax, col, title, color in zip(axes, cols, titles, colors):
    top10 = imp_df[col].nlargest(10).sort_values()
    ax.barh(top10.index, top10.values, color=color)
    ax.set_title(f"Top 10 — {title}")
    ax.set_xlabel("Ważność")
    ax.grid(axis="x", alpha=0.3)

plt.tight_layout()
plt.show()
