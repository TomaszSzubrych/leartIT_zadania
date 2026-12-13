"""Zadanie 6: porównanie KFold vs StratifiedKFold (5-fold) na datasecie Wine."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
from sklearn.datasets import load_wine
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import KFold, StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

wine = load_wine()
X, y = wine.data, wine.target

pipe = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=42))

kf = KFold(n_splits=5, shuffle=True, random_state=42)
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

scores_kf = cross_val_score(pipe, X, y, cv=kf, scoring="accuracy")
scores_skf = cross_val_score(pipe, X, y, cv=skf, scoring="accuracy")

print("=== PORÓWNANIE: KFOLD VS STRATIFIED KFOLD (Wine) ===")
print(f"KFold           -> foldy: {scores_kf.round(4)} | średnia ± std: {scores_kf.mean():.4f} ± {scores_kf.std():.4f}")
print(f"StratifiedKFold -> foldy: {scores_skf.round(4)} | średnia ± std: {scores_skf.mean():.4f} ± {scores_skf.std():.4f}")

print("\nKomentarz:")
print("- Na Wine różnica średnich jest niewielka, bo klasy są w miarę liczne i zbalansowane.")
print("- StratifiedKFold zachowuje dokładne proporcje klas w każdym foldzie, dzięki czemu wynik")
print("  jest bardziej stabilny (szczególnie ważne przy mniejszych lub niezbalansowanych zbiorach).")
