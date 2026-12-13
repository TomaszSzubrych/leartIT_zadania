"""Zadanie 15: wieloklasowa klasyfikacja na pełnym datasecie Iris (3 klasy)."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

iris = load_iris()
X, y = iris.data, iris.target
class_names = iris.target_names

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

# W nowszych wersjach sklearn lbfgs automatycznie stosuje regresję multinomial dla >2 klas
try:
    model = LogisticRegression(multi_class="multinomial", max_iter=1000, random_state=42)
except TypeError:
    model = LogisticRegression(max_iter=1000, random_state=42)

model.fit(X_train_s, y_train)
y_pred = model.predict(X_test_s)

print("=== CLASSIFICATION REPORT (Iris - 3 klasy) ===")
print(classification_report(y_test, y_pred, target_names=class_names))

# Confusion Matrix 3x3
cm = confusion_matrix(y_test, y_pred)
print("Confusion Matrix 3x3:")
print(cm)

# Accuracy per klasa (przekątna / suma w wierszu)
print("\nAccuracy per klasa:")
for i, name in enumerate(class_names):
    acc_cls = cm[i, i] / cm[i].sum()
    print(f"  {name:12s}: {acc_cls:.4f} ({cm[i, i]}/{cm[i].sum()})")

# Heatmapa Confusion Matrix
plt.figure(figsize=(6, 5))
sns.heatmap(
    cm, annot=True, fmt="d", cmap="Blues",
    xticklabels=class_names, yticklabels=class_names,
)
plt.xlabel("Predykcja")
plt.ylabel("Prawda")
plt.title("Confusion Matrix 3x3 — Iris (regresja logistyczna)")
plt.tight_layout()
plt.show()
