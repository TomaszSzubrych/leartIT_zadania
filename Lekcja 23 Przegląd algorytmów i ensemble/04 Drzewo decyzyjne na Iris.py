# Zadanie 4: Drzewo decyzyjne na Iris (max_depth=4, bez standaryzacji)
import sys
sys.stdout.reconfigure(encoding="utf-8")

import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score

# Wczytanie danych (drzewa nie wymagają standaryzacji)
iris = load_iris()
X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Trening drzewa decyzyjnego
tree = DecisionTreeClassifier(max_depth=4, random_state=42)
tree.fit(X_train, y_train)

y_pred = tree.predict(X_test)
print(f"Accuracy na zbiorze testowym: {accuracy_score(y_test, y_pred):.4f}\n")

# Wyświetlenie reguł drzewa jako tekst
print("Struktura drzewa:")
print(export_text(tree, feature_names=iris.feature_names))

# Wykres ważności cech
importances = tree.feature_importances_
plt.figure(figsize=(8, 4))
plt.barh(iris.feature_names, importances, color="steelblue")
plt.xlabel("Ważność cechy (Feature Importance)")
plt.title("Ważność cech — Drzewo decyzyjne (Iris, max_depth=4)")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.show()
