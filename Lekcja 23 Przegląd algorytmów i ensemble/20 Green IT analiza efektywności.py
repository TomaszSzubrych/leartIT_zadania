# Zadanie 20: Green IT — analiza efektywności energetycznej 6 algorytmów na Breast Cancer
import sys
sys.stdout.reconfigure(encoding="utf-8")

import pickle
import time
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score

cancer = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    cancer.data, cancer.target, test_size=0.2, random_state=42, stratify=cancer.target
)

scaler = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc = scaler.transform(X_test)

models = {
    "Logistic Regression": (LogisticRegression(max_iter=1000, random_state=42), True),
    "kNN (k=5)": (KNeighborsClassifier(n_neighbors=5), True),
    "SVM (RBF)": (SVC(kernel="rbf", random_state=42), True),
    "Decision Tree": (DecisionTreeClassifier(max_depth=5, random_state=42), False),
    "Random Forest": (RandomForestClassifier(n_estimators=100, random_state=42), False),
    "Gradient Boosting": (GradientBoostingClassifier(n_estimators=100, random_state=42), False),
}

rows = []
for name, (model, needs_scale) in models.items():
    X_tr = X_train_sc if needs_scale else X_train
    X_te = X_test_sc if needs_scale else X_test

    # Czas treningu (ms)
    t0 = time.perf_counter()
    model.fit(X_tr, y_train)
    train_ms = (time.perf_counter() - t0) * 1000.0

    # Czas predykcji (ms)
    t1 = time.perf_counter()
    y_pred = model.predict(X_te)
    pred_ms = (time.perf_counter() - t1) * 1000.0

    # Szacunkowy rozmiar modelu w pamięci (KB) za pomocą pickle + sys.getsizeof
    mem_kb = sys.getsizeof(pickle.dumps(model)) / 1024.0

    acc = accuracy_score(y_test, y_pred)
    efficiency = acc / (train_ms * mem_kb)

    rows.append({
        "Algorytm": name,
        "Accuracy": acc,
        "Trening (ms)": train_ms,
        "Predykcja (ms)": pred_ms,
        "Pamięć (KB)": mem_kb,
        "Efficiency Score": efficiency,
    })

ranking = pd.DataFrame(rows).sort_values("Efficiency Score", ascending=False)
print("=== RANKING GREEN IT — EFEKTYWNOŚĆ ALGORYTMÓW (Breast Cancer) ===")
print(ranking.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

greenest = ranking.iloc[0]["Algorytm"]
print(f"\nNajbardziej 'zielony' algorytm wg efficiency score: {greenest}")

# Scatter plot: accuracy vs czas treningu (rozmiar punktu = pamięć)
plt.figure(figsize=(9, 5.5))
sizes = ranking["Pamięć (KB)"] * 2 + 40
plt.scatter(ranking["Trening (ms)"], ranking["Accuracy"], s=sizes, alpha=0.7, color="seagreen", edgecolors="black")

for _, row in ranking.iterrows():
    plt.annotate(row["Algorytm"], (row["Trening (ms)"], row["Accuracy"]),
                 textcoords="offset points", xytext=(6, 4), fontsize=9)

plt.xscale("log")
plt.xlabel("Czas treningu (ms, skala log)")
plt.ylabel("Accuracy")
plt.title("Green IT: Accuracy vs Czas treningu (rozmiar punktu = rozmiar modelu w pamięci)")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

print("\nWnioski:")
print("- Proste modele (Logistic Regression, Decision Tree, SVM) trenują się w ułamku milisekundy i zajmują mało pamięci.")
print("- Modele ensemble (Random Forest, Gradient Boosting) są dużo cięższe i wolniejsze, choć dają zbliżoną accuracy.")
print("- Zasada Green IT: jeśli prosty model osiąga świetny wynik, nie ma sensu zużywać energii na ciężki ensemble.")
