# Zadanie 8: Porównanie 3 algorytmów (kNN, Decision Tree, Random Forest) na Iris
import sys
sys.stdout.reconfigure(encoding="utf-8")

import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score

iris = load_iris()
X = iris.data
y = iris.target

# 3 algorytmy do porównania (dla kNN dodajemy standaryzację)
models = {
    "kNN (k=5)": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)),
    "Decision Tree": DecisionTreeClassifier(max_depth=4, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
}

names = []
means = []
stds = []

print("=== PORÓWNANIE 3 ALGORYTMÓW (Iris, 5-fold CV) ===")
for name, model in models.items():
    scores = cross_val_score(model, X, y, cv=5, scoring="accuracy")
    names.append(name)
    means.append(scores.mean())
    stds.append(scores.std())
    print(f"{name:15s} -> Accuracy: {scores.mean():.4f} (+/- {scores.std():.4f})")

# Wskazanie najlepszego algorytmu
best_idx = means.index(max(means))
print(f"\nNajlepszy algorytm: {names[best_idx]} (średnia accuracy = {means[best_idx]:.4f})")

# Wykres słupkowy ze słupkami błędu (errorbar)
plt.figure(figsize=(7, 4.5))
plt.bar(names, means, yerr=stds, capsize=6, color=["steelblue", "orange", "seagreen"])
plt.ylabel("Średnia accuracy (5-fold CV)")
plt.title("Porównanie kNN, Decision Tree i Random Forest (Iris)")
plt.ylim(0.85, 1.02)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()
