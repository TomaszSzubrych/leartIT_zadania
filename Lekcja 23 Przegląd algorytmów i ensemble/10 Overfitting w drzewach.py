# Zadanie 10: Overfitting w drzewach decyzyjnych (max_depth 1-20) vs Random Forest
import sys
sys.stdout.reconfigure(encoding="utf-8")

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

# Wczytanie i podział danych
cancer = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    cancer.data, cancer.target, test_size=0.2, random_state=42, stratify=cancer.target
)

depths = list(range(1, 21))
train_accs = []
test_accs = []

for d in depths:
    dt = DecisionTreeClassifier(max_depth=d, random_state=42)
    dt.fit(X_train, y_train)
    train_accs.append(dt.score(X_train, y_train))
    test_accs.append(dt.score(X_test, y_test))

# Wynik Random Forest (100 drzew) jako punkt odniesienia
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
rf_test_acc = rf.score(X_test, y_test)

# Optymalna głębokość drzewa (najlepsza accuracy na zbiorze testowym)
best_idx = int(np.argmax(test_accs))
best_depth = depths[best_idx]
print(f"Optymalna głębokość drzewa: max_depth = {best_depth} (test accuracy = {test_accs[best_idx]:.4f})")
print(f"Random Forest (100 drzew) test accuracy = {rf_test_acc:.4f}")

# Wykres
plt.figure(figsize=(9, 5))
plt.plot(depths, train_accs, "o-", label="Decision Tree — Train")
plt.plot(depths, test_accs, "s-", label="Decision Tree — Test")
plt.axhline(rf_test_acc, color="green", linestyle="--", linewidth=2, label=f"Random Forest (100 drzew) = {rf_test_acc:.3f}")
plt.axvline(best_depth, color="red", linestyle=":", label=f"Optymalne max_depth = {best_depth}")
plt.xlabel("Głębokość drzewa (max_depth)")
plt.ylabel("Accuracy")
plt.title("Overfitting w drzewach decyzyjnych vs Random Forest (Breast Cancer)")
plt.xticks(depths)
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

print("\nWniosek:")
print("Dla dużych głębokości drzewo osiąga 1.0 na train, ale nie poprawia wyniku na test (overfitting).")
print("Random Forest uśrednia wiele drzew, więc zazwyczaj osiąga stabilniejszy i lepszy wynik na zbiorze testowym.")
