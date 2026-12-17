# Zadanie 13: Pełny benchmark 6 algorytmów na 3 datasetach (Iris, Breast Cancer, Wine)
import sys
sys.stdout.reconfigure(encoding="utf-8")

import time
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris, load_breast_cancer, load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression

datasets = {
    "Iris": load_iris(),
    "Breast Cancer": load_breast_cancer(),
    "Wine": load_wine(),
}

models = {
    "kNN": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)),
    "SVM": make_pipeline(StandardScaler(), SVC(kernel="rbf", random_state=42)),
    "Decision Tree": DecisionTreeClassifier(max_depth=5, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    "Gradient Boosting": GradientBoostingClassifier(n_estimators=100, random_state=42),
    "Logistic Regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=42)),
}

# Zbieranie wyników do tabeli
acc_table = pd.DataFrame(index=models.keys(), columns=datasets.keys(), dtype=float)
time_rows = []

for ds_name, ds in datasets.items():
    X, y = ds.data, ds.target
    for m_name, model in models.items():
        start = time.perf_counter()
        scores = cross_val_score(model, X, y, cv=5, scoring="accuracy")
        elapsed = time.perf_counter() - start
        acc_table.loc[m_name, ds_name] = scores.mean()
        time_rows.append({
            "Dataset": ds_name,
            "Algorytm": m_name,
            "Accuracy (CV)": scores.mean(),
            "Czas (s)": elapsed,
        })

print("=== TABELA ACCURACY (5-fold CV) ===")
print(acc_table.round(4))

print("\n=== NAJLEPSZY ALGORYTM PER DATASET ===")
for ds_name in datasets.keys():
    best_alg = acc_table[ds_name].idxmax()
    best_val = acc_table[ds_name].max()
    print(f"  {ds_name:15s} -> {best_alg} (accuracy = {best_val:.4f})")

# Heatmapa wyników (algorytmy x datasety)
plt.figure(figsize=(8, 5))
sns.heatmap(acc_table, annot=True, fmt=".4f", cmap="YlGnBu", vmin=0.85, vmax=1.0)
plt.title("Porównanie 6 algorytmów na 3 datasetach (5-fold CV Accuracy)")
plt.tight_layout()
plt.show()
