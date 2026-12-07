"""Zadanie 2: syntetyczne dane sprzedażowe i interpretacja wag."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(42)
n = 500
price = rng.uniform(50, 200, n)
advertising = rng.uniform(100, 5000, n)
season = rng.integers(1, 5, n)
noise = rng.normal(0, 100, n)
sales = -2 * price + 0.5 * advertising + 100 * season + 5000 + noise
X = pd.DataFrame({"cena": price, "reklama": advertising, "sezon": season})
model = LinearRegression().fit(X, sales)
print(f"Wyraz wolny: {model.intercept_:.2f} — bazowa sprzedaż przy cechach równych zero.")
for name, coef, unit in zip(X.columns, model.coef_, ["$ / jednostkę ceny", "$ / jednostkę budżetu", "$ / poziom sezonu"]):
    print(f"{name}: {coef:.4f} ({unit}); przy pozostałych cechach stałych.")
increase = 1000 * model.coef_[1]
print(f"Zwiększenie budżetu reklamowego o 1000 zwiększa oczekiwaną sprzedaż o ok. {increase:.2f}.")
