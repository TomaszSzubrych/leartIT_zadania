# Zadanie 16: StackingClassifier vs VotingClassifier vs modele bazowe na Breast Cancer
import sys
sys.stdout.reconfigure(encoding="utf-8")

import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, VotingClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

cancer = load_breast_cancer()
X = cancer.data
y = cancer.target

# 4 modele bazowe
base_estimators = [
    ("knn", make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))),
    ("svm", make_pipeline(StandardScaler(), SVC(kernel="rbf", probability=True, random_state=42))),
    ("dt", DecisionTreeClassifier(max_depth=5, random_state=42)),
    ("rf", RandomForestClassifier(n_estimators=100, random_state=42)),
]

# VotingClassifier (głosowanie większościowe)
voting = VotingClassifier(estimators=base_estimators, voting="soft")

# StackingClassifier (meta-learner: Logistic Regression)
stacking = StackingClassifier(
    estimators=base_estimators,
    final_estimator=LogisticRegression(max_iter=1000, random_state=42),
    cv=5,
)

# Porównanie wszystkich modeli w 5-fold CV
all_models = {
    "kNN": base_estimators[0][1],
    "SVM": base_estimators[1][1],
    "Decision Tree": base_estimators[2][1],
    "Random Forest": base_estimators[3][1],
    "Voting (soft)": voting,
    "Stacking": stacking,
}

rows = []
for name, model in all_models.items():
    scores = cross_val_score(model, X, y, cv=5, scoring="accuracy")
    rows.append({
        "Model": name,
        "Mean Accuracy (CV=5)": scores.mean(),
        "Std": scores.std(),
    })

results_df = pd.DataFrame(rows).sort_values("Mean Accuracy (CV=5)", ascending=False)
print("=== PORÓWNANIE: MODELE BAZOWE VS VOTING VS STACKING ===")
print(results_df.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

print("\nWniosek:")
print("Stacking i Voting łączą różne algorytmy, dzięki czemu zazwyczaj dają bardzo stabilny")
print("i wysoki wynik — często lepszy lub równy najlepszemu pojedynczemu modelowi.")
