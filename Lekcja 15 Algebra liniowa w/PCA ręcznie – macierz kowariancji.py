import numpy as np
def flowers(seed=42):
    rng=np.random.default_rng(seed); centers=np.array([[5,3.4,1.5,.2],[5.9,2.8,4.3,1.3],[6.6,3,5.6,2]])
    return np.vstack([rng.normal(c,[.35,.35,.45,.25],(50,4)) for c in centers])
X=flowers(); centered=X-X.mean(axis=0); covariance=centered.T@centered/(len(X)-1)
values,vectors=np.linalg.eigh(covariance); order=np.argsort(values)[::-1]; values=values[order]; ratios=values/values.sum(); cumulative=np.cumsum(ratios)
print('PC | eigenvalue | explained ratio | cumulative')
for i,(v,r,c) in enumerate(zip(values,ratios,cumulative),1): print(i,v,r,c)
for i,r in enumerate(ratios,1): print('PC',i,'#'*round(50*r),r)
print('Summary: covariance eigenvalues sorted descending.')
