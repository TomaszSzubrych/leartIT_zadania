"""Zadanie 17: Smart Dependency Manager — analiza importów w notatniku .ipynb i raport Markdown."""
import ast
import json
import os
import sys
import tempfile
from importlib.metadata import distributions

sys.stdout.reconfigure(encoding="utf-8")

# Mapowanie nazw modułów na nazwy pakietów pip
IMPORT_TO_PIP = {
    "sklearn": "scikit-learn",
    "cv2": "opencv-python",
    "PIL": "Pillow",
    "yaml": "PyYAML",
}

# Sugestie lżejszych alternatyw
LIGHTER_ALTERNATIVES = {
    "pandas": "polars lub moduł csv (dla prostych plików)",
    "tensorflow": "scikit-learn (dla prostych modeli) lub onnxruntime do inferencji",
    "plotly": "matplotlib (lżejsze statyczne wykresy)",
    "seaborn": "matplotlib (mniej zależności)",
}

STDLIB = getattr(sys, "stdlib_module_names", {"os", "sys", "json", "math", "time", "re", "random", "datetime"})


def analyze_notebook_dependencies(ipynb_path, out_req_path, out_md_path):
    with open(ipynb_path, "r", encoding="utf-8") as f:
        nb = json.load(f)

    imports = set()
    for cell in nb.get("cells", []):
        if cell.get("cell_type") != "code":
            continue
        code = "\n".join(
            line for line in "".join(cell.get("source", [])).splitlines()
            if not line.lstrip().startswith(("%", "!"))
        )
        try:
            tree = ast.parse(code)
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        imports.add(alias.name.split(".")[0])
                elif isinstance(node, ast.ImportFrom) and node.module:
                    imports.add(node.module.split(".")[0])
        except SyntaxError:
            pass

    installed = {
        d.metadata["Name"].lower(): d.version
        for d in distributions()
        if d.metadata.get("Name")
    }

    external = sorted(m for m in imports if m not in STDLIB)
    installed_reqs = []
    missing = []
    suggestions = []

    for mod in external:
        pip_name = IMPORT_TO_PIP.get(mod, mod)
        ver = installed.get(pip_name.lower())
        if ver:
            installed_reqs.append(f"{pip_name}=={ver}")
        else:
            missing.append(pip_name)
        if pip_name.lower() in LIGHTER_ALTERNATIVES:
            suggestions.append(f"- `{pip_name}` -> rozważ: {LIGHTER_ALTERNATIVES[pip_name.lower()]}")

    with open(out_req_path, "w", encoding="utf-8") as f:
        f.write("\n".join(installed_reqs) + ("\n" if installed_reqs else ""))

    md_lines = [
        "# Smart Dependency Manager — Raport",
        f"\nAnalizowany notatnik: `{ipynb_path}`",
        "\n## Zainstalowane zależności (minimalny requirements.txt)",
        *[f"- `{r}`" for r in installed_reqs],
        "\n## Brakujące pakiety",
        *([f"- `{m}`" for m in missing] if missing else ["- Brak brakujących pakietów"]),
        "\n## Sugestie lżejszych alternatyw (Green IT)",
        *(suggestions if suggestions else ["- Brak dodatkowych sugestii"]),
    ]
    md_text = "\n".join(md_lines) + "\n"
    with open(out_md_path, "w", encoding="utf-8") as f:
        f.write(md_text)

    print(md_text)
    print(f"Zapisano requirements.txt: {out_req_path}")
    print(f"Zapisano raport Markdown:  {out_md_path}")


if __name__ == "__main__":
    tmp = tempfile.gettempdir()
    sample_nb = os.path.join(tmp, "dep_test.ipynb")
    with open(sample_nb, "w", encoding="utf-8") as f:
        json.dump({
            "cells": [
                {"cell_type": "code", "source": ["import numpy as np\n", "import pandas as pd\n", "import plotly\n", "from sklearn.linear_model import Ridge\n"]}
            ],
            "metadata": {}, "nbformat": 4, "nbformat_minor": 5,
        }, f)

    analyze_notebook_dependencies(
        sample_nb,
        os.path.join(tmp, "minimal_requirements.txt"),
        os.path.join(tmp, "dependency_report.md"),
    )
