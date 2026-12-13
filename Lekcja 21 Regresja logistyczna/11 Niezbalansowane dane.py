"""Zadanie 11: niezbalansowany dataset (90:10) i porównanie strategii korekcji."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Generowanie niezbalansowanych danych (90% klasa 0, 10% klasa 1)
X, y = make_classification(
    n_samples=1000,
    n_features=20,
    n_informative=10,
    n_redundant=5,
    weights=[0.9, 0.1],
    random_state=42,
)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

results = {}

# 1. Model bez korekcji
model_base = LogisticRegression(max_iter=1000, random_state=42)
model_base.fit(X_train_s, y_train)
y_pred_base = model_base.predict(X_test_s)
results["Bez korekcji"] = f1_score(y_test, y_pred_base)

# 2. Wagi klas: class_weight='balanced'
model_bal = LogisticRegression(max_iter=1000, random_state=42, class_weight="balanced")
model_bal.fit(X_train_s, y_train)
y_pred_bal = model_bal.predict(X_test_s)
results["class_weight='balanced'"] = f1_score(y_test, y_pred_bal)

# 3. Ręczny undersampling klasy większościowej
rng = np.random.default_rng(42)
idx_0 = np.where(y_train == 0)[0]
idx_1 = np.where(y_train == 1)[0]
idx_0_under = rng.choice(idx_0, size=len(idx_1), replace=False)
idx_under = np.concatenate([idx_0_under, idx_1])

model_under = LogisticRegression(max_iter=1000, random_state=42)
model_under.fit(X_train_s[idx_under], y_train[idx_under])
y_pred_under = model_under.predict(X_test_s)
results["Undersampling"] = f1_score(y_test, y_pred_under)

print("=== PORÓWNANIE STRATEGII (proporcja 90:10) ===")
for name, pred in [
    ("Bez korekcji", y_pred_base),
    ("class_weight='balanced'", y_pred_bal),
    ("Undersampling", y_pred_under),
]:
    p = precision_score(y_test, pred, zero_division=0)
    r = recall_score(y_test, pred, zero_division=0)
    f1 = f1_score(y_test, pred, zero_division=0)
    print(f"{name:25s} | Precision: {p:.4f} | Recall: {r:.4f} | F1: {f1:.4f}")

# Wykres słupkowy F1-score dla klasy mniejszościowej
plt.figure(figsize=(8, 4.5))
bars = plt.bar(results.keys(), results.values(), color=["gray", "steelblue", "darkorange"])
plt.ylabel("F1-score (klasa mniejszościowa)")
plt.title("Porównanie strategii dla niezbalansowanych danych (90:10)")
plt.ylim(0, 1)
for bar in bars:
    h = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, h + 0.02, f"{h:.3f}", ha="center")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

print("\nWnioski:")
print("- Model bez korekcji faworyzuje klasę dominującą, co daje niski recall dla klasy 1.")
print("- class_weight='balanced' wykorzystuje wszystkie dane i zwykle poprawia F1.")
print("- Undersampling przyspiesza trening, ale odrzuca dużo próbek klasy 0, co zwiększa wariancję.")
