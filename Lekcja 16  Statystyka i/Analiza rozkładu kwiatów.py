import math
import numpy as np

def flowers(seed=42):
    rng=np.random.default_rng(seed); centers=np.array([[5,3.4,1.5,.2],[5.9,2.8,4.3,1.3],[6.6,3,5.6,2]])
    return np.vstack([rng.normal(c,[.35,.35,.45,.25],(50,4)) for c in centers]),np.repeat(['A','B','C'],50)
def _erfinv(y):
    lo,hi=-5.,5.
    for _ in range(60):
        mid=(lo+hi)/2
        if math.erf(mid)<y: lo=mid
        else: hi=mid
    return (lo+hi)/2

def jb_test(x):
    n=len(x); z=(x-x.mean())/x.std(); skew=np.mean(z**3); kurt=np.mean(z**4)-3
    jb=n/6*(skew**2+kurt**2/4); return jb,math.exp(-jb/2)
X,labels=flowers(); x=X[:,0]; jb,p=jb_test(x)
print(f'Overall sepal_length: JB={jb:.3f}, approximate p={p:.4g}')
counts,edges=np.histogram(x,bins=15)
for a,b,c in zip(edges,edges[1:],counts): print(f'{a:.2f}..{b:.2f} '+'#'*c)
for group in 'ABC':
    g=X[labels==group,0]; stat,pv=jb_test(g); print(f'Class {group}: n={len(g)}, JB={stat:.3f}, p~{pv:.4g}')
print('QQ diagnostic: compare empirical quantiles with normal quantiles via the following standardized quantile pairs:')
probs=np.linspace(.05,.95,10); empirical=np.quantile(x,probs); theoretical=np.array([math.sqrt(2)*_erfinv(2*q-1) for q in probs])
print(np.round(np.column_stack([theoretical,empirical]),3))
