"""Zadanie 8: predykcje dla pięciu przykładowych dzielnic."""
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.datasets import fetch_california_housing
import pandas as pd

def california_data():
    dataset = fetch_california_housing()
    return pd.DataFrame(dataset.data, columns=dataset.feature_names), pd.Series(dataset.target, name="MedHouseVal")


X, y = california_data()
model = LinearRegression().fit(X, y)
new = pd.DataFrame([
    [8.0, 6.0, 1.0, 1.0, 1000, 3.0, 37.8, -122.4],
    [3.5, 5.5, 1.1, 1.1, 1500, 3.2, 34.1, -118.2],
    [2.0, 5.0, 1.0, 1.0, 1800, 2.8, 36.7, -119.8],
    [5.5, 6.5, 1.0, 1.0, 1200, 3.4, 37.3, -121.9],
    [1.8, 4.8, 1.2, 1.2, 900, 2.6, 40.7, -123.0],
], columns=X.columns, index=["droga_zatoka", "miasto_LA", "dolina", "miasto_SJ", "wieś_północ"])
new["predykcja (jednostki 100 tys. USD)"] = model.predict(new[X.columns])
new["predykcja (USD) przybliżona"] = new["predykcja (jednostki 100 tys. USD)"] * 100_000
print(new.to_string(float_format=lambda value: f"{value:.2f}"))
print("Uwaga: to przykładowe profile; wartości poza rozkładem treningowym mogą dawać mniej wiarygodne ekstrapolacje.")
