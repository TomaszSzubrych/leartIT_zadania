"""Zadanie 2: regresja logistyczna na Iris (tylko klasy 0 i 1) — accuracy, precision, recall."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

iris = load_iris()
mask = iris.target < 2  # setosa (0) vs versicolor (1)
X, y = iris.data[mask], iris.target[mask]
print(f"Dane: {X.shape[0]} obserwacji, {X.shape[1]} cechy; rozkład klas: {np.bincount(y)}")

# Podział 80/20 ze stratyfikacją — proporcje klas identyczne w train i test.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)  # fit tylko na train (brak data leakage)
X_test_s = scaler.transform(X_test)

model = LogisticRegression(max_iter=1000, random_state=42).fit(X_train_s, y_train)
y_pred = model.predict(X_test_s)

print(f"Train: {len(y_train)}  Test: {len(y_test)}")
print(f"Accuracy:  {accuracy_score(y_test, y_pred):.4f}")
print(f"Precision: {precision_score(y_test, y_pred):.4f}")
print(f"Recall:    {recall_score(y_test, y_pred):.4f}")
print("Wniosek: klasy setosa i versicolor są liniowo separowalne, więc model osiąga wynik idealny.")
