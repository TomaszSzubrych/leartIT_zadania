"""Zadanie 12: Green IT Calculator — kalkulator śladu węglowego dla sesji Data Science."""
import sys
import matplotlib.pyplot as plt

sys.stdout.reconfigure(encoding="utf-8")

# Szacunkowa moc urządzeń (w watach)
DEVICE_POWER_W = {
    "laptop": 35,
    "desktop": 180,
    "cloud_gpu": 300,
}

# Średnia emisyjność sieci energetycznej (g CO2 / kWh)
REGION_CO2_G_PER_KWH = {
    "Polska": 650,
    "Niemcy": 380,
    "USA": 390,
    "Francja": 60,
    "Szwecja": 35,
}


def green_it_calculator(hours, device_type="laptop", region="Polska"):
    """Oblicza zużycie energii (kWh), emisję CO2 (g) oraz porównania codzienne."""
    power_w = DEVICE_POWER_W.get(device_type, 35)
    co2_factor = REGION_CO2_G_PER_KWH.get(region, 400)

    energy_kwh = (power_w * hours) / 1000.0
    co2_grams = energy_kwh * co2_factor

    # Porównania: samochód ~120 g CO2/km, ładowanie smartfona ~8 g CO2
    car_km = co2_grams / 120.0
    phone_charges = co2_grams / 8.0

    return {
        "hours": hours,
        "device_type": device_type,
        "region": region,
        "energy_kwh": energy_kwh,
        "co2_grams": co2_grams,
        "car_km": car_km,
        "phone_charges": phone_charges,
    }


# Przykładowe porównanie dla 5 godzin pracy w Polsce
hours = 5
print(f"=== KALKULATOR GREEN IT ({hours}h pracy, region: Polska) ===")
results = []
for dev in ["laptop", "desktop", "cloud_gpu"]:
    res = green_it_calculator(hours=hours, device_type=dev, region="Polska")
    results.append(res)
    print(
        f"{dev:10s} | Energia: {res['energy_kwh']:.3f} kWh | "
        f"CO2: {res['co2_grams']:.1f} g | "
        f"~{res['car_km']:.2f} km autem | ~{res['phone_charges']:.0f} ładowań telefonu"
    )

# Porównanie regionów dla cloud_gpu (5h)
regions = list(REGION_CO2_G_PER_KWH.keys())
co2_by_region = [green_it_calculator(hours, "cloud_gpu", r)["co2_grams"] for r in regions]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))
ax1.bar([r["device_type"] for r in results], [r["co2_grams"] for r in results],
        color=["green", "orange", "red"])
ax1.set_title(f"Emisja CO2 wg urządzenia ({hours}h, Polska)")
ax1.set_ylabel("Emisja CO2 (g)")
ax1.grid(axis="y", alpha=0.3)

ax2.bar(regions, co2_by_region, color="steelblue")
ax2.set_title(f"Emisja CO2 wg regionu ({hours}h, cloud_gpu)")
ax2.set_ylabel("Emisja CO2 (g)")
ax2.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()
