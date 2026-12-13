"""Zadanie 5: utworzenie standardowej struktury folderów dla projektu analizy sprzedaży."""
import os
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")


def create_sales_project(base_path, project_name="sales_analysis"):
    """Tworzy strukturę folderów i podstawowe pliki konfiguracyjne projektu."""
    root = os.path.join(base_path, project_name)
    subfolders = [
        "data/raw",
        "data/processed",
        "notebooks",
        "src",
        "models",
        "reports",
    ]

    os.makedirs(root, exist_ok=True)
    print(f"Utworzono główny folder: {root}")

    for folder in subfolders:
        path = os.path.join(root, folder)
        os.makedirs(path, exist_ok=True)
        print(f"  ├── {folder}/")

    readme_content = (
        "# Sales Analysis\n\n"
        "Projekt analizy danych sprzedażowych.\n\n"
        "## Struktura\n"
        "- `data/raw/` — surowe dane (niemodyfikowane)\n"
        "- `data/processed/` — przetworzone dane\n"
        "- `notebooks/` — notatniki Jupyter\n"
        "- `src/` — skrypty Pythona\n"
        "- `models/` — wytrenowane modele\n"
        "- `reports/` — raporty i wykresy\n"
    )
    with open(os.path.join(root, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme_content)

    gitignore_content = "data/raw/\n__pycache__/\n*.pyc\n.ipynb_checkpoints/\nvenv/\n"
    with open(os.path.join(root, ".gitignore"), "w", encoding="utf-8") as f:
        f.write(gitignore_content)

    print("  ├── README.md")
    print("  └── .gitignore")
    return root


if __name__ == "__main__":
    # Tworzymy strukturę w katalogu tymczasowym, żeby nie zaśmiecać folderu lekcji
    created = create_sales_project(tempfile.gettempdir(), "sales_analysis")
    print(f"\nGotowe! Struktura projektu sales_analysis utworzona w: {created}")
