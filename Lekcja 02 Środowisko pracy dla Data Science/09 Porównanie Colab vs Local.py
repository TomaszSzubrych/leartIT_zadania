"""Zadanie 9: tabela porównawcza Google Colab vs Jupyter Notebook lokalnie + eksport do CSV."""
import os
import sys
import tempfile
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

sys.stdout.reconfigure(encoding="utf-8")

comparison_data = {
    "Feature": [
        "Koszt",
        "Dostęp do GPU",
        "Praca offline",
        "Limity czasowe",
        "Kontrola środowiska",
    ],
    "Google Colab": [
        "Darmowy (plan podstawowy) / płatny Pro",
        "Tak (darmowe T4 z limitami)",
        "Nie (wymaga internetu)",
        "Tak (~12h sesja, rozłączanie przy bezczynności)",
        "Ograniczona (reset po każdej sesji)",
    ],
    "Jupyter Local": [
        "Darmowy (koszt własnego sprzętu i prądu)",
        "Tylko jeśli komputer ma własne GPU",
        "Tak (pełna praca offline)",
        "Brak limitów czasowych",
        "Pełna (venv, dowolne wersje pakietów)",
    ],
}

df = pd.DataFrame(comparison_data)
print("=== PORÓWNANIE: GOOGLE COLAB VS JUPYTER LOCAL ===")
print(df.to_string(index=False))

# Eksport do CSV
csv_path = os.path.join(tempfile.gettempdir(), "colab_vs_local.csv")
df.to_csv(csv_path, index=False, encoding="utf-8")
print(f"\nWyeksportowano tabelę do CSV: {csv_path}")

# Bonus: prosta wizualizacja ocen w skali 1–5
categories = ["Brak kosztów\nstartowych", "Dostęp\ndo GPU", "Praca\noffline", "Brak limitów\nczasu", "Kontrola\nśrodowiska"]
colab_scores = [5, 4, 1, 2, 2]
local_scores = [4, 2, 5, 5, 5]

x = np.arange(len(categories))
width = 0.35

plt.figure(figsize=(9, 4.5))
plt.bar(x - width / 2, colab_scores, width, label="Google Colab", color="steelblue")
plt.bar(x + width / 2, local_scores, width, label="Jupyter Local", color="seagreen")
plt.xticks(x, categories)
plt.ylabel("Ocena (1-5)")
plt.ylim(0, 6)
plt.title("Porównanie możliwości: Google Colab vs Jupyter Local")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()
