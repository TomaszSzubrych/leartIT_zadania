"""Zadanie 16: walidacja krzyżowa (StratifiedKFold 5-fold) na datasecie Breast Cancer."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

data = load_breast_cancer()
X, y = data.data, data.target

pipe = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=42))
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

# cross_val_score dla pojedynczej metryki (accuracy)
acc_scores = cross_val_score(pipe, X, y, cv=cv, scoring="accuracy")
print(f"cross_val_score (accuracy): {acc_scores.round(4)}")
print(f"Średnia ± std: {acc_scores.mean():.4f} ± {acc_scores.std():.4f}\n")

# cross_validate dla kilku metryk jednocześnie
scoring = ["accuracy", "precision", "recall", "f1"]
cv_res = cross_validate(pipe, X, y, cv=cv, scoring=scoring)

rows = []
scores_for_plot = {}
for metric in scoring:
    vals = cv_res[f"test_{metric}"]
    scores_for_plot[metric] = vals
    rows.append({
        "Metryka": metric,
        "Mean": vals.mean(),
        "Std": vals.std(),
        "Min": vals.min(),
        "Max": vals.max(),
    })

df = pd.DataFrame(rows)
print("=== WYNIKI 5-FOLD STRATIFIED CV (Breast Cancer) ===")
print(df.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

# Boxplot metryk z CV
plt.figure(figsize=(8, 4.5))
plt.boxplot(scores_for_plot.values(), tick_labels=scores_for_plot.keys())
plt.ylabel("Wartość metryki")
plt.title("Rozkład metryk z 5-fold Stratified Cross-Validation")
plt.ylim(0.9, 1.01)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()
