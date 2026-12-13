"""Zadanie 3: instalacja bibliotek w Google Colab i sprawdzenie ich wersji.

W Google Colab w komórce notatnika uruchamiamy:
    !pip install -q seaborn plotly ydata-profiling
"""
import importlib
import sys

sys.stdout.reconfigure(encoding="utf-8")

# Lista bibliotek do sprawdzenia (pandas-profiling zostało zastąpione przez ydata-profiling)
libraries = [
    ("seaborn", "seaborn"),
    ("plotly", "plotly"),
    ("pandas-profiling", "pandas_profiling"),
    ("ydata-profiling", "ydata_profiling"),
]

print("=== SPRAWDZENIE ZAINSTALOWANYCH BIBLIOTEK ===")
for display_name, module_name in libraries:
    try:
        mod = importlib.import_module(module_name)
        version = getattr(mod, "__version__", "brak informacji o wersji")
        print(f"[OK] {display_name:18s} -> wersja: {version}")
    except ImportError:
        print(f"[BRAK] {display_name:16s} -> zainstaluj przez: pip install {display_name}")
