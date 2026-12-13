"""Zadanie 16: Energy Benchmark Suite — porównanie czasu i szacowanego zużycia energii >=10 operacji."""
import sys
import time
import numpy as np
import pandas as pd
import psutil
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression

sys.stdout.reconfigure(encoding="utf-8")


def benchmark(name, func):
    """Mierzy czas wykonania, obciążenie CPU i szacuje zużycie energii w mWh."""
    psutil.cpu_percent(interval=None)
    t0 = time.perf_counter()
    func()
    elapsed = time.perf_counter() - t0
    cpu = max(psutil.cpu_percent(interval=None), 10.0)
    # Uproszczony wzór: 45W przy 100% CPU -> przeliczone na mWh
    energy_mwh = (cpu / 100.0) * 45.0 * (elapsed / 3600.0) * 1000.0
    return {"Operacja": name, "Czas_ms": elapsed * 1000.0, "CPU_%": cpu, "Energia_mWh": energy_mwh}


# Przygotowanie danych testowych
rng = np.random.default_rng(42)
arr = rng.random(200_000)
py_list = arr.tolist()
df = pd.DataFrame({"a": rng.random(15_000), "b": rng.random(15_000)})
X_ml, y_ml = make_classification(n_samples=1500, n_features=20, random_state=42)

# Definicja 10 operacji do porównania
operations = [
    ("1. NumPy sum()", lambda: float(np.sum(arr))),
    ("2. Python pętla sum", lambda: sum(x for x in py_list)),
    ("3. NumPy kwadrat (wektorowo)", lambda: arr ** 2),
    ("4. Python list comprehension", lambda: [x * x for x in py_list]),
    ("5. Pandas wektorowo (a + b)", lambda: df["a"] + df["b"]),
    ("6. Pandas iterrows()", lambda: [r["a"] + r["b"] for _, r in df.iterrows()]),
    ("7. Matplotlib wykres (render)", lambda: _render_mpl(arr[:2000])),
    ("8. Sklearn LogisticRegression", lambda: LogisticRegression(max_iter=300).fit(X_ml, y_ml)),
    ("9. Sklearn RandomForest", lambda: RandomForestClassifier(n_estimators=50, random_state=42).fit(X_ml, y_ml)),
    ("10. Boosting (XGBoost/GB)", lambda: _train_boosting(X_ml, y_ml)),
]


def _render_mpl(values):
    fig, ax = plt.subplots()
    ax.plot(values)
    fig.canvas.draw()
    plt.close(fig)


def _train_boosting(X, y):
    try:
        from xgboost import XGBClassifier
        XGBClassifier(n_estimators=50, verbosity=0, random_state=42).fit(X, y)
    except ImportError:
        GradientBoostingClassifier(n_estimators=50, random_state=42).fit(X, y)


results = [benchmark(name, fn) for name, fn in operations]
res_df = pd.DataFrame(results).sort_values("Czas_ms")

print("=== ENERGY BENCHMARK SUITE (10 operacji) ===")
print(res_df.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

# Wykres porównawczy czasu (skala log)
plt.figure(figsize=(10, 5.5))
plt.barh(res_df["Operacja"], res_df["Czas_ms"], color="seagreen")
plt.xscale("log")
plt.xlabel("Czas wykonania (ms, skala log)")
plt.title("Porównanie wydajności i efektywności operacji Data Science")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.show()

print("\nRekomendacje Green IT (co jest bardziej 'green'):")
print("- Operacje wektorowe w NumPy są wielokrotnie szybsze i bardziej energooszczędne niż pętle Pythona.")
print("- W Pandas unikaj iterrows() — operacje na kolumnach zużywają ułamek czasu i energii.")
print("- LogisticRegression jest znacznie tańsza obliczeniowo niż RandomForest czy Boosting — zacznij od niej.")
