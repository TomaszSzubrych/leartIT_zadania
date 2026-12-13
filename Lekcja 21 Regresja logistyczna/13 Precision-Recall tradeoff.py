"""Zadanie 13: badanie trade-offu między Precision a Recall dla niezbalansowanego zbioru (95:5)."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Generowanie danych 95:5
X, y = make_classification(
    n_samples=2000,
    n_features=20,
    n_informative=10,
    n_redundant=5,
    weights=[0.95, 0.05],
    random_state=42,
)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

model = LogisticRegression(max_iter=1000, random_state=42)
model.fit(X_train_s, y_train)
y_proba = model.predict_proba(X_test_s)[:, 1]

thresholds = np.round(np.arange(0.10, 0.91, 0.05), 2)
precisions, recalls, f1s = [], [], []

print(f"{'Próg':>5} | {'Precision':>9} | {'Recall':>8} | {'F1':>8}")
print("-" * 40)
for t in thresholds:
    y_pred = (y_proba >= t).astype(int)
    p = precision_score(y_test, y_pred, zero_division=0)
    r = recall_score(y_test, y_pred, zero_division=0)
    f = f1_score(y_test, y_pred, zero_division=0)
    precisions.append(p)
    recalls.append(r)
    f1s.append(f)
    print(f"{t:>5.2f} | {p:>9.4f} | {r:>8.4f} | {f:>8.4f}")

precisions = np.array(precisions)
recalls = np.array(recalls)
f1s = np.array(f1s)

# Próg dla najlepszego F1
best_f1_idx = np.argmax(f1s)
print(f"\nNajlepszy balans (max F1): próg = {thresholds[best_f1_idx]:.2f}, "
      f"F1 = {f1s[best_f1_idx]:.4f}, Precision = {precisions[best_f1_idx]:.4f}, Recall = {recalls[best_f1_idx]:.4f}")

# Próg maksymalizujący Recall przy Precision > 0.5
valid = np.where(precisions > 0.5)[0]
if len(valid) > 0:
    best_r_idx = valid[np.argmax(recalls[valid])]
    print(f"Max Recall przy Precision > 0.5: próg = {thresholds[best_r_idx]:.2f}, "
          f"Recall = {recalls[best_r_idx]:.4f}, Precision = {precisions[best_r_idx]:.4f}")
else:
    print("Żaden próg nie osiągnął Precision > 0.5.")

# Wykres Precision, Recall i F1 vs próg
plt.figure(figsize=(9, 5))
plt.plot(thresholds, precisions, "b-o", label="Precision")
plt.plot(thresholds, recalls, "r-s", label="Recall")
plt.plot(thresholds, f1s, "g--^", label="F1-score")
plt.axvline(thresholds[best_f1_idx], color="green", linestyle=":", label=f"Best F1 ({thresholds[best_f1_idx]:.2f})")
plt.axhline(0.5, color="gray", linestyle="--", alpha=0.5, label="Precision = 0.5")
plt.xlabel("Próg decyzyjny")
plt.ylabel("Wartość metryki")
plt.title("Trade-off Precision vs Recall (zbiór niezbalansowany 95:5)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

print("\nAnaliza trade-offu:")
print("- Obniżenie progu zwiększa Recall (wykrywamy więcej przypadków klasy 1), ale obniża Precision (więcej FP).")
print("- Podniesienie progu zwiększa Precision (alarmy są bardziej pewne), ale tracimy Recall.")
print("- Domyślny próg 0.5 często nie jest optymalny przy proporcji 95:5.")
