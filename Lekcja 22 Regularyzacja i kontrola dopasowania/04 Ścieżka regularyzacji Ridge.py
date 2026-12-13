"""Zadanie 4: ścieżka regularyzacji Ridge na datasecie Iris (traktowanym jako regresja)."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler

iris = load_iris()
X = StandardScaler().fit_transform(iris.data)
y = iris.target.astype(float)
feature_names = iris.feature_names

alphas = np.logspace(-3, 3, 50)
coefs = []
for alpha in alphas:
    model = Ridge(alpha=alpha)
    model.fit(X, y)
    coefs.append(model.coef_)

coefs = np.array(coefs)

plt.figure(figsize=(9, 5))
for i, name in enumerate(feature_names):
    plt.plot(alphas, coefs[:, i], linewidth=2, label=name)

plt.xscale("log")
plt.axhline(0, color="black", linestyle="--", alpha=0.4)
plt.xlabel("Alpha (skala logarytmiczna)")
plt.ylabel("Wartość współczynnika")
plt.title("Ścieżka regularyzacji Ridge — Iris")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

print("Współczynniki dla skrajnych wartości alpha:")
print(f"  alpha = {alphas[0]:.3f}: {np.round(coefs[0], 4)}")
print(f"  alpha = {alphas[-1]:.1f}: {np.round(coefs[-1], 4)}")
print("Wniosek: wraz ze wzrostem alpha wszystkie współczynniki płynnie kurczą się w stronę zera,")
print("ale żaden nie osiąga dokładnie 0 (cecha charakterystyczna regularyzacji L2).")
