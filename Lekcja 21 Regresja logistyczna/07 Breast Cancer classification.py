"""Zadanie 7: Breast Cancer — split → scale → train → predict, classification report i heatmapa CM."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = load_breast_cancer()
X, y = data.data, data.target  # 0 = złośliwy, 1 = łagodny
print(f"Dane: {X.shape}; klasy: złośliwy={np.sum(y == 0)}, łagodny={np.sum(y == 1)}")

# 1. split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
# 2. scale (fit tylko na train)
scaler = StandardScaler()
X_train_s, X_test_s = scaler.fit_transform(X_train), scaler.transform(X_test)
# 3. train
model = LogisticRegression(max_iter=1000, random_state=42).fit(X_train_s, y_train)
# 4. predict
y_pred = model.predict(X_test_s)

names = ["Złośliwy", "Łagodny"]
print("\nClassification report:")
print(classification_report(y_test, y_pred, target_names=names, digits=4))

cm = confusion_matrix(y_test, y_pred)
tn, fp, fn, tp = cm.ravel()
print(f"Złośliwe uznane za łagodne (najgroźniejszy błąd): {fp}; łagodne uznane za złośliwe: {fn}")
plt.figure(figsize=(5, 4))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=names, yticklabels=names)
plt.xlabel("Predykcja"); plt.ylabel("Prawda"); plt.title("Confusion Matrix — Breast Cancer")
plt.tight_layout(); plt.show()
