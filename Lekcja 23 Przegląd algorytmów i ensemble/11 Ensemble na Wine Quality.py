# Zadanie 11: Porównanie Random Forest, Gradient Boosting i XGBoost na Wine Quality
import sys
sys.stdout.reconfigure(encoding="utf-8")

import time
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, HistGradientBoostingClassifier
from sklearn.metrics import accuracy_score, roc_auc_score, roc_curve

# Wczytanie danych Wine Quality (separator to średnik ';')
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv"
df = pd.read_csv(url, sep=";")

# Binaryzacja targetu: quality >= 7 -> 1 ("good"), < 7 -> 0 ("not good")
X = df.drop("quality", axis=1)
y = (df["quality"] >= 7).astype(int)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Przygotowanie 3 modeli (jeśli xgboost nie jest zainstalowany, używamy HistGradientBoosting jako zamiennika)
models = {
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    "Gradient Boosting": GradientBoostingClassifier(n_estimators=100, learning_rate=0.1, max_depth=3, random_state=42),
}

try:
    from xgboost import XGBClassifier
    models["XGBoost"] = XGBClassifier(n_estimators=100, learning_rate=0.1, max_depth=3, random_state=42, eval_metric="logloss")
except ImportError:
    print("Uwaga: pakiet xgboost nie jest zainstalowany — używam HistGradientBoostingClassifier jako zamiennika.\n")
    models["HistGradientBoosting (zamiennik XGB)"] = HistGradientBoostingClassifier(max_iter=100, learning_rate=0.1, max_depth=3, random_state=42)

rows = []
plt.figure(figsize=(8, 6))

for name, model in models.items():
    # Walidacja krzyżowa
    cv_acc = cross_val_score(model, X_train, y_train, cv=5, scoring="accuracy").mean()

    # Pomiar czasu treningu
    start = time.perf_counter()
    model.fit(X_train, y_train)
    train_time = time.perf_counter() - start

    # Ewaluacja na zbiorze testowym
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]
    test_acc = accuracy_score(y_test, y_pred)
    test_auc = roc_auc_score(y_test, y_proba)

    rows.append({
        "Model": name,
        "CV Accuracy": cv_acc,
        "Test Accuracy": test_acc,
        "Test AUC": test_auc,
        "Czas treningu (s)": train_time,
    })

    # Krzywa ROC
    fpr, tpr, _ = roc_curve(y_test, y_proba)
    plt.plot(fpr, tpr, linewidth=2, label=f"{name} (AUC = {test_auc:.3f})")

# Tabela wyników
results_df = pd.DataFrame(rows)
print("=== PORÓWNANIE ENSEMBLE NA WINE QUALITY ===")
print(results_df.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

# Wykres krzywych ROC
plt.plot([0, 1], [0, 1], "k--", label="Losowy (AUC = 0.5)")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("Krzywe ROC — Wine Quality (good vs not good)")
plt.legend(loc="lower right")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
