# Zadanie 2: Wybór optymalnego k (1-20) dla kNN na Iris z walidacją krzyżową (cv=5)
import sys
sys.stdout.reconfigure(encoding="utf-8")

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import cross_val_score

# Wczytanie i standaryzacja danych
iris = load_iris()
scaler = StandardScaler()
X_scaled = scaler.fit_transform(iris.data)
y = iris.target

# Testujemy k od 1 do 20
k_values = list(range(1, 21))
mean_scores = []

for k in k_values:
    knn = KNeighborsClassifier(n_neighbors=k)
    scores = cross_val_score(knn, X_scaled, y, cv=5, scoring="accuracy")
    mean_scores.append(scores.mean())
    print(f"k = {k:2d} -> średnia accuracy = {scores.mean():.4f}")

# Szukamy najlepszego k
best_idx = np.argmax(mean_scores)
best_k = k_values[best_idx]
best_acc = mean_scores[best_idx]
print(f"\nOptymalne k = {best_k} (accuracy = {best_acc:.4f})")

# Wykres accuracy vs k
plt.figure(figsize=(8, 5))
plt.plot(k_values, mean_scores, marker="o")
plt.axvline(x=best_k, color="red", linestyle="--", label=f"Najlepsze k = {best_k}")
plt.xlabel("Liczba sąsiadów (k)")
plt.ylabel("Średnia accuracy (5-fold CV)")
plt.title("Dobór optymalnego k dla kNN (Iris)")
plt.xticks(k_values)
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
