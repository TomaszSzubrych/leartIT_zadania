"""Zadanie 3: Confusion Matrix dla modelu z zadania 2 (heatmapa + ręczne TN, FP, FN, TP)."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Model identyczny jak w zadaniu 2.
iris = load_iris()
mask = iris.target < 2
X, y = iris.data[mask], iris.target[mask]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
scaler = StandardScaler()
model = LogisticRegression(max_iter=1000, random_state=42).fit(scaler.fit_transform(X_train), y_train)
y_pred = model.predict(scaler.transform(X_test))

cm = confusion_matrix(y_test, y_pred)
print("Confusion Matrix (sklearn):\n", cm)

# Ręczne zliczanie komórek macierzy pomyłek.
tn = int(np.sum((y_test == 0) & (y_pred == 0)))
fp = int(np.sum((y_test == 0) & (y_pred == 1)))
fn = int(np.sum((y_test == 1) & (y_pred == 0)))
tp = int(np.sum((y_test == 1) & (y_pred == 1)))
print(f"\nRęcznie: TN={tn}, FP={fp}, FN={fn}, TP={tp}")
assert (tn, fp, fn, tp) == tuple(cm.ravel()), "Ręczne zliczenie różni się od sklearn!"
print("Zgodność z confusion_matrix(...).ravel() ✔")

labels = ["setosa (0)", "versicolor (1)"]
plt.figure(figsize=(5, 4))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=labels, yticklabels=labels)
plt.xlabel("Predykcja"); plt.ylabel("Prawda"); plt.title("Confusion Matrix — Iris (0 vs 1)")
plt.tight_layout(); plt.show()
