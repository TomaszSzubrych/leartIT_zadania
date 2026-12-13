"""Zadanie 7: automatyczny dobór alpha przez RidgeCV na California Housing."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import RidgeCV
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

alphas = np.logspace(-4, 4, 100)
ridge_cv = RidgeCV(alphas=alphas, cv=5)
ridge_cv.fit(X_train_s, y_train)

y_pred = ridge_cv.predict(X_test_s)

print("=== RIDGECV — AUTOMATYCZNY DOBÓR ALPHA ===")
print(f"Optymalne alpha: {ridge_cv.alpha_:.4f}")
print(f"Test R²:         {r2_score(y_test, y_pred):.5f}")
print(f"Test MSE:        {mean_squared_error(y_test, y_pred):.5f}")
