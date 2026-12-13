"""Zadanie 6: utworzenie Jupyter Notebooka lesson02_practice.ipynb z szablonem 4 sekcji."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")


def build_notebook():
    """Zwraca strukturę JSON notatnika z 4 sekcjami zgodnymi z dobrymi praktykami."""
    cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# Lekcja 02 — Praktyka z szablonem notatnika\n",
                "Autor: Student Data Science\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# ============================================\n",
                "# SEKCJA 1: IMPORTY\n",
                "# ============================================\n",
                "import pandas as pd\n",
                "import numpy as np\n",
                "import matplotlib.pyplot as plt\n",
                "\n",
                "print('Biblioteki zaimportowane poprawnie!')\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# ============================================\n",
                "# SEKCJA 2: KONFIGURACJA\n",
                "# ============================================\n",
                "RANDOM_STATE = 42\n",
                "np.random.seed(RANDOM_STATE)\n",
                "print(f'Ustawiono random seed = {RANDOM_STATE}')\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# ============================================\n",
                "# SEKCJA 3: UTWORZENIE PRZYKŁADOWEGO DATASETU (100 wierszy, 3 kolumny)\n",
                "# ============================================\n",
                "df = pd.DataFrame({\n",
                "    'czas_treningu_min': np.random.uniform(5, 120, 100),\n",
                "    'zuzycie_ram_gb': np.random.uniform(1, 16, 100),\n",
                "    'accuracy': np.random.uniform(0.70, 0.98, 100),\n",
                "})\n",
                "print('Rozmiar datasetu:', df.shape)\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# ============================================\n",
                "# SEKCJA 4: PODSTAWOWA EKSPLORACJA\n",
                "# ============================================\n",
                "print('--- Pierwsze 5 wierszy ---')\n",
                "print(df.head())\n",
                "print('\\n--- Informacje o kolumnach ---')\n",
                "df.info()\n",
                "print('\\n--- Statystyki opisowe ---')\n",
                "print(df.describe())\n",
            ],
        },
    ]

    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python", "version": "3.11"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


if __name__ == "__main__":
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lesson02_practice.ipynb")
    notebook = build_notebook()
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(notebook, f, indent=2, ensure_ascii=False)
    print(f"Utworzono notatnik: {output_path}")
