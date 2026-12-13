"""Zadanie 17: porównanie klasyfikatorów na datasecie Breast Cancer."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

data = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42, stratify=data.target
)

models = {
    "LogisticRegression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=42)),
    "DecisionTree": DecisionTreeClassifier(random_state=42),
    "RandomForest": RandomForestClassifier(n_estimators=100, random_state=42),
    "KNN (k=5)": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)),
}

rows = []
for name, model in models.items():
    start = time.perf_counter()
    model.fit(X_train, y_train)
    train_time = time.perf_counter() - start

    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]

    rows.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, y_pred),
        "F1": f1_score(y_test, y_pred),
        "AUC": roc_auc_score(y_test, y_proba),
        "Czas_ms": train_time * 1000,
    })

ranking = pd.DataFrame(rows).sort_values("AUC", ascending=False)
print("=== RANKING KLASYFIKATORÓW (Breast Cancer) ===")
print(ranking.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

# Wykres słupkowy porównujący Accuracy, F1 i AUC
x = np.arange(len(ranking))
width = 0.25

plt.figure(figsize=(10, 5))
plt.bar(x - width, ranking["Accuracy"], width, label="Accuracy")
plt.bar(x, ranking["F1"], width, label="F1")
plt.bar(x + width, ranking["AUC"], width, label="AUC")
plt.xticks(x, ranking["Model"])
plt.ylabel("Wynik")
plt.ylim(0.85, 1.02)
plt.title("Porównanie klasyfikatorów na datasecie Breast Cancer")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

print("\nWnioski — kiedy używać którego modelu:")
print("- LogisticRegression: bardzo szybka, prosta, interpretowalna, świetna jako baseline na danych liniowo separowalnych.")
print("- DecisionTree: łatwe do wizualizacji, ale pojedyncze drzewo łatwo się przeucza.")
print("- RandomForest: wysoka jakość i odporność na overfitting, ale wolniejszy trening niż regresja logistyczna.")
print("- KNN: bez etapu uczenia parametrów, ale wymaga skalowania i jest wolniejszy w predykcji przy dużych danych.")
