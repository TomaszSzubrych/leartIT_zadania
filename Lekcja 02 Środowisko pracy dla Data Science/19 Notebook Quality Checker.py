"""Zadanie 19: Notebook Quality Checker — audyt jakości pliku .ipynb (wynik 0–100 + rekomendacje)."""
import json
import os
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")


def audit_notebook(ipynb_path):
    """Ocenia notatnik Jupyter pod kątem dobrych praktyk i zwraca wynik 0-100 oraz listę zaleceń."""
    with open(ipynb_path, "r", encoding="utf-8") as f:
        nb = json.load(f)

    cells = nb.get("cells", [])
    total_cells = len(cells)
    md_cells = [c for c in cells if c.get("cell_type") == "markdown"]
    code_cells = [c for c in cells if c.get("cell_type") == "code"]

    all_code = "\n".join("".join(c.get("source", [])) for c in code_cells)
    score = 0
    recommendations = []

    # 1. Udział komórek Markdown (>= 20%) — 20 pkt
    md_ratio = len(md_cells) / total_cells if total_cells else 0
    if md_ratio >= 0.20:
        score += 20
    else:
        recommendations.append(f"Dodaj więcej komórek Markdown (obecnie {md_ratio:.0%}, minimum 20%).")

    # 2. Komentarze w kodzie — 15 pkt
    comment_lines = sum(1 for line in all_code.splitlines() if line.lstrip().startswith("#"))
    if comment_lines >= 3:
        score += 15
    else:
        recommendations.append("Dodaj komentarze wyjaśniające kluczowe kroki w kodzie.")

    # 3. Ustawione random seeds — 20 pkt
    if any(k in all_code for k in ["random_state", "np.random.seed", "default_rng", "random.seed"]):
        score += 20
    else:
        recommendations.append("Ustaw random seed (np. np.random.seed(42)), aby wyniki były powtarzalne.")

    # 4. Zapisywanie wykresów — 15 pkt
    if "savefig" in all_code:
        score += 15
    else:
        recommendations.append("Zapisuj ważne wykresy do plików (plt.savefig).")

    # 5. Magic commands (%matplotlib, %time itp.) — 10 pkt
    if any(line.lstrip().startswith("%") for line in all_code.splitlines()):
        score += 10
    else:
        recommendations.append("Rozważ użycie magic commands (np. %time lub %matplotlib inline).")

    # 6. Złożoność komórek (długość i zagnieżdżenie) — 20 pkt
    max_lines = max((len("".join(c.get("source", [])).splitlines()) for c in code_cells), default=0)
    max_indent = max(
        ((len(line) - len(line.lstrip(" "))) // 4 for line in all_code.splitlines() if line.strip()),
        default=0,
    )
    if max_lines <= 40 and max_indent <= 3:
        score += 20
    else:
        score += 10
        recommendations.append(
            f"Podziel długie/mocno zagnieżdżone komórki (max linii: {max_lines}, max zagnieżdżenie: {max_indent})."
        )

    print(f"=== AUDYT JAKOŚCI NOTATNIKA: {os.path.basename(ipynb_path)} ===")
    print(f"Komórki ogółem: {total_cells} (Markdown: {len(md_cells)}, Kod: {len(code_cells)})")
    print(f"Quality Score:  {score}/100")
    print("\nRekomendacje do poprawy:")
    if recommendations:
        for r in recommendations:
            print(f" - {r}")
    else:
        print(" - Świetna robota! Notatnik spełnia wszystkie sprawdzane kryteria.")

    return score, recommendations


if __name__ == "__main__":
    # Test na notatniku z Zadania 6 (lub na przykładowym tymczasowym, jeśli nie istnieje)
    local_nb = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lesson02_practice.ipynb")
    if os.path.exists(local_nb):
        audit_notebook(local_nb)
    else:
        tmp_nb = os.path.join(tempfile.gettempdir(), "quality_test.ipynb")
        with open(tmp_nb, "w", encoding="utf-8") as f:
            json.dump({
                "cells": [
                    {"cell_type": "markdown", "source": ["# Analiza\n"]},
                    {"cell_type": "code", "source": ["# Importy\n", "import numpy as np\n", "np.random.seed(42)\n"]},
                ],
                "metadata": {}, "nbformat": 4, "nbformat_minor": 5,
            }, f)
        audit_notebook(tmp_nb)
