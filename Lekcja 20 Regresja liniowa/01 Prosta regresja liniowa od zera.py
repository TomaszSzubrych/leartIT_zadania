"""Zadanie 1: ręczny OLS i porównanie ze sklearn."""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(42)
x = np.linspace(0, 10, 50)
y = 3 * x + 2 + rng.normal(0, 2, size=x.size)
w = np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean()) ** 2)
b = y.mean() - w * x.mean()
model = LinearRegression().fit(x.reshape(-1, 1), y)
print(f"OLS ręcznie: w={w:.4f}, b={b:.4f}")
print(f"sklearn:     w={model.coef_[0]:.4f}, b={model.intercept_:.4f}")
assert np.allclose([w, b], [model.coef_[0], model.intercept_], atol=1e-10)
plt.scatter(x, y, label="Dane")
plt.plot(x, w * x + b, color="crimson", label="OLS")
plt.xlabel("x"); plt.ylabel("y"); plt.title("Zadanie 1: regresja y = 3x + 2 + szum")
plt.legend(); plt.tight_layout(); plt.show()
