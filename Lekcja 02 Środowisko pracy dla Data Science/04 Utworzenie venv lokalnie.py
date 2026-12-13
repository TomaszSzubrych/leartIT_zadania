"""Zadanie 4: utworzenie wirtualnego środowiska (venv) lokalnie i wygenerowanie requirements.txt."""
import os
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")

# Krok 1: instrukcje krok po kroku do wykonania w terminalu (Windows PowerShell / Linux)
print("=== KOMENDY DO UTWORZENIA VENV LOKALNIE ===")
commands = [
    "mkdir datascience_project",
    "cd datascience_project",
    "python -m venv ds_env",
    r"ds_env\Scripts\Activate.ps1   # Windows PowerShell (macOS/Linux: source ds_env/bin/activate)",
    "pip install jupyter pandas numpy",
    "pip freeze > requirements.txt",
]
for i, cmd in enumerate(commands, 1):
    print(f"{i}. {cmd}")

# Krok 2: demonstracja utworzenia folderu i wygenerowania requirements.txt z bieżącego venv
project_dir = os.path.join(tempfile.gettempdir(), "datascience_project")
os.makedirs(project_dir, exist_ok=True)
req_path = os.path.join(project_dir, "requirements.txt")

result = subprocess.run(
    [sys.executable, "-m", "pip", "freeze"],
    capture_output=True,
    text=True,
    check=True,
)
with open(req_path, "w", encoding="utf-8") as f:
    f.write(result.stdout)

print(f"\nAktywny interpreter: {sys.executable}")
if "venv" in sys.executable.lower() or "ds_env" in sys.executable.lower():
    print("Status: pracujesz w wirtualnym środowisku.")
else:
    print("Status: uwaga, to prawdopodobnie systemowy Python.")

print(f"\nWygenerowano {req_path}. Pierwsze 15 pakietów:")
lines = [line for line in result.stdout.splitlines() if line.strip()]
for line in lines[:15]:
    print(" ", line)
print(f"... (łącznie {len(lines)} pakietów)")
