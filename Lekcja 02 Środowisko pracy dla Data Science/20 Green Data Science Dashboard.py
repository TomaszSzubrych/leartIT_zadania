"""Zadanie 20: Green Data Science Dashboard (Streamlit + tryb raportu HTML/PDF bez Streamlit).

Uruchomienie jako interaktywny dashboard (gdy zainstalowany streamlit):
    streamlit run "20 Green Data Science Dashboard.py"

Uruchomienie zwykłym Pythonem generuje przykładową analizę i zapisuje raport PDF/HTML.
"""
import json
import os
import sys
import tempfile
import matplotlib.pyplot as plt

sys.stdout.reconfigure(encoding="utf-8")


def analyze_notebook_green_score(nb_dict, hours=2.0, device="laptop", region_co2=650):
    """Szacuje wpływ środowiskowy notatnika na podstawie kodu i parametrów sesji."""
    power_map = {"laptop": 35, "desktop": 180, "cloud_gpu": 300}
    power_w = power_map.get(device, 35)

    code_text = "\n".join(
        "".join(c.get("source", []))
        for c in nb_dict.get("cells", [])
        if c.get("cell_type") == "code"
    )

    suggestions = []
    penalty = 1.0
    if "iterrows(" in code_text:
        suggestions.append("Zastąp pandas iterrows() operacjami wektorowymi.")
        penalty += 0.25
    if "for " in code_text and "numpy" not in code_text:
        suggestions.append("Rozważ użycie NumPy zamiast pętli Pythona.")
        penalty += 0.15
    if device == "cloud_gpu" and "torch" not in code_text and "tensorflow" not in code_text:
        suggestions.append("Nie wykryto Deep Learning — przełącz z GPU na CPU, aby oszczędzić energię.")
        penalty += 0.30
    if not suggestions:
        suggestions.append("Kod wygląda oszczędnie! Pamiętaj o zamykaniu sesji po zakończeniu pracy.")

    energy_kwh = (power_w * hours * penalty) / 1000.0
    co2_g = energy_kwh * region_co2
    return {
        "energy_kwh": energy_kwh,
        "co2_g": co2_g,
        "suggestions": suggestions,
        "alternatives": {
            "Laptop CPU": (35 * hours / 1000.0) * region_co2,
            "Desktop": (180 * hours / 1000.0) * region_co2,
            "Cloud GPU": (300 * hours / 1000.0) * region_co2,
        },
    }


def export_pdf_report(result, pdf_path):
    """Eksportuje podsumowanie i wykres porównawczy do pliku PDF."""
    fig, ax = plt.subplots(figsize=(8, 4.5))
    labels = list(result["alternatives"].keys())
    values = list(result["alternatives"].values())
    ax.bar(labels, values, color=["green", "orange", "red"])
    ax.set_ylabel("Emisja CO2 (g)")
    ax.set_title(
        f"Green DS Report | Energia: {result['energy_kwh']:.3f} kWh | CO2: {result['co2_g']:.1f} g"
    )
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    fig.savefig(pdf_path, format="pdf")
    plt.close(fig)


def run_streamlit_app():
    import streamlit as st

    st.title("Green Data Science Dashboard")
    uploaded = st.file_uploader("Wgraj plik Jupyter Notebook (.ipynb)", type=["ipynb"])
    hours = st.slider("Czas sesji (godziny)", 0.5, 12.0, 2.0, 0.5)
    device = st.selectbox("Urządzenie", ["laptop", "desktop", "cloud_gpu"])
    region_co2 = st.number_input("Emisyjność regionu (g CO2/kWh)", value=650)

    if uploaded is not None:
        nb_dict = json.load(uploaded)
        res = analyze_notebook_green_score(nb_dict, hours=hours, device=device, region_co2=region_co2)
        col1, col2 = st.columns(2)
        col1.metric("Zużycie energii", f"{res['energy_kwh']:.3f} kWh")
        col2.metric("Ślad węglowy", f"{res['co2_g']:.1f} g CO2")
        st.bar_chart(res["alternatives"])
        st.subheader("Sugestie optymalizacji")
        for s in res["suggestions"]:
            st.write("-", s)


if __name__ == "__main__":
    # Jeśli uruchomiono przez `streamlit run`, startujemy interaktywny UI; inaczej generujemy raport PDF
    if "streamlit" in sys.modules:
        run_streamlit_app()
    else:
        demo_nb = {
            "cells": [
                {"cell_type": "code", "source": ["import pandas as pd\n", "for i, r in df.iterrows(): pass\n"]}
            ]
        }
        res = analyze_notebook_green_score(demo_nb, hours=3.0, device="cloud_gpu", region_co2=650)
        print("=== GREEN DATA SCIENCE DASHBOARD (tryb CLI) ===")
        print(f"Szacowane zużycie energii: {res['energy_kwh']:.3f} kWh")
        print(f"Szacowana emisja CO2:      {res['co2_g']:.1f} g")
        print("Sugestie optymalizacji:")
        for s in res["suggestions"]:
            print(" -", s)
        out_pdf = os.path.join(tempfile.gettempdir(), "green_ds_report.pdf")
        export_pdf_report(res, out_pdf)
        print(f"Wyeksportowano raport PDF: {out_pdf}")
