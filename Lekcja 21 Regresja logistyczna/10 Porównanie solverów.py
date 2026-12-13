"""Zadanie 10: porównanie solverów 'lbfgs', 'liblinear', 'saga' — czas treningu i accuracy."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import time
import warnings
import numpy as np
import pandas as pd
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
X_train_s, X_test_s = scaler.fit_transform(X_train), scaler.transform(X_test)

rows = []
for solver in ["lbfgs", "liblinear", "saga"]:
    times = []
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always", ConvergenceWarning)
        for _ in range(20):  # 20 powtórzeń, raportujemy medianę
            start = time.perf_counter()
            model = LogisticRegression(solver=solver, max_iter=1000, random_state=42).fit(X_train_s, y_train)
            times.append(time.perf_counter() - start)
    rows.append({"solver": solver, "czas_ms": np.median(times) * 1000,
                 "accuracy": accuracy_score(y_test, model.predict(X_test_s)),
                 "iteracje": int(np.max(model.n_iter_)),
                 "zbieżny": not any(issubclass(w.category, ConvergenceWarning) for w in caught)})

table = pd.DataFrame(rows).sort_values("czas_ms")
print("solver | czas | accuracy  (dane standaryzowane, mediana z 20 uruchomień)\n")
print(table.to_string(index=False, float_format=lambda v: f"{v:.4f}"))
print("""
Wnioski — kiedy który solver:
- lbfgs (domyślny): uniwersalny wybór dla małych i średnich zbiorów, obsługuje multinomial i L2.
- liblinear: bardzo szybki na małych zbiorach binarnych, obsługuje L1/L2; wieloklasowość tylko one-vs-rest.
- saga: stochastyczny — opłaca się dla dużych zbiorów (wiele próbek/cech, dane rzadkie), obsługuje
  L1/L2/elasticnet; wymaga standaryzacji i zwykle więcej iteracji, na małych danych bywa najwolniejszy.
Na Breast Cancer wszystkie solvery dają praktycznie tę samą accuracy — różnią się głównie czasem.""")
