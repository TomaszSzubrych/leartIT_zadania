"""Zadanie 12: porównanie RidgeCV, LassoCV i ElasticNetCV na California Housing i sztucznym datasecie."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
from sklearn.datasets import fetch_california_housing, make_regression
from sklearn.linear_model import ElasticNetCV, LassoCV, RidgeCV
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def evaluate_on_dataset(dataset_name, X, y):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    scaler = StandardScaler()
    X_train_s = scaler.fit_transform(X_train)
    X_test_s = scaler.transform(X_test)

    models = {
        "RidgeCV": RidgeCV(alphas=np.logspace(-3, 3, 50), cv=5),
        "LassoCV": LassoCV(cv=5, max_iter=10000, random_state=42),
        "ElasticNetCV": ElasticNetCV(
            l1_ratio=[0.1, 0.3, 0.5, 0.7, 0.9, 1.0], cv=5, max_iter=10000, random_state=42
        ),
    }

    rows = []
    for name, model in models.items():
        model.fit(X_train_s, y_train)
        y_pred = model.predict(X_test_s)
        n_nonzero = int(np.sum(np.abs(model.coef_) > 1e-4))
        rows.append({
            "Dataset": dataset_name,
            "Model": name,
            "Alpha": model.alpha_,
            "Test R²": r2_score(y_test, y_pred),
            "Aktywne cechy": f"{n_nonzero}/{X.shape[1]}",
        })
    return rows


# Dataset 1: California Housing
cal = fetch_california_housing()
# Dataset 2: sztuczny z 10 informatywnymi i 10 nieinformatywnymi cechami
X_syn, y_syn = make_regression(
    n_samples=500, n_features=20, n_informative=10, noise=10.0, random_state=42
)

all_rows = evaluate_on_dataset("California Housing", cal.data, cal.target)
all_rows += evaluate_on_dataset("Sztuczny (20 cech)", X_syn, y_syn)

df = pd.DataFrame(all_rows)
print("=== PORÓWNANIE REGULARYZACJI NA DWÓCH DATASETACH ===")
print(df.to_string(index=False, float_format=lambda v: f"{v:.5f}"))

print("\nWnioski:")
print("- Na California Housing (mało cech, większość niesie informację) Ridge, Lasso i ElasticNet dają zbliżone R².")
print("- Na sztucznym datasecie z nieinformatywnymi cechami LassoCV i ElasticNetCV automatycznie zerują szum")
print("  i osiągają wyższe R² (sparse solution), podczas gdy RidgeCV zostawia wszystkie 20 cech.")
