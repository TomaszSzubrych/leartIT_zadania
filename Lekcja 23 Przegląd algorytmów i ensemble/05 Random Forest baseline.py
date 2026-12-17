# Zadanie 5: Random Forest baseline na Breast Cancer i porównanie z Logistic Regression
import sys
sys.stdout.reconfigure(encoding="utf-8")

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, roc_auc_score

# Wczytanie danych
cancer = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    cancer.data, cancer.target, test_size=0.2, random_state=42, stratify=cancer.target
)

# 1. Random Forest (nie wymaga standaryzacji)
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
rf_pred = rf.predict(X_test)
rf_proba = rf.predict_proba(X_test)[:, 1]
rf_acc = accuracy_score(y_test, rf_pred)
rf_auc = roc_auc_score(y_test, rf_proba)

# 2. Logistic Regression (wymaga standaryzacji)
scaler = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc = scaler.transform(X_test)

lr = LogisticRegression(max_iter=1000, random_state=42)
lr.fit(X_train_sc, y_train)
lr_pred = lr.predict(X_test_sc)
lr_proba = lr.predict_proba(X_test_sc)[:, 1]
lr_acc = accuracy_score(y_test, lr_pred)
lr_auc = roc_auc_score(y_test, lr_proba)

print("=== PORÓWNANIE MODELI (Breast Cancer) ===")
print(f"Random Forest       -> Accuracy: {rf_acc:.4f} | AUC: {rf_auc:.4f}")
print(f"Logistic Regression -> Accuracy: {lr_acc:.4f} | AUC: {lr_auc:.4f}")

print("\nWniosek:")
print("Oba modele osiągają bardzo wysokie wyniki na tym zbiorze.")
print("Random Forest działa od razu bez skalowania danych, a Logistic Regression jest prostsza i szybsza.")
