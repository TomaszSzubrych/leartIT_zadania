"""Zadanie 11: krzywe uczenia i diagnoza bias/variance."""
import numpy as np
import sys
sys.stdout.reconfigure(encoding="utf-8")
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import learning_curve, KFold
from sklearn.datasets import fetch_california_housing
import pandas as pd

def california_data():
    dataset = fetch_california_housing()
    return pd.DataFrame(dataset.data, columns=dataset.feature_names), pd.Series(dataset.target, name="MedHouseVal")


X, y = california_data()
rng = np.random.default_rng(42)
idx = rng.choice(len(y), size=6000, replace=False)
X, y = X.iloc[idx], y.iloc[idx]
sizes, train_scores, val_scores = learning_curve(LinearRegression(), X, y, train_sizes=np.linspace(.15, 1, 7), cv=KFold(5, shuffle=True, random_state=42), scoring="r2", n_jobs=-1)
tr, va = train_scores.mean(axis=1), val_scores.mean(axis=1)
plt.plot(sizes, tr, "o-", label="train R²"); plt.plot(sizes, va, "o-", label="validation R²")
plt.fill_between(sizes, va-val_scores.std(axis=1), va+val_scores.std(axis=1), alpha=.15)
plt.xlabel("liczba obserwacji"); plt.ylabel("R²"); plt.title("Learning curves: LinearRegression"); plt.legend(); plt.tight_layout(); plt.show()
print(f"Końcowe train R²={tr[-1]:.3f}, validation R²={va[-1]:.3f}.")
if va[-1] < .5 and abs(tr[-1]-va[-1]) < .05:
    print("Diagnoza: underfitting; poprawić cechy lub wybrać nieliniowy model.")
elif tr[-1]-va[-1] > .1:
    print("Diagnoza: overfitting; zebrać więcej danych lub ograniczyć złożoność.")
else:
    print("Diagnoza: wyniki train i validation są zbliżone; głównym ograniczeniem może być prostota modelu.")
