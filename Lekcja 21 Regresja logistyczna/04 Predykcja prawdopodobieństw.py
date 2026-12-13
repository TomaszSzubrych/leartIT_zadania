"""Zadanie 4: predict_proba() dla modelu z zadania 2 — histogram i obserwacje niepewne."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

iris = load_iris()
mask = iris.target < 2
X, y = iris.data[mask], iris.target[mask]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
scaler = StandardScaler()
model = LogisticRegression(max_iter=1000, random_state=42).fit(scaler.fit_transform(X_train), y_train)

# Kolumna 0: P(y=0), kolumna 1: P(y=1); w każdym wierszu suma = 1.
proba = model.predict_proba(scaler.transform(X_test))
p1 = proba[:, 1]
assert np.allclose(proba.sum(axis=1), 1)
print("Pierwsze 5 wierszy predict_proba():\n", np.round(proba[:5], 4))

fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(p1[y_test == 0], bins=10, range=(0, 1), alpha=.7, color="tab:red", label="prawdziwa klasa 0 (setosa)")
ax.hist(p1[y_test == 1], bins=10, range=(0, 1), alpha=.7, color="tab:green", label="prawdziwa klasa 1 (versicolor)")
ax.axvline(.5, color="black", ls="--", label="próg 0.5")
ax.set(xlabel="P(y=1)", ylabel="liczba obserwacji", title="Rozkład prawdopodobieństw per klasa (test)")
ax.legend(); fig.tight_layout(); plt.show()

# Obserwacje niepewne: |P(y=1) − 0.5| < 0.1.
uncertain = np.where(np.abs(p1 - .5) < .1)[0]
print(f"\nObserwacje niepewne (0.4 < P < 0.6): {len(uncertain)}")
for i in uncertain:
    print(f"  indeks {i}: P(y=1)={p1[i]:.4f}, prawda={y_test[i]}")
closest = np.argsort(np.abs(p1 - .5))[:3]
print("Trzy obserwacje najbliższe progu 0.5:")
for i in closest:
    print(f"  indeks {i}: P(y=1)={p1[i]:.4f}, prawda={y_test[i]}, cechy={X_test[i]}")
print("Wniosek: klasy są dobrze rozdzielone — model jest pewny niemal wszystkich decyzji;"
      " najmniej pewne są kwiaty o pośrednich wymiarach płatków.")
