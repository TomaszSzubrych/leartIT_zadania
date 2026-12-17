# Zadanie 15: Wpływ rozmiaru zbioru treningowego (10%-100%) na różne algorytmy (Breast Cancer)
import sys
sys.stdout.reconfigure(encoding="utf-8")

import time
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

cancer = load_breast_cancer()
X_train_full, X_test, y_train_full, y_test = train_test_split(
    cancer.data, cancer.target, test_size=0.2, random_state=42, stratify=cancer.target
)

fractions = [0.10, 0.25, 0.50, 0.75, 1.00]
models = {
    "kNN": lambda: make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)),
    "SVM": lambda: make_pipeline(StandardScaler(), SVC(kernel="rbf", random_state=42)),
    "Decision Tree": lambda: DecisionTreeClassifier(max_depth=5, random_state=42),
    "Random Forest": lambda: RandomForestClassifier(n_estimators=100, random_state=42),
}

rows = []
plt.figure(figsize=(9, 5))

for name, make_model in models.items():
    accs = []
    for frac in fractions:
        if frac < 1.0:
            X_sub, _, y_sub, _ = train_test_split(
                X_train_full, y_train_full, train_size=frac, random_state=42, stratify=y_train_full
            )
        else:
            X_sub, y_sub = X_train_full, y_train_full

        model = make_model()
        start = time.perf_counter()
        model.fit(X_sub, y_sub)
        train_time = time.perf_counter() - start

        acc = accuracy_score(y_test, model.predict(X_test))
        accs.append(acc)
        rows.append({
            "Algorytm": name,
            "Rozmiar (%)": int(frac * 100),
            "Test Accuracy": acc,
            "Czas (ms)": train_time * 1000,
        })

    plt.plot([int(f * 100) for f in fractions], accs, marker="o", linewidth=2, label=name)

df = pd.DataFrame(rows)
print("=== WYNIKI DLA RÓŻNYCH ROZMIARÓW DANYCH TRENINGOWYCH ===")
print(df.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

plt.xlabel("Rozmiar zbioru treningowego (%)")
plt.ylabel("Accuracy na zbiorze testowym")
plt.title("Wpływ rozmiaru danych treningowych na algorytmy (Breast Cancer)")
plt.xticks([10, 25, 50, 75, 100])
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

print("\nWnioski:")
print("- Przy małej ilości danych (10%) wyniki są słabsze i mniej stabilne (zwłaszcza pojedyncze drzewo).")
print("- SVM i Random Forest szybko osiągają wysoką dokładność już przy 25-50% danych.")
print("- Więcej danych treningowych poprawia wyniki, ale wydłuża czas treningu.")
