"""Zadanie 9: próg decyzyjny maksymalizujący F1 (Breast Cancer, progi 0.10–0.90 co 0.05).

Próg wybieramy na prawdopodobieństwach out-of-fold ze zbioru treningowego (cross_val_predict),
aby nie „dopasowywać” progu do zbioru testowego; test służy tylko do końcowej weryfikacji.
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

data = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42, stratify=data.target)
pipe = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=42))
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
p_oof = cross_val_predict(pipe, X_train, y_train, cv=cv, method="predict_proba")[:, 1]
p_test = pipe.fit(X_train, y_train).predict_proba(X_test)[:, 1]

thresholds = np.round(np.arange(0.10, 0.901, 0.05), 2)
f1_oof = np.array([f1_score(y_train, (p_oof >= t).astype(int)) for t in thresholds])
f1_test = np.array([f1_score(y_test, (p_test >= t).astype(int)) for t in thresholds])
best_t = thresholds[np.argmax(f1_oof)]

print(f"{'próg':>5} | {'F1 (CV train)':>13} | {'F1 (test)':>9}")
for t, a, b in zip(thresholds, f1_oof, f1_test):
    print(f"{t:>5.2f} | {a:>13.4f} | {b:>9.4f}{'  ← optimum' if t == best_t else ''}")
print(f"\nOptymalny próg (wybrany na CV): {best_t:.2f}, F1_CV = {f1_oof.max():.4f}")
print(f"F1 na teście: próg 0.50 → {f1_score(y_test, (p_test >= .5).astype(int)):.4f}; "
      f"próg {best_t:.2f} → {f1_score(y_test, (p_test >= best_t).astype(int)):.4f}")

plt.figure(figsize=(8, 4.5))
plt.plot(thresholds, f1_oof, "o-", label="F1 — out-of-fold (train)")
plt.plot(thresholds, f1_test, "s--", alpha=.7, label="F1 — test")
plt.axvline(best_t, color="red", ls=":", label=f"optimum = {best_t:.2f}")
plt.xlabel("próg decyzyjny"); plt.ylabel("F1-score"); plt.title("Próg decyzyjny vs F1 — Breast Cancer")
plt.legend(); plt.grid(alpha=.3); plt.tight_layout(); plt.show()
print("Wniosek: krzywa F1 jest płaska w szerokim zakresie progów — model dobrze rozdziela klasy,"
      " więc zmiana progu daje niewielki zysk; większe znaczenie ma ona przy niezbalansowanych danych.")
