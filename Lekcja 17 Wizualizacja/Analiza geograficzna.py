import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

def make_california_housing(n_samples=5000,seed=42):
    rng=np.random.default_rng(seed); latitude=rng.uniform(32.5,41.5,n_samples); longitude=rng.uniform(-123.5,-114.5,n_samples)
    med_inc=rng.gamma(2,1.8,n_samples)+.5; age=rng.integers(1,55,n_samples); rooms=rng.normal(5.5,1.5,n_samples).clip(1,15)
    bedrooms=(rooms*rng.uniform(.15,.25,n_samples)).clip(.5,5); population=rng.integers(50,5000,n_samples); occupancy=rng.normal(3,.8,n_samples).clip(1,10)
    value=(med_inc*.6+(latitude-36)*.15-age/100+rng.normal(0,.3,n_samples)).clip(.15,5)
    return pd.DataFrame({'MedInc':med_inc,'HouseAge':age,'AveRooms':rooms,'AveBedrms':bedrooms,'Population':population,'AveOccup':occupancy,'Latitude':latitude,'Longitude':longitude,'MedHouseVal':value})
df=make_california_housing(); fig,ax=plt.subplots(figsize=(8,8))
points=ax.scatter(df.Longitude,df.Latitude,c=df.MedHouseVal,s=np.sqrt(df.Population),cmap='viridis',alpha=.5)
hot=df.nlargest(5,'MedHouseVal');
for _,row in hot.iterrows(): ax.annotate(f"${row.MedHouseVal:.1f}",(row.Longitude,row.Latitude),fontsize=7)
fig.colorbar(points,ax=ax,label='Median house value'); ax.set(title='Synthetic California housing pseudo-map',xlabel='Longitude',ylabel='Latitude'); ax.grid(alpha=.2); plt.show()
