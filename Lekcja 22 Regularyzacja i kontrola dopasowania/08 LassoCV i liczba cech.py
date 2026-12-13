"""Zadanie 8: LassoCV na California Housing — optymalne alpha i liczba wyzerowanych cech."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import LassoCV
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = fetch_california_housing()
feature_names = data.feature_names

X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

lasso_cv = LassoCV(cv=5, max_iter=10000, random_state=42)
lasso_cv.fit(X_train_s, y_train)

y_pred = lasso_cv.predict(X_test_s)
zero_mask = np.abs(lasso_cv.coef_) < 1e-6
active_features = [name for name, is_zero in zip(feature_names, zero_mask) if not is_zero]
zeroed_features = [name for name, is_zero in zip(feature_names, zero_mask) if is_zero]

print("=== LASSOCV — CALIFORNIA HOUSING ===")
print(f"Optymalne alpha:         {lasso_cv.alpha_:.6f}")
print(f"Test R²:                 {r2_score(y_test, y_pred):.5f}")
print(f"Liczba aktywnych cech:   {len(active_features)}/{len(feature_names)}")
print(f"Liczba wyzerowanych:     {len(zeroed_features)}/{len(feature_names)}")
print(f"Aktywne cechy:           {active_features}")
print(f"Wyzerowane cechy:        {zeroed_features}")
