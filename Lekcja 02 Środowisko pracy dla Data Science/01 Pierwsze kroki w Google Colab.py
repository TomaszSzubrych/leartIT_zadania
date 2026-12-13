"""Zadanie 1: pierwsze kroki w Google Colab — sprawdzenie systemu, RAM i GPU."""
import platform
import sys
import psutil

sys.stdout.reconfigure(encoding="utf-8")

# Informacje o systemie operacyjnym
print("=== INFORMACJE O SYSTEMIE ===")
print(f"System operacyjny: {platform.system()} {platform.release()}")
print(f"Architektura:      {platform.machine()}")
print(f"Wersja Pythona:    {platform.python_version()}")

# Informacje o pamięci RAM
ram = psutil.virtual_memory()
total_gb = ram.total / (1024 ** 3)
available_gb = ram.available / (1024 ** 3)
print("\n=== PAMIĘĆ RAM ===")
print(f"Całkowita RAM: {total_gb:.2f} GB")
print(f"Dostępna RAM:  {available_gb:.2f} GB ({100 - ram.percent:.1f}% wolne)")

# Sprawdzenie dostępności GPU (w Google Colab można włączyć w Runtime -> Change runtime type)
print("\n=== GPU ===")
try:
    import torch

    if torch.cuda.is_available():
        print("GPU dostępne: Tak")
        print(f"Nazwa GPU:    {torch.cuda.get_device_name(0)}")
        gpu_mem = torch.cuda.get_device_properties(0).total_memory / (1024 ** 3)
        print(f"Pamięć GPU:   {gpu_mem:.2f} GB")
    else:
        print("GPU dostępne: Nie (w Colab włącz: Runtime -> Change runtime type -> GPU)")
except ImportError:
    print("PyTorch nie jest zainstalowany — nie można sprawdzić GPU przez torch.cuda.")
