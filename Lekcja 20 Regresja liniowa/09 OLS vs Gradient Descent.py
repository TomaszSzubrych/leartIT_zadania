"""Zadanie 9: LinearRegression vs SGDRegressor na wspólnym podziale."""
import time
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression, SGDRegressor
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score, mean_squared_error
from sklearn.datasets import fetch_california_housing
import pandas as pd

def california_data():
    dataset = fetch_california_housing()
    return pd.DataFrame(dataset.data, columns=dataset.feature_names), pd.Series(dataset.target, name="MedHouseVal")


X, y = california_data()
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, random_state=42)
models = {
    "OLS": LinearRegression(),
    "SGD": make_pipeline(StandardScaler(), SGDRegressor(max_iter=3000, tol=1e-4, alpha=0.0001, random_state=42, early_stopping=True)),
}
rows = []
for name, model in models.items():
    start = time.perf_counter(); model.fit(X_train, y_train); elapsed = time.perf_counter()-start
    rows.append({"model": name, "R2_train": r2_score(y_train, model.predict(X_train)), "R2_test": r2_score(y_test, model.predict(X_test)), "MSE_test": mean_squared_error(y_test, model.predict(X_test)), "czas_s": elapsed})
print(pd.DataFrame(rows).set_index("model").to_string(float_format=lambda value: f"{value:.4f}"))
ols_coef = pd.Series(models["OLS"].coef_, index=X.columns)
sgd_coef = pd.Series(models["SGD"].named_steps["sgdregressor"].coef_ / models["SGD"].named_steps["standardscaler"].scale_, index=X.columns)
pd.DataFrame({"OLS": ols_coef, "SGD (przeliczone na skale wejściowe)": sgd_coef}).plot.bar(figsize=(12, 5))
plt.title("Zgodność współczynników OLS i SGD"); plt.tight_layout(); plt.show()
print("SGD standaryzuje cechy, bo gradienty i kroki uczenia zależą od skali wejścia; OLS rozwiązuje układ liniowy.")
