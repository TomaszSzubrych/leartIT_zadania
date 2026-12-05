import numpy as np

rng = np.random.default_rng(0)
matrix = rng.standard_normal((4, 3))
vector = rng.standard_normal(3)
result = matrix @ vector
print("Kształty: A", matrix.shape, "w", vector.shape, "y", result.shape)
print("y =", result)
# (m, k) @ (k,) daje (m,): każdy z m wierszy produkuje jeden iloczyn skalarny.
print("Podsumowanie: wynik ma po jednej wartości dla każdego z czterech wierszy A.")
