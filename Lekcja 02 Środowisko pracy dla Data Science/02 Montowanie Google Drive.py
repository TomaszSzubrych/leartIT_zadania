"""Zadanie 2: montowanie Google Drive, utworzenie folderu DS_Course/Lesson02 i zapis pliku."""
import os
import sys
import tempfile
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")

# Próba zamontowania Google Drive (działa w Google Colab; lokalnie używamy folderu tymczasowego)
try:
    from google.colab import drive

    drive.mount("/content/drive")
    base_dir = "/content/drive/MyDrive"
    print("Google Drive zamontowany poprawnie.")
except ImportError:
    base_dir = os.path.join(tempfile.gettempdir(), "colab_mock_drive")
    print(f"Uruchomiono lokalnie (poza Colab) — używam folderu zastępczego: {base_dir}")

# Tworzenie folderu DS_Course/Lesson02
target_dir = os.path.join(base_dir, "DS_Course", "Lesson02")
os.makedirs(target_dir, exist_ok=True)

# Sprawdzenie, czy folder istnieje
if os.path.exists(target_dir):
    print(f"Folder istnieje: {target_dir}")
else:
    print("Błąd: nie udało się utworzyć folderu.")

# Zapis pliku tekstowego z imieniem i datą
file_path = os.path.join(target_dir, "info.txt")
today = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
with open(file_path, "w", encoding="utf-8") as f:
    f.write(f"Imię: Tomasz\nData: {today}\nLekcja: 02 - Środowisko pracy dla Data Science\n")

print(f"Zapisano plik: {file_path}")

# Wyświetlenie zawartości folderu
print("\nZawartość folderu DS_Course/Lesson02:")
for item in os.listdir(target_dir):
    print(f" - {item}")
