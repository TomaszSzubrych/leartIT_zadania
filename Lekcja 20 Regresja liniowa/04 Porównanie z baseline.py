"""Zadanie 4: DummyRegressor vs LinearRegression."""
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.datasets import fetch_california_housing
import pandas as pd

def california_data():
    dataset = fetch_california_housing()
    return pd.DataFrame(dataset.data, columns=dataset.feature_names), pd.Series(dataset.target, name="MedHouseVal")


X, y = california_data()
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
models = {"Baseline (średnia)": DummyRegressor(strategy="mean"), "LinearRegression": LinearRegression()}
rows = []
for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    rows.append({"model": name, "MSE": mean_squared_error(y_test, pred), "R2": r2_score(y_test, pred)})
result = pd.DataFrame(rows).set_index("model")
print(result.to_string(float_format=lambda value: f"{value:.4f}"))
base, linear = result["MSE"]
print(f"Redukcja MSE względem baseline: {(base-linear)/base*100:.2f}%.")
