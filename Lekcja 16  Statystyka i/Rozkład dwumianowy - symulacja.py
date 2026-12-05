import math
import numpy as np

rng=np.random.default_rng(42); simulations=rng.binomial(n=20,p=.5,size=1000); observed=np.bincount(simulations,minlength=21)
pmf=np.array([math.comb(20,k)*.5**20 for k in range(21)]); expected=1000*pmf; scale=max(observed.max(),expected.max())
print('k | simulated (#) | theory (.)')
for k,(o,e) in enumerate(zip(observed,expected)):
    print(f'{k:2} | {"#"*round(30*o/scale):<30} {o:4} | {"."*round(30*e/scale):<30} {e:6.1f}')
print(f'Empirical mean={simulations.mean():.3f}; theoretical mean=10')
