# Zadanie 17: Porównanie algorytmów regresji na California Housing (próbka 5000 obserwacji)
import sys
sys.stdout.reconfigure(encoding="utf-8")

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsRegressor
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

# Wczytanie danych i próbkowanie 5000 obserwacji (Green IT)
housing = fetch_california_housing()
rng = np.random.default_rng(42)
idx = rng.choice(len(housing.target), size=5000, replace=False)
X = housing.data[idx]
y = housing.target[idx]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 5 modeli regresji (dla kNN i SVR dodajemy StandardScaler)
models = {
    "kNN Regressor": make_pipeline(StandardScaler(), KNeighborsRegressor(n_neighbors=7)),
    "SVR (RBF)": make_pipeline(StandardScaler(), SVR(kernel="rbf")),
    "Decision Tree": DecisionTreeRegressor(max_depth=8, random_state=42),
    "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1),
    "Gradient Boosting": GradientBoostingRegressor(n_estimators=100, random_state=42),
}

rows = []
fig, axes = plt.subplots(2, 3, figsize=(15, 9))
axes = axes.flatten()

for i, (name, model) in enumerate(models.items()):
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    rows.append({"Model": name, "RMSE": rmse, "MAE": mae, "R2": r2})

    # Wykres predykcje vs wartości rzeczywiste
    ax = axes[i]
    ax.scatter(y_test, y_pred, alpha=0.4, s=15)
    ax.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], "r--", linewidth=1.5)
    ax.set_title(f"{name} (R2 = {r2:.3f})")
    ax.set_xlabel("Rzeczywiste")
    ax.set_ylabel("Predykcja")
    ax.grid(alpha=0.3)

# Ukrycie pustego 6. subplotu
axes[-1].set_visible(False)

ranking = pd.DataFrame(rows).sort_values("R2", ascending=False)
print("=== RANKING ALGORYTMÓW REGRESJI (California Housing, 5000 próbek) ===")
print(ranking.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

plt.suptitle("Predykcje vs wartości rzeczywiste — algorytmy regresji", fontsize=14)
plt.tight_layout()
plt.show()
