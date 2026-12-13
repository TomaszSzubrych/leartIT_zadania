"""Zadanie 2: Ridge Regression na California Housing dla różnych wartości alpha."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = fetch_california_housing()
X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

alphas = [0.01, 0.1, 1, 10, 100]
rows = []
for alpha in alphas:
    model = Ridge(alpha=alpha)
    model.fit(X_train_s, y_train)
    train_pred = model.predict(X_train_s)
    test_pred = model.predict(X_test_s)
    rows.append({
        "alpha": alpha,
        "Train R²": r2_score(y_train, train_pred),
        "Test R²": r2_score(y_test, test_pred),
        "Test MSE": mean_squared_error(y_test, test_pred),
    })

results_df = pd.DataFrame(rows)
print("=== RIDGE REGRESSION — CALIFORNIA HOUSING ===")
print(results_df.to_string(index=False, float_format=lambda v: f"{v:.5f}"))
