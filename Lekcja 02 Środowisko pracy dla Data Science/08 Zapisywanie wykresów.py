"""Zadanie 8: wykres słupkowy zużycia energii 3 urządzeń i zapis do energy_comparison.png."""
import os
import sys
import tempfile
import matplotlib.pyplot as plt

sys.stdout.reconfigure(encoding="utf-8")

devices = ["Laptop", "Desktop", "Server"]
energy_wh = [30, 150, 400]
colors = ["green", "orange", "red"]

plt.figure(figsize=(8, 5))
bars = plt.bar(devices, energy_wh, color=colors, edgecolor="black", linewidth=1.2)
plt.xlabel("Urządzenie")
plt.ylabel("Zużycie energii (Wh)")
plt.title("Porównanie zużycia energii różnych urządzeń")
plt.grid(axis="y", alpha=0.3)

for bar in bars:
    h = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, h + 8, f"{h} Wh", ha="center", fontweight="bold")

plt.ylim(0, 460)
plt.tight_layout()

# Zapis wykresu do pliku energy_comparison.png (w katalogu tymczasowym przy uruchomieniu testowym)
out_path = os.path.join(tempfile.gettempdir(), "energy_comparison.png")
plt.savefig(out_path, dpi=100)
print(f"Wykres zapisany jako: {out_path}")
plt.show()
