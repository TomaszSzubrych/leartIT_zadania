"""Zadanie 10: symulacja i analiza zużycia zasobów przez 5 różnych modeli ML (50 wierszy)."""
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

sys.stdout.reconfigure(encoding="utf-8")

rng = np.random.default_rng(42)

# 5 modeli po 10 pomiarów = 50 wierszy
models_spec = [
    ("LogisticRegression", (1, 5), (20, 45), (0.5, 2.0)),
    ("DecisionTree", (2, 8), (25, 55), (0.8, 3.0)),
    ("RandomForest", (10, 35), (50, 85), (2.0, 8.0)),
    ("XGBoost", (15, 45), (60, 95), (3.0, 10.0)),
    ("NeuralNetwork", (40, 120), (75, 100), (6.0, 24.0)),
]

rows = []
for name, t_range, cpu_range, ram_range in models_spec:
    for _ in range(10):
        t_min = rng.uniform(*t_range)
        cpu = rng.uniform(*cpu_range)
        ram = rng.uniform(*ram_range)
        # Prosta estymacja zużycia energii w kWh
        energy_kwh = (t_min / 60.0) * (cpu / 100.0 * 0.25 + ram / 32.0 * 0.08)
        rows.append({
            "model_name": name,
            "training_time_min": round(t_min, 2),
            "cpu_percent": round(cpu, 1),
            "ram_gb": round(ram, 2),
            "energy_kwh": round(energy_kwh, 5),
        })

df = pd.DataFrame(rows)
print(f"Rozmiar datasetu: {df.shape}")
print("\nPrzykładowe wiersze:")
print(df.head().to_string(index=False))

# Średnie zużycie zasobów dla każdego modelu
summary = df.groupby("model_name", as_index=False).mean().sort_values("energy_kwh")
print("\n=== ŚREDNIE ZUŻYCIE ZASOBÓW PER MODEL ===")
print(summary.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

best_model = summary.iloc[0]["model_name"]
worst_model = summary.iloc[-1]["model_name"]

# Wykres słupkowy średniego zużycia energii
plt.figure(figsize=(9, 4.5))
colors = ["green" if m == best_model else "steelblue" for m in summary["model_name"]]
plt.bar(summary["model_name"], summary["energy_kwh"], color=colors, edgecolor="black")
plt.ylabel("Średnie zużycie energii (kWh)")
plt.title("Porównanie energooszczędności 5 modeli ML")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

print("\nWnioski:")
print(f"- Najbardziej energooszczędny model: {best_model}.")
print(f"- Najwięcej energii zużywa: {worst_model} (długi czas treningu i duże użycie CPU/RAM).")
print("- Warto zaczynać od prostszych modeli (np. regresja logistyczna) zanim sięgniemy po sieci neuronowe.")
