"""Zadanie 1: funkcja sigmoidalna od podstaw (bez bibliotek) i weryfikacja jej własności."""
import math
import sys
sys.stdout.reconfigure(encoding="utf-8")


def sigmoid(z):
    """σ(z) = 1 / (1 + e^(-z)); stabilna numerycznie wersja dla dużych |z|."""
    if z >= 0:
        return 1 / (1 + math.exp(-z))
    e = math.exp(z)  # dla z < 0 unikamy przepełnienia w exp(-z)
    return e / (1 + e)


z_values = [-10, -5, -2, 0, 2, 5, 10]
print(f"{'z':>5} | {'σ(z)':>10} | {'σ(-z)':>10} | {'σ(z)+σ(-z)':>11}")
print("-" * 46)
for z in z_values:
    s, s_neg = sigmoid(z), sigmoid(-z)
    print(f"{z:>5} | {s:>10.6f} | {s_neg:>10.6f} | {s + s_neg:>11.6f}")

# Weryfikacja własności: σ(0) = 0.5 oraz symetria σ(z) + σ(-z) = 1.
assert sigmoid(0) == 0.5
assert all(abs(sigmoid(z) + sigmoid(-z) - 1) < 1e-12 for z in z_values)
print("\nσ(0) = 0.5 ✔")
print("σ(z) + σ(-z) = 1 dla wszystkich z ✔")
print("Wniosek: sigmoida mapuje R → (0, 1), jest symetryczna względem punktu (0, 0.5),"
      " a dla |z| ≥ 5 szybko nasyca się w okolicach 0 lub 1.")
