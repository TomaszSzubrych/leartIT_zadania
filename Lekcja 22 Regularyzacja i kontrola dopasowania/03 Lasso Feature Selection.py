"""Zadanie 3: Lasso Feature Selection (alpha = 0.1) na California Housing."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import Lasso
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = fetch_california_housing()
feature_names = data.feature_names

X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)

lasso = Lasso(alpha=0.1, max_iter=10000)
lasso.fit(X_train_s, y_train)

rows = []
for name, coef in zip(feature_names, lasso.coef_):
    status = "wyzerowana" if abs(coef) < 0.001 else "aktywna"
    rows.append({"Cecha": name, "Współczynnik": coef, "Status": status})

df = pd.DataFrame(rows)
print("=== LASSO FEATURE SELECTION (alpha = 0.1) ===")
print(df.to_string(index=False, float_format=lambda v: f"{v:.5f}"))

zeroed = df[df["Status"] == "wyzerowana"]["Cecha"].tolist()
active = df[df["Status"] == "aktywna"]["Cecha"].tolist()
print(f"\nAktywne cechy ({len(active)}):    {active}")
print(f"Wyzerowane cechy ({len(zeroed)}): {zeroed}")
