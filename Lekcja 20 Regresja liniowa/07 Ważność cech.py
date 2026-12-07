"""Zadanie 7: ranking standaryzowanych współczynników."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import fetch_california_housing
import pandas as pd

def california_data():
    dataset = fetch_california_housing()
    return pd.DataFrame(dataset.data, columns=dataset.feature_names), pd.Series(dataset.target, name="MedHouseVal")


X, y = california_data()
model = make_pipeline(StandardScaler(), LinearRegression()).fit(X, y)
coef = pd.Series(model[-1].coef_, index=X.columns).sort_values(key=np.abs, ascending=False)
print("Ranking współczynników (standaryzowane cechy):\n", coef.to_string())
print("\n3 najważniejsze:\n", coef.head(3).to_string())
sorted_coef = coef.sort_values()
sorted_coef.plot.barh(color=["seagreen" if value > 0 else "indianred" for value in sorted_coef])
plt.title("Zadanie 7: standaryzowane współczynniki"); plt.xlabel("współczynnik"); plt.tight_layout(); plt.show()
