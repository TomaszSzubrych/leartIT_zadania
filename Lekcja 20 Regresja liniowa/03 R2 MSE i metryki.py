"""Zadanie 3: metryki na California Housing."""
import numpy as np
import sys
sys.stdout.reconfigure(encoding="utf-8")
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.datasets import fetch_california_housing
import pandas as pd

def california_data():
    dataset = fetch_california_housing()
    return pd.DataFrame(dataset.data, columns=dataset.feature_names), pd.Series(dataset.target, name="MedHouseVal")


X, y = california_data()
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)
rows = []
for split, actual, pred in [("train", y_train, model.predict(X_train)), ("test", y_test, model.predict(X_test))]:
    mse = mean_squared_error(actual, pred)
    rows.append({"zbiór": split, "MSE": mse, "RMSE": np.sqrt(mse), "MAE": mean_absolute_error(actual, pred), "R2": r2_score(actual, pred)})
result = pd.DataFrame(rows).set_index("zbiór")
print(result.to_string(float_format=lambda value: f"{value:.4f}"))
print(f"Testowe R²={result.loc['test', 'R2']:.3f}: model wyjaśnia ok. {100*result.loc['test', 'R2']:.1f}% wariancji targetu.")
