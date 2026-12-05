import numpy as np

matrix = np.arange(1, 13).reshape(3, 4)
transposed = matrix.T
as_2x6 = matrix.reshape(2, 6)
as_6x2 = matrix.reshape(6, 2)
for name, array in [("Oryginalna", matrix), ("Transponowana", transposed),
                    ("Reshape (2, 6)", as_2x6), ("Reshape (6, 2)", as_6x2)]:
    print(f"{name}, shape={array.shape}:\n{array}\n")
print("Podsumowanie: wykonano transpozycję i reshape macierzy 3×4.")
