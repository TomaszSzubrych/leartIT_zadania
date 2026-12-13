"""Zadanie 7: monitoring zużycia CPU i RAM przed i po odwracaniu macierzy 1000x1000."""
import sys
import time
import numpy as np
import psutil

sys.stdout.reconfigure(encoding="utf-8")

# Pomiar zasobów PRZED obliczeniami
cpu_before = psutil.cpu_percent(interval=0.5)
ram_before_mb = psutil.virtual_memory().used / (1024 ** 2)
start_time = time.perf_counter()

# Obliczenie: macierz 1000x1000 i jej odwrotność
rng = np.random.default_rng(42)
matrix = rng.random((1000, 1000))
# Dodajemy macierz jednostkową, żeby mieć pewność, że macierz jest dobrze uwarunkowana i odwracalna
matrix_inv = np.linalg.inv(matrix @ matrix.T + np.eye(1000))

# Pomiar zasobów PO obliczeniach
duration = time.perf_counter() - start_time
cpu_after = psutil.cpu_percent(interval=0.5)
ram_after_mb = psutil.virtual_memory().used / (1024 ** 2)
ram_diff_mb = ram_after_mb - ram_before_mb

print("=== RAPORT ZUŻYCIA ZASOBÓW (macierz 1000x1000) ===")
print(f"Czas obliczeń:    {duration:.4f} s")
print(f"CPU przed:        {cpu_before:.1f}%")
print(f"CPU po:           {cpu_after:.1f}%")
print(f"RAM przed:        {ram_before_mb:.2f} MB")
print(f"RAM po:           {ram_after_mb:.2f} MB")
print(f"Różnica RAM:      {ram_diff_mb:+.2f} MB")
print(f"Kształt wyniku:   {matrix_inv.shape}")
