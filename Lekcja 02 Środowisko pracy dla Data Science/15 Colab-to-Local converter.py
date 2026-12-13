"""Zadanie 15: konwerter notatnika Google Colab na lokalny Jupyter Notebook."""
import json
import os
import re
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")

COLAB_PATTERNS = [
    "from google.colab",
    "import google.colab",
    "drive.mount(",
    "!pip install",
    "!apt-get",
]


def is_colab_cell(source_text):
    return any(pat in source_text for pat in COLAB_PATTERNS)


def extract_packages_from_code(source_text):
    """Wyciąga nazwy głównych bibliotek z importów oraz komend !pip install."""
    pkgs = set()
    for match in re.findall(r"!pip\s+install\s+(?:-q\s+)?([A-Za-z0-9_\-\s]+)", source_text):
        for token in match.split():
            if not token.startswith("-"):
                pkgs.add(token)
    for match in re.findall(r"^\s*(?:import|from)\s+([A-Za-z0-9_]+)", source_text, re.MULTILINE):
        if match not in {"os", "sys", "re", "json", "math", "time", "datetime", "random", "google"}:
            pkgs.add(match)
    return pkgs


def convert_colab_to_local(input_ipynb, output_ipynb, requirements_path):
    """Usuwa kod specyficzny dla Colab, podmienia ścieżki Drive i generuje requirements.txt."""
    with open(input_ipynb, "r", encoding="utf-8") as f:
        nb = json.load(f)

    new_cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# Konfiguracja lokalnego środowiska (venv)\n",
                "Przed uruchomieniem notatnika utwórz środowisko i zainstaluj pakiety:\n",
                "```bash\n",
                "python -m venv venv\n",
                "pip install -r requirements.txt\n",
                "```\n",
            ],
        }
    ]

    detected_pkgs = set()
    removed_count = 0

    for cell in nb.get("cells", []):
        source_text = "".join(cell.get("source", []))
        detected_pkgs.update(extract_packages_from_code(source_text))

        if cell.get("cell_type") == "code" and is_colab_cell(source_text):
            removed_count += 1
            continue

        # Zamiana ścieżek Google Drive na lokalny folder ./data/
        updated = source_text.replace("/content/drive/MyDrive/", "./data/")
        updated = updated.replace("/content/drive/", "./data/")
        updated_cell = dict(cell)
        updated_cell["source"] = [line + "\n" for line in updated.splitlines()]
        new_cells.append(updated_cell)

    out_nb = dict(nb)
    out_nb["cells"] = new_cells

    with open(output_ipynb, "w", encoding="utf-8") as f:
        json.dump(out_nb, f, indent=2, ensure_ascii=False)

    with open(requirements_path, "w", encoding="utf-8") as f:
        for pkg in sorted(detected_pkgs):
            f.write(pkg + "\n")

    print(f"Usunięto komórek Colab-specific: {removed_count}")
    print(f"Zapisano lokalny notatnik:       {output_ipynb}")
    print(f"Wygenerowano requirements.txt:   {requirements_path} ({sorted(detected_pkgs)})")


if __name__ == "__main__":
    tmp_dir = tempfile.gettempdir()
    colab_nb_path = os.path.join(tmp_dir, "demo_colab.ipynb")
    local_nb_path = os.path.join(tmp_dir, "demo_local.ipynb")
    req_path = os.path.join(tmp_dir, "demo_local_requirements.txt")

    demo_colab_nb = {
        "cells": [
            {"cell_type": "code", "source": ["from google.colab import drive\n", "drive.mount('/content/drive')\n"]},
            {"cell_type": "code", "source": ["!pip install -q seaborn\n"]},
            {"cell_type": "code", "source": ["import pandas as pd\n", "path = '/content/drive/MyDrive/dane.csv'\n"]},
        ],
        "metadata": {},
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    with open(colab_nb_path, "w", encoding="utf-8") as f:
        json.dump(demo_colab_nb, f)

    convert_colab_to_local(colab_nb_path, local_nb_path, req_path)
