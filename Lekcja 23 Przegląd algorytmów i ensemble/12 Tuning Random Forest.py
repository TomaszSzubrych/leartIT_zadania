# Zadanie 12: Tuning Random Forest za pomocą RandomizedSearchCV (n_iter=30) na Breast Cancer
import sys
sys.stdout.reconfigure(encoding="utf-8")

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Wczytanie danych
cancer = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    cancer.data, cancer.target, test_size=0.2, random_state=42, stratify=cancer.target
)

# 1. Domyślny Random Forest
rf_default = RandomForestClassifier(random_state=42)
rf_default.fit(X_train, y_train)
acc_default = accuracy_score(y_test, rf_default.predict(X_test))

# 2. Tuning za pomocą RandomizedSearchCV
param_dist = {
    "n_estimators": list(range(50, 301, 10)),
    "max_depth": list(range(3, 21)),
    "min_samples_split": list(range(2, 21)),
    "min_samples_leaf": list(range(1, 11)),
}

search = RandomizedSearchCV(
    RandomForestClassifier(random_state=42, n_jobs=-1),
    param_distributions=param_dist,
    n_iter=30,
    cv=5,
    scoring="accuracy",
    random_state=42,
    n_jobs=-1,
)
search.fit(X_train, y_train)

best_rf = search.best_estimator_
acc_tuned = accuracy_score(y_test, best_rf.predict(X_test))

print("=== TUNING RANDOM FOREST (Breast Cancer) ===")
print("Najlepsze parametry:", search.best_params_)
print(f"Najlepsza accuracy (CV):        {search.best_score_:.4f}")
print(f"Domyślny RF (test accuracy):    {acc_default:.4f}")
print(f"Zoptymalizowany RF (test acc):  {acc_tuned:.4f}")
