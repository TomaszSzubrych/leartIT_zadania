"""Zadanie 13: automatyczny setup nowego projektu Data Science (foldery, git, venv, szablon .ipynb)."""
import argparse
import json
import os
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")


def setup_project(project_name, base_dir=None, create_venv=False, install_packages=False):
    """Automatycznie przygotowuje strukturę nowego projektu DS i zwraca raport kroków."""
    if base_dir is None:
        base_dir = tempfile.gettempdir()
    root = os.path.join(base_dir, project_name)
    steps_report = []

    # 1. Struktura folderów
    folders = [
        "data/raw",
        "data/processed",
        "notebooks",
        "src",
        "models",
        "reports/figures",
    ]
    os.makedirs(root, exist_ok=True)
    for folder in folders:
        os.makedirs(os.path.join(root, folder), exist_ok=True)
    steps_report.append(f"[OK] Utworzono strukturę folderów w {root}")

    # 2. README.md i .gitignore
    with open(os.path.join(root, "README.md"), "w", encoding="utf-8") as f:
        f.write(f"# {project_name}\n\nProjekt Data Science utworzony automatycznie.\n")
    with open(os.path.join(root, ".gitignore"), "w", encoding="utf-8") as f:
        f.write("data/raw/\nvenv/\n__pycache__/\n*.pyc\n.ipynb_checkpoints/\n")
    steps_report.append("[OK] Utworzono README.md oraz .gitignore")

    # 3. Template Jupyter Notebook
    nb = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [f"# {project_name} — Eksploracja danych\n"],
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "import numpy as np\n",
                    "import pandas as pd\n",
                    "RANDOM_STATE = 42\n",
                    "np.random.seed(RANDOM_STATE)\n",
                ],
            },
        ],
        "metadata": {},
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    nb_path = os.path.join(root, "notebooks", "01_eda_template.ipynb")
    with open(nb_path, "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=2, ensure_ascii=False)
    steps_report.append(f"[OK] Wygenerowano szablon notatnika: {nb_path}")

    # 4. Inicjalizacja repozytorium git
    git_res = subprocess.run(["git", "init", root], capture_output=True, text=True)
    if git_res.returncode == 0:
        steps_report.append("[OK] Zainicjalizowano repozytorium git (git init)")
    else:
        steps_report.append(f"[UWAGA] git init nie powiódł się: {git_res.stderr.strip()}")

    # 5. Tworzenie venv i opcjonalna instalacja pakietów
    venv_path = os.path.join(root, "venv")
    if create_venv:
        subprocess.run([sys.executable, "-m", "venv", venv_path], check=True)
        steps_report.append(f"[OK] Utworzono wirtualne środowisko: {venv_path}")
        if install_packages:
            pip_exe = os.path.join(venv_path, "Scripts", "pip.exe") if os.name == "nt" else os.path.join(venv_path, "bin", "pip")
            subprocess.run([pip_exe, "install", "-q", "numpy", "pandas", "matplotlib"], check=True)
            steps_report.append("[OK] Zainstalowano podstawowe pakiety (numpy, pandas, matplotlib)")
    else:
        steps_report.append("[INFO] Pominięto tworzenie venv (uruchom z flagą --venv, aby utworzyć)")

    print("=== RAPORT SETUPU PROJEKTU ===")
    for line in steps_report:
        print(line)
    return root, steps_report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Automatyczny setup projektu Data Science")
    parser.add_argument("project_name", nargs="?", default="demo_ds_project", help="Nazwa projektu")
    parser.add_argument("--venv", action="store_true", help="Utwórz wirtualne środowisko venv")
    parser.add_argument("--install", action="store_true", help="Zainstaluj podstawowe pakiety w venv")
    args = parser.parse_args()

    setup_project(args.project_name, create_venv=args.venv, install_packages=args.install)
