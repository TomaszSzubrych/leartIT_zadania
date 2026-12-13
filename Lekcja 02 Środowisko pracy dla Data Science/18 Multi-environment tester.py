"""Zadanie 18: Multi-environment tester — uruchamianie tego samego kodu w dostępnych środowiskach."""
import os
import shutil
import subprocess
import sys
import tempfile
import time
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")

# Prosty skrypt testowy do uruchomienia w każdym wykrytym środowisku
TEST_CODE = """
import platform
import math
res = round(sum(math.sin(i) ** 2 + math.cos(i) ** 2 for i in range(10000)), 6)
print(f"PYTHON={platform.python_version()}|RESULT={res}")
"""


def run_in_env(name, cmd):
    t0 = time.perf_counter()
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        elapsed = time.perf_counter() - t0
        if proc.returncode == 0:
            return {"Środowisko": name, "Status": "OK", "Czas_s": elapsed, "Wynik": proc.stdout.strip()}
        return {"Środowisko": name, "Status": "BŁĄD", "Czas_s": elapsed, "Wynik": proc.stderr.strip()[:80]}
    except Exception as e:
        return {"Środowisko": name, "Status": "NIEDOSTĘPNE", "Czas_s": 0.0, "Wynik": str(e)}


def main():
    script_path = os.path.join(tempfile.gettempdir(), "multi_env_test.py")
    with open(script_path, "w", encoding="utf-8") as f:
        f.write(TEST_CODE)

    # Lista środowisk do sprawdzenia
    candidates = [
        ("Aktywne venv Python", [sys.executable, script_path]),
    ]

    # Sprawdzenie systemowego Pythona (jeśli inny niż venv)
    sys_python = shutil.which("python")
    if sys_python and os.path.normcase(sys_python) != os.path.normcase(sys.executable):
        candidates.append(("Systemowy Python", [sys_python, script_path]))

    # Sprawdzenie Dockera
    if shutil.which("docker"):
        candidates.append(("Docker (python:3.11-slim)", ["docker", "run", "--rm", "-v", f"{script_path}:/test.py", "python:3.11-slim", "python", "/test.py"]))
    else:
        candidates.append(("Docker container", None))

    # Google Colab wymaga ręcznego uruchomienia w przeglądarce / API
    candidates.append(("Google Colab (chmura)", None))

    rows = []
    for name, cmd in candidates:
        if cmd is None:
            rows.append({"Środowisko": name, "Status": "POMINIĘTE", "Czas_s": 0.0, "Wynik": "Brak lokalnego dostępu (uruchom ręcznie)"})
        else:
            rows.append(run_in_env(name, cmd))

    df = pd.DataFrame(rows)
    print("=== RAPORT MULTI-ENVIRONMENT TESTER ===")
    print(df.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

    # Porównanie wyników numerycznych między środowiskami, które zakończyły się OK
    ok_results = [r["Wynik"].split("RESULT=")[-1] for r in rows if r["Status"] == "OK" and "RESULT=" in r["Wynik"]]
    if ok_results:
        identical = len(set(ok_results)) == 1
        print(f"\nCzy wyniki są identyczne we wszystkich uruchomionych środowiskach? {'TAK' if identical else 'NIE'}")


if __name__ == "__main__":
    main()
