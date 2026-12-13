"""Zadanie 14: Resource-aware notebook executor z monitoringiem w osobnym wątku i raportem HTML."""
import base64
import io
import json
import os
import sys
import tempfile
import threading
import time
import numpy as np
import psutil
import matplotlib.pyplot as plt

sys.stdout.reconfigure(encoding="utf-8")


def execute_notebook_with_monitoring(notebook_path, ram_threshold_pct=80.0, report_html_path=None):
    """Uruchamia komórki kodu z pliku .ipynb, monitorując CPU i RAM w osobnym wątku."""
    with open(notebook_path, "r", encoding="utf-8") as f:
        nb = json.load(f)

    timestamps, cpu_hist, ram_hist = [], [], []
    warnings_list = []
    stop_event = threading.Event()
    t0 = time.perf_counter()

    def monitor_loop():
        while not stop_event.is_set():
            elapsed = time.perf_counter() - t0
            cpu = psutil.cpu_percent(interval=0.2)
            ram = psutil.virtual_memory().percent
            timestamps.append(elapsed)
            cpu_hist.append(cpu)
            ram_hist.append(ram)
            if ram >= ram_threshold_pct:
                msg = f"OSTRZEŻENIE ({elapsed:.1f}s): zużycie RAM = {ram:.1f}% (>= {ram_threshold_pct}%)"
                warnings_list.append(msg)
                print(msg)

    monitor_thread = threading.Thread(target=monitor_loop, daemon=True)
    monitor_thread.start()

    # Wykonanie komórek kodu w osobnym słowniku przestrzeni nazw
    namespace = {}
    executed_cells = 0
    try:
        for cell in nb.get("cells", []):
            if cell.get("cell_type") == "code":
                code = "".join(cell.get("source", []))
                # Pomijamy magic commands (%...) i komendy shell (!...)
                clean_lines = [
                    line for line in code.splitlines()
                    if not line.lstrip().startswith(("%", "!"))
                ]
                exec("\n".join(clean_lines), namespace)
                executed_cells += 1
        # Krótka pauza, żeby zebrać przynajmniej kilka próbek w wątku
        time.sleep(0.5)
    finally:
        stop_event.set()
        monitor_thread.join(timeout=2)

    # Wykres zużycia zasobów w czasie
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(timestamps, cpu_hist, "b-o", label="CPU (%)")
    ax.plot(timestamps, ram_hist, "r-s", label="RAM (%)")
    ax.axhline(ram_threshold_pct, color="orange", linestyle="--", label=f"Próg RAM ({ram_threshold_pct}%)")
    ax.set_xlabel("Czas (s)")
    ax.set_ylabel("Zużycie (%)")
    ax.set_title("Monitoring zasobów podczas wykonywania notatnika")
    ax.legend()
    ax.grid(alpha=0.3)
    plt.tight_layout()

    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=100)
    plt.close(fig)
    img_b64 = base64.b64encode(buf.getvalue()).decode("ascii")

    if report_html_path is None:
        report_html_path = os.path.join(tempfile.gettempdir(), "notebook_resource_report.html")

    html = f"""<!DOCTYPE html>
<html lang="pl"><head><meta charset="utf-8"><title>Raport zasobów notatnika</title></head>
<body style="font-family: sans-serif; max-width: 800px; margin: 20px auto;">
  <h1>Raport wykonania notatnika</h1>
  <p><b>Plik:</b> {notebook_path}</p>
  <p><b>Wykonane komórki kodu:</b> {executed_cells}</p>
  <p><b>Maksymalne CPU:</b> {max(cpu_hist, default=0):.1f}% | <b>Maksymalny RAM:</b> {max(ram_hist, default=0):.1f}%</p>
  <p><b>Ostrzeżenia:</b> {len(warnings_list)}</p>
  <img src="data:image/png;base64,{img_b64}" alt="Wykres zasobów"/>
</body></html>"""

    with open(report_html_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Wykonano komórek: {executed_cells}, próbek monitoringu: {len(timestamps)}")
    print(f"Raport HTML zapisany w: {report_html_path}")
    return report_html_path


if __name__ == "__main__":
    # Tworzymy mały przykładowy notatnik do przetestowania executora
    sample_nb = {
        "cells": [
            {"cell_type": "code", "source": ["import numpy as np\n", "a = np.random.rand(500, 500)\n"]},
            {"cell_type": "code", "source": ["b = a @ a.T\n", "print('Średnia:', b.mean())\n"]},
        ],
        "metadata": {},
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    tmp_nb = os.path.join(tempfile.gettempdir(), "sample_exec_test.ipynb")
    with open(tmp_nb, "w", encoding="utf-8") as f:
        json.dump(sample_nb, f)

    execute_notebook_with_monitoring(tmp_nb, ram_threshold_pct=80.0)
