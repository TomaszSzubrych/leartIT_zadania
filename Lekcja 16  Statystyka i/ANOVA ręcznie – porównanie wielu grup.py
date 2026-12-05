import numpy as np

def make_synthetic_flowers(seed=42):
    rng=np.random.default_rng(seed); centers=np.array([[5,3.4,1.5,.2],[5.9,2.8,4.3,1.3],[6.6,3,5.6,2]])
    X=np.vstack([rng.normal(c,[.35,.35,.45,.25],(50,4)) for c in centers]); y=np.repeat(['A','B','C'],50)
    return X,y
X,y=make_synthetic_flowers(); groups=[X[y==name,2] for name in 'ABC']; all_values=np.concatenate(groups); grand=all_values.mean(); k=len(groups); n=len(all_values)
ss_between=sum(len(g)*(g.mean()-grand)**2 for g in groups); ss_within=sum(((g-g.mean())**2).sum() for g in groups)
F=(ss_between/(k-1))/(ss_within/(n-k)); rng=np.random.default_rng(42); exceed=0
for _ in range(3000):
    perm=rng.permutation(all_values); shuffled=[perm[i*50:(i+1)*50] for i in range(3)]
    sb=sum(len(g)*(g.mean()-grand)**2 for g in shuffled); sw=sum(((g-g.mean())**2).sum() for g in shuffled)
    exceed+=(sb/(k-1))/(sw/(n-k))>=F
p=(exceed+1)/3001; print('Petal length means A/B/C:',[g.mean() for g in groups],f'F={F:.3f}, permutation p={p:.4f}')
if p<.05:
    for i in range(3):
        for j in range(i+1,3):
            a,b=groups[i],groups[j]; observed=abs(a.mean()-b.mean()); combined=np.r_[a,b]; hits=0
            for _ in range(2000):
                perm=rng.permutation(combined); hits+=abs(perm[:50].mean()-perm[50:].mean())>=observed
            raw=(hits+1)/2001; print(f'Pair {i+1}-{j+1}: p={raw:.4f}, Bonferroni={min(1,3*raw):.4f}')
else: print('No significant omnibus result; pairwise tests skipped.')
