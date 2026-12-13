"""Zadanie 8: model z i bez standaryzacji — accuracy, czas treningu, liczba iteracji i współczynniki."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import time
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42, stratify=data.target)
scaler = StandardScaler()
variants = {
    "surowe": (X_train, X_test),
    "standaryzowane": (scaler.fit_transform(X_train), scaler.transform(X_test)),
}
print("Zakres skal cech (surowe):", f"{X_train.std(axis=0).min():.4f} … {X_train.std(axis=0).max():.1f} (odch. std.)")

rows, coefs = [], {}
for name, (Xtr, Xte) in variants.items():
    times = []
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always", ConvergenceWarning)
        for _ in range(5):  # kilka powtórzeń — stabilniejszy pomiar czasu
            start = time.perf_counter()
            model = LogisticRegression(max_iter=1000, random_state=42).fit(Xtr, y_train)
            times.append(time.perf_counter() - start)
    converged = not any(issubclass(w.category, ConvergenceWarning) for w in caught)
    rows.append({"dane": name, "accuracy": accuracy_score(y_test, model.predict(Xte)),
                 "czas_ms (mediana)": np.median(times) * 1000, "iteracje": int(model.n_iter_[0]),
                 "zbieżny": converged, "max|coef|": np.abs(model.coef_).max()})
    coefs[name] = model.coef_[0]

print("\n" + pd.DataFrame(rows).to_string(index=False, float_format=lambda v: f"{v:.4f}"))

fig, ax = plt.subplots(1, 2, figsize=(13, 5), sharey=True)
order = np.argsort(np.abs(coefs["standaryzowane"]))
for a, name in zip(ax, coefs):
    a.barh(np.array(data.feature_names)[order], coefs[name][order],
           color=np.where(coefs[name][order] > 0, "tab:green", "tab:red"))
    a.axvline(0, color="black", lw=.8); a.set_title(f"Współczynniki — dane {name}")
fig.tight_layout(); plt.show()
print("\nWnioski: bez standaryzacji solver potrzebuje dużo więcej iteracji (lub nie osiąga zbieżności),"
      " a współczynniki zależą od jednostek cech, więc nie da się porównywać ich ważności."
      " Po standaryzacji trening jest szybszy, a wagi są porównywalne między cechami.")
