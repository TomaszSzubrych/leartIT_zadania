import numpy as np

identity = np.eye(5, dtype=int)
diagonal = np.diag([1, 2, 3, 4, 5])
matrix = np.arange(1, 26).reshape(5, 5)
print("Macierz identyczności:\n", identity)
print("Macierz diagonalna:\n", diagonal)
print("A @ I:\n", matrix @ identity)
print("Weryfikacja A @ I == A:", np.array_equal(matrix @ identity, matrix))
print("Podsumowanie: mnożenie przez identyczność zachowuje macierz A.")
