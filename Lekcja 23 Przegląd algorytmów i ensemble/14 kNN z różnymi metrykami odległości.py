# Zadanie 14: kNN z różnymi metrykami odległości (euclidean, manhattan, chebyshev, minkowski p=3)
import sys
sys.stdout.reconfigure(encoding="utf-8")

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import cross_val_score

# Wczytanie i standaryzacja Breast Cancer
cancer = load_breast_cancer()
X_scaled = StandardScaler().fit_transform(cancer.data)
y = cancer.target

metrics = [
    ("euclidean", {"metric": "euclidean"}),
    ("manhattan", {"metric": "manhattan"}),
    ("chebyshev", {"metric": "chebyshev"}),
    ("minkowski (p=3)", {"metric": "minkowski", "p": 3}),
]

k_values = list(range(1, 21))
best_overall = ("", 0, 0.0)

plt.figure(figsize=(10, 6))

print("=== NAJLEPSZE K DLA KAŻDEJ METRYKI (Breast Cancer, 5-fold CV) ===")
for name, params in metrics:
    scores_list = []
    for k in k_values:
        knn = KNeighborsClassifier(n_neighbors=k, **params)
        acc = cross_val_score(knn, X_scaled, y, cv=5, scoring="accuracy").mean()
        scores_list.append(acc)

    best_idx = int(np.argmax(scores_list))
    best_k = k_values[best_idx]
    best_acc = scores_list[best_idx]
    print(f"{name:18s} -> optymalne k = {best_k:2d}, accuracy = {best_acc:.4f}")

    if best_acc > best_overall[2]:
        best_overall = (name, best_k, best_acc)

    plt.plot(k_values, scores_list, marker="o", label=f"{name} (best k={best_k})")

print(f"\nNajlepsza kombinacja: metryka = {best_overall[0]}, k = {best_overall[1]}, accuracy = {best_overall[2]:.4f}")

plt.xlabel("Liczba sąsiadów (k)")
plt.ylabel("Accuracy (5-fold CV)")
plt.title("kNN: porównanie metryk odległości dla k = 1..20 (Breast Cancer)")
plt.xticks(k_values)
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
