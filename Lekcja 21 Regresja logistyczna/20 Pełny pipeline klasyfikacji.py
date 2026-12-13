"""Zadanie 20: pełny pipeline klasyfikacji (StandardScaler -> LogisticRegression) z GridSearchCV na Titanic."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import LabelEncoder, StandardScaler

# Wczytanie danych Titanic
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

# Preprocessing
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
df["Sex_encoded"] = LabelEncoder().fit_transform(df["Sex"])
embarked_dummies = pd.get_dummies(df["Embarked"], prefix="Embarked", dtype=int)
df = pd.concat([df, embarked_dummies], axis=1)

features = [
    "Pclass", "Sex_encoded", "Age", "SibSp", "Parch", "Fare",
    "Embarked_C", "Embarked_Q", "Embarked_S",
]
X = df[features].values
y = df["Survived"].values

# Podział na zbiór treningowy i hold-out test set
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Pipeline: standaryzacja + regresja logistyczna
pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("clf", LogisticRegression(random_state=42)),
])

# Siatka hiperparametrów nie-regularyzacyjnych
param_grid = {
    "clf__solver": ["lbfgs", "liblinear", "saga"],
    "clf__max_iter": [200, 500, 1000],
    "clf__class_weight": [None, "balanced"],
}

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

grid = GridSearchCV(
    pipe,
    param_grid=param_grid,
    cv=cv,
    scoring="f1",
    n_jobs=-1,
)
grid.fit(X_train, y_train)

print("=== WYNIKI GRID SEARCH (5-fold StratifiedKFold) ===")
print("Najlepsze hiperparametry:", grid.best_params_)
print(f"Najlepszy średni F1-score z CV: {grid.best_score_:.4f}")

# Ewaluacja najlepszego modelu na hold-out test set
best_model = grid.best_estimator_
y_pred = best_model.predict(X_test)
y_proba = best_model.predict_proba(X_test)[:, 1]

print("\n=== FINALNA EWALUACJA NA ZBIORZE TESTOWYM ===")
print(classification_report(y_test, y_pred, target_names=["Nie przeżył", "Przeżył"]))
print(f"AUC-ROC (test): {roc_auc_score(y_test, y_proba):.4f}")
