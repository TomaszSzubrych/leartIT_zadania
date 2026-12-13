"""Zadanie 5: krzywa ROC i AUC dla modelu z zadania 2, z przekątną losowego klasyfikatora."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import auc, roc_auc_score, roc_curve
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

iris = load_iris()
mask = iris.target < 2
X, y = iris.data[mask], iris.target[mask]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
scaler = StandardScaler()
model = LogisticRegression(max_iter=1000, random_state=42).fit(scaler.fit_transform(X_train), y_train)
p1 = model.predict_proba(scaler.transform(X_test))[:, 1]

fpr, tpr, thresholds = roc_curve(y_test, p1)
roc_auc = auc(fpr, tpr)
assert abs(roc_auc - roc_auc_score(y_test, p1)) < 1e-12
print(f"AUC = {roc_auc:.4f}")
print("Punkty krzywej (FPR, TPR, próg):")
for f, t, th in zip(fpr, tpr, thresholds):
    print(f"  FPR={f:.2f}  TPR={t:.2f}  próg={th:.4f}")

plt.figure(figsize=(6, 5))
plt.plot(fpr, tpr, lw=2, label=f"Regresja logistyczna (AUC = {roc_auc:.3f})")
plt.plot([0, 1], [0, 1], "r--", label="Losowy klasyfikator (AUC = 0.5)")
plt.xlabel("False Positive Rate"); plt.ylabel("True Positive Rate (Recall)")
plt.title("Krzywa ROC — Iris (0 vs 1)"); plt.legend(loc="lower right"); plt.grid(alpha=.3)
plt.tight_layout(); plt.show()
print("Wniosek: AUC = 1 oznacza, że każda obserwacja klasy 1 dostaje wyższe P niż każda z klasy 0.")
