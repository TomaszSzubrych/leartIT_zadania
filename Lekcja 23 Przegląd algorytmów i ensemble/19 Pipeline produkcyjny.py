# Zadanie 19: Kompletny pipeline produkcyjny na datasecie Titanic (z seaborn)
import sys
sys.stdout.reconfigure(encoding="utf-8")

import time
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.metrics import classification_report, confusion_matrix, roc_curve, auc

t_start = time.perf_counter()

# 1. Wczytanie danych Titanic z seaborn
df = sns.load_dataset("titanic")

# Wybór sensownych kolumn wejściowych i targetu
num_cols = ["pclass", "age", "sibsp", "parch", "fare"]
cat_cols = ["sex", "embarked"]
X = df[num_cols + cat_cols]
y = df["survived"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 2. Preprocessing: mediana + skalowanie dla numerycznych, moda + OneHot dla kategorycznych
num_pipe = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
])
cat_pipe = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(handle_unknown="ignore")),
])

preprocessor = ColumnTransformer([
    ("num", num_pipe, num_cols),
    ("cat", cat_pipe, cat_cols),
])

# 3. Porównanie 4 algorytmów w walidacji krzyżowej
candidates = {
    "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    "Gradient Boosting": GradientBoostingClassifier(n_estimators=100, random_state=42),
    "SVM": SVC(kernel="rbf", probability=True, random_state=42),
}

print("=== PORÓWNANIE 4 ALGORYTMÓW (Titanic, 5-fold CV) ===")
best_name = None
best_cv = -1.0
for name, clf in candidates.items():
    pipe = Pipeline([("prep", preprocessor), ("clf", clf)])
    score = cross_val_score(pipe, X_train, y_train, cv=5, scoring="accuracy").mean()
    print(f"  {name:22s}: CV accuracy = {score:.4f}")
    if score > best_cv:
        best_cv = score
        best_name = name

print(f"\nNajlepszy bazowy algorytm: {best_name} ({best_cv:.4f})")

# 4. GridSearchCV dla najlepszego algorytmu
param_grids = {
    "Logistic Regression": {"clf__C": [0.1, 1.0, 10.0]},
    "Random Forest": {"clf__n_estimators": [50, 100, 200], "clf__max_depth": [4, 6, 10, None]},
    "Gradient Boosting": {"clf__n_estimators": [50, 100, 150], "clf__learning_rate": [0.05, 0.1], "clf__max_depth": [2, 3, 4]},
    "SVM": {"clf__C": [0.5, 1.0, 5.0, 10.0], "clf__gamma": ["scale", "auto"]},
}

best_pipe = Pipeline([("prep", preprocessor), ("clf", candidates[best_name])])
grid = GridSearchCV(best_pipe, param_grids[best_name], cv=5, scoring="accuracy", n_jobs=-1)
grid.fit(X_train, y_train)

print("Najlepsze parametry po GridSearchCV:", grid.best_params_)
print(f"Najlepsza accuracy (CV): {grid.best_score_:.4f}")

# 5. Pełna ewaluacja na zbiorze testowym
final_model = grid.best_estimator_
y_pred = final_model.predict(X_test)
y_proba = final_model.predict_proba(X_test)[:, 1]

print("\n=== FINALNA EWALUACJA (TEST SET) ===")
print(classification_report(y_test, y_pred, target_names=["Nie przeżył", "Przeżył"]))
print("Macierz pomyłek:")
print(confusion_matrix(y_test, y_pred))

fpr, tpr, _ = roc_curve(y_test, y_proba)
roc_auc = auc(fpr, tpr)
print(f"AUC-ROC: {roc_auc:.4f}")

total_time = time.perf_counter() - t_start
print(f"\nCałkowity czas wykonania pipeline'u: {total_time:.2f} s")

# Wykres ROC
plt.figure(figsize=(7, 5))
plt.plot(fpr, tpr, color="blue", linewidth=2, label=f"{best_name} (AUC = {roc_auc:.3f})")
plt.plot([0, 1], [0, 1], "k--", label="Losowy (AUC = 0.5)")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("Krzywa ROC — najlepszy model (Titanic)")
plt.legend(loc="lower right")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
