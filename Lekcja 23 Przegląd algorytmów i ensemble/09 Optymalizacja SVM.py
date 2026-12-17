# Zadanie 9: Optymalizacja SVM (kernel, C, gamma) z GridSearchCV na Breast Cancer
import sys
sys.stdout.reconfigure(encoding="utf-8")

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix

# Wczytanie danych
cancer = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    cancer.data, cancer.target, test_size=0.2, random_state=42, stratify=cancer.target
)

# Pipeline ze standaryzacją i SVM
pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("svm", SVC(random_state=42)),
])

# Siatka parametrów: linear, poly oraz rbf z różnymi C i gamma
param_grid = [
    {"svm__kernel": ["linear"], "svm__C": [0.1, 1, 10, 100]},
    {"svm__kernel": ["poly"], "svm__C": [0.1, 1, 10]},
    {"svm__kernel": ["rbf"], "svm__C": [0.1, 1, 10, 100], "svm__gamma": ["scale", "auto", 0.01, 0.1]},
]

grid = GridSearchCV(pipe, param_grid, cv=5, scoring="accuracy", n_jobs=-1)
grid.fit(X_train, y_train)

# Wyniki
y_pred = grid.best_estimator_.predict(X_test)
print("=== OPTYMALIZACJA SVM (Breast Cancer) ===")
print("Najlepsze parametry:", grid.best_params_)
print(f"Najlepsza accuracy (CV):   {grid.best_score_:.4f}")
print(f"Accuracy na zbiorze test:  {accuracy_score(y_test, y_pred):.4f}")
print("\nMacierz pomyłek (Confusion Matrix):")
print(confusion_matrix(y_test, y_pred))
