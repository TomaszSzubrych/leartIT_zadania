"""Zadanie 11: funkcja generate_environment_report(output_dir) zapisująca raport środowiska do JSON."""
import json
import os
import platform
import sys
import tempfile
from datetime import datetime
from importlib.metadata import distributions
import psutil

sys.stdout.reconfigure(encoding="utf-8")


def generate_environment_report(output_dir):
    """Zbiera >=8 informacji o środowisku i zasobach i zapisuje raport JSON z timestampem."""
    os.makedirs(output_dir, exist_ok=True)

    # Sprawdzenie GPU (opcjonalnie przez PyTorch)
    gpu_info = "Niedostępne"
    try:
        import torch

        if torch.cuda.is_available():
            gpu_info = torch.cuda.get_device_name(0)
    except ImportError:
        gpu_info = "Brak PyTorch (nie sprawdzono)"

    # Lista podstawowych bibliotek i ich wersji
    key_libs = ["numpy", "pandas", "matplotlib", "scikit-learn", "seaborn", "psutil"]
    installed_map = {
        d.metadata["Name"].lower(): d.version
        for d in distributions()
        if d.metadata.get("Name")
    }
    libs_versions = {lib: installed_map.get(lib, "niezainstalowana") for lib in key_libs}

    ram = psutil.virtual_memory()
    report = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "python_version": platform.python_version(),
        "python_executable": sys.executable,
        "os_system": platform.system(),
        "os_release": platform.release(),
        "machine": platform.machine(),
        "cpu_cores_logical": psutil.cpu_count(logical=True),
        "cpu_cores_physical": psutil.cpu_count(logical=False),
        "ram_total_gb": round(ram.total / (1024 ** 3), 2),
        "ram_available_gb": round(ram.available / (1024 ** 3), 2),
        "gpu": gpu_info,
        "installed_packages_count": len(installed_map),
        "key_libraries": libs_versions,
    }

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = os.path.join(output_dir, f"environment_report_{ts}.json")
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    return filepath


if __name__ == "__main__":
    saved_path = generate_environment_report(tempfile.gettempdir())
    print(f"Raport zapisany w: {saved_path}\n")
    with open(saved_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    print(f"Liczba pól w raporcie JSON: {len(data)}")
    print(json.dumps(data, indent=2, ensure_ascii=False))
