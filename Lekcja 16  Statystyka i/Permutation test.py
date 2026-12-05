import math
import numpy as np

def make_synthetic_flowers(seed=42):
    rng=np.random.default_rng(seed); centers=np.array([[5,3.4,1.5,.2],[5.9,2.8,4.3,1.3],[6.6,3,5.6,2]])
    X=np.vstack([rng.normal(c,[.35,.35,.45,.25],(50,4)) for c in centers]); y=np.repeat(['A','B','C'],50)
    return X,y
X,y=make_synthetic_flowers(); a=X[y=='A',2]; b=X[y=='B',2]; diff=a.mean()-b.mean(); combined=np.r_[a,b]
rng=np.random.default_rng(42); perm_diffs=np.empty(10000)
for i in range(len(perm_diffs)):
    perm=rng.permutation(combined); perm_diffs[i]=perm[:len(a)].mean()-perm[len(a):].mean()
p_perm=np.mean(np.abs(perm_diffs)>=abs(diff)); se=math.sqrt(a.var(ddof=1)/len(a)+b.var(ddof=1)/len(b)); t=diff/se; p_welch=math.erfc(abs(t)/math.sqrt(2))
print(f'Mean A={a.mean():.3f}, B={b.mean():.3f}, observed difference={diff:.3f}')
print(f'Permutation p={p_perm:.5f}; Welch t={t:.3f}, normal-approx p={p_welch:.5g}')
counts,edges=np.histogram(perm_diffs,bins=30); scale=max(counts.max(),1)
for left,right,count in zip(edges,edges[1:],counts): print(f'{left:+.2f}..{right:+.2f} '+('#'*round(count/scale*30)))
print('The permutation test compares the observed difference with its null distribution and avoids a normality assumption.')
