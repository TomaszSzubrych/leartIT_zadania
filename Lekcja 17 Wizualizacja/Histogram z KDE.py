import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde

rng=np.random.default_rng(42); values=rng.normal(0,1,1000); grid=np.linspace(values.min(),values.max(),300)
kde=gaussian_kde(values); fig,ax=plt.subplots(figsize=(8,5))
ax.hist(values,bins=30,density=True,color='steelblue',alpha=.7,label='Histogram')
ax.plot(grid,kde(grid),color='black',linewidth=2,label='KDE')
ax.axvline(values.mean(),color='red',linestyle='--',label=f'Mean={values.mean():.3f}')
ax.set(title='Normal sample with KDE',xlabel='Value',ylabel='Density'); ax.legend(); ax.grid(alpha=.2)
plt.tight_layout(); plt.show()
