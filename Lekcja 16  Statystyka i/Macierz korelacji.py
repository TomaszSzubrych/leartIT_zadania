import numpy as np
import pandas as pd

def make_california_housing(n=2000, seed=42):
    """Generuje syntetyczny dataset wzorowany na California Housing."""
    rng = np.random.default_rng(seed)

    latitude = rng.uniform(32.5, 41.5, n)
    longitude = rng.uniform(-123.5, -114.5, n)
    med_inc = rng.gamma(shape=2.0, scale=1.8, size=n) + 0.5
    house_age = rng.integers(1, 55, n)
    ave_rooms = rng.normal(5.5, 1.5, n).clip(1, 15)
    ave_bedrms = (ave_rooms * rng.uniform(0.15, 0.25, n)).clip(0.5, 5)
    population = rng.integers(50, 5000, n)
    ave_occup = rng.normal(3.0, 0.8, n).clip(1, 10)

    med_house_val = (
        med_inc * 0.6
        + (latitude - 36) * 0.15
        - (house_age / 100)
        + rng.normal(0, 0.3, n)
    ).clip(0.15, 5.0)

    return pd.DataFrame({
        "MedInc": med_inc.round(4),
        "HouseAge": house_age,
        "AveRooms": ave_rooms.round(4),
        "AveBedrms": ave_bedrms.round(4),
        "Population": population,
        "AveOccup": ave_occup.round(4),
        "Latitude": latitude.round(4),
        "Longitude": longitude.round(4),
        "MedHouseVal": med_house_val.round(4)
    })


df=make_california_housing(n=2000,seed=42)
C=df.corr().to_numpy(copy=True); labels=list(df.columns); np.fill_diagonal(C,0)
symbols=" .:-=+*#@"
print("Correlation matrix heatmap; labels:",labels)
for name,row in zip(labels,C): print(f"{name:12} "+"".join(symbols[min(8,int((v+1)*4))] for v in row))
pairs=[]
for i in range(len(labels)-1):
    for j in range(i+1,len(labels)-1): pairs.append((abs(C[i,j]),labels[i],labels[j],C[i,j]))
for _,a,b,r in sorted(pairs,reverse=True)[:3]: print(f"Top pair: {a} / {b}: r={r:+.3f}")
print("Interpretation: geographic and room-count measurements can share underlying location/household patterns.")
