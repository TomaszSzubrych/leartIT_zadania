# Zadanie 7: Gradient Boosting baseline na Breast Cancer
import sys
sys.stdout.reconfigure(encoding="utf-8")

import time
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, roc_auc_score

# Wczytanie danych
cancer = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    cancer.data, cancer.target, test_size=0.2, random_state=42, stratify=cancer.target
)

# Model Gradient Boosting
gb = GradientBoostingClassifier(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=3,
    random_state=42
)

# Pomiar czasu treningu
start = time.perf_counter()
gb.fit(X_train, y_train)
train_time = time.perf_counter() - start

# Predykcja i metryki
y_pred = gb.predict(X_test)
y_proba = gb.predict_proba(X_test)[:, 1]

acc = accuracy_score(y_test, y_pred)
auc = roc_auc_score(y_test, y_proba)

print("=== GRADIENT BOOSTING BASELINE (Breast Cancer) ===")
print(f"Accuracy:      {acc:.4f}")
print(f"AUC:           {auc:.4f}")
print(f"Czas treningu: {train_time:.4f} s")
