"""Zadanie 5: podstawowa 5-fold Cross-Validation dla LogisticRegression na datasecie Wine."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
from sklearn.datasets import load_wine
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

wine = load_wine()
X, y = wine.data, wine.target

model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=42))
scores = cross_val_score(model, X, y, cv=5, scoring="accuracy")

print("=== 5-FOLD CROSS-VALIDATION (Wine + LogisticRegression) ===")
for i, sc in enumerate(scores, 1):
    print(f"Fold {i}: accuracy = {sc:.4f}")

print(f"\nŚrednia ± std: {scores.mean():.4f} ± {scores.std():.4f}")
