"""Zadanie 13: interakcje, transformacje i bins dla California Housing."""
import numpy as np
import sys
sys.stdout.reconfigure(encoding="utf-8")
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
from sklearn.datasets import fetch_california_housing
import pandas as pd

def california_data():
    dataset = fetch_california_housing()
    return pd.DataFrame(dataset.data, columns=dataset.feature_names), pd.Series(dataset.target, name="MedHouseVal")


X, y = california_data()
engineered = X.copy()
engineered["MedInc_x_AveRooms"] = X.MedInc * X.AveRooms
engineered["Log_AveOccup"] = np.log1p(X.AveOccup.clip(lower=0))
engineered["Sqrt_AveRooms"] = np.sqrt(X.AveRooms.clip(lower=0))
engineered["MedInc_bin"] = pd.qcut(X.MedInc, q=5, labels=False, duplicates="drop").astype(float)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, random_state=42)
Xe_train, Xe_test, ye_train, ye_test = train_test_split(engineered, y, test_size=.2, random_state=42)
base = LinearRegression().fit(X_train, y_train)
full = LinearRegression().fit(Xe_train, ye_train)
base_r2, full_r2 = r2_score(y_test, base.predict(X_test)), r2_score(ye_test, full.predict(Xe_test))
print("Nowe cechy:", list(engineered.columns.difference(X.columns)))
print(f"R² bazowy={base_r2:.4f}; po engineering={full_r2:.4f}; zmiana bezwzględna={full_r2-base_r2:+.4f} ({(full_r2/base_r2-1)*100:+.2f}%).")
single = []
for name in engineered.columns.difference(X.columns):
    candidate = X.join(engineered[[name]])
    xt, xv, yt, yv = train_test_split(candidate, y, test_size=.2, random_state=42)
    score = r2_score(yv, LinearRegression().fit(xt, yt).predict(xv))
    single.append((name, score-base_r2))
print("Wkład pojedynczych nowych cech:\n" + "\n".join(f"{name}: ΔR²={delta:+.5f}" for name, delta in sorted(single, key=lambda row: row[1], reverse=True)))
if full_r2 < base_r2*1.05:
    print("Wymagany w PDF wzrost o 5% nie został osiągnięty; raportuję rzeczywisty wynik.")
