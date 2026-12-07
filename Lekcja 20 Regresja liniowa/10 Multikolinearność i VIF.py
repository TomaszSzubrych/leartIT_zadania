"""Zadanie 10: VIF, usunięcie najbardziej skorelowanej cechy, porównanie R²."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
from lesson20_common import california_data, vif_table

X, y = california_data()
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, random_state=42)
before = vif_table(X)
drop_feature = before.iloc[0]["feature"]
after = vif_table(X.drop(columns=drop_feature))
full = LinearRegression().fit(X_train, y_train)
reduced = LinearRegression().fit(X_train.drop(columns=drop_feature), y_train)
print("VIF przed:\n", before.to_string(index=False, float_format=lambda x: f"{x:.2f}"))
print(f"\nUsunięto {drop_feature!r}; VIF po:\n", after.to_string(index=False, float_format=lambda x: f"{x:.2f}"))
print(f"\nR² test: pełny={r2_score(y_test, full.predict(X_test)):.4f}; bez {drop_feature}={r2_score(y_test, reduced.predict(X_test.drop(columns=drop_feature))):.4f}")
