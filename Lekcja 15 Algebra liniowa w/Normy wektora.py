import numpy as np

vector = np.array([3, -4, 12, 0, -5], dtype=float)
l1 = np.linalg.norm(vector, ord=1)
l2 = np.linalg.norm(vector, ord=2)
linf = np.linalg.norm(vector, ord=np.inf)
normalized = vector / l2
print(f"L1={l1:.4f}, L2={l2:.4f}, Linf={linf:.4f}")
print("Wektor o jednostkowej normie L2:", normalized)
print("Norma po normalizacji:", np.linalg.norm(normalized))
print("Podsumowanie: obliczono trzy normy i znormalizowano wektor.")
