import numpy as np

rng=np.random.default_rng(42); alcohol=rng.normal(10.4,1.1,1600).clip(8.4,14.9)
z=(alcohol-alcohol.mean())/alcohol.std(ddof=1); mask=np.abs(z)>3; cleaned=alcohol[~mask]
def describe(x): return (x.mean(),np.median(x),x.std(ddof=1))
print('Outliers:',mask.sum()); print('Before (mean, median, std):',describe(alcohol)); print('After:',describe(cleaned))
def ascii_box(x,label):
    q=np.quantile(x,[0,.25,.5,.75,1]); lo,hi=x.min(),x.max(); row=[' ']*50
    at=lambda v:int((v-lo)/(hi-lo)*49)
    for i in range(at(q[1]),at(q[3])+1): row[i]='='
    row[at(q[0])]='|'; row[at(q[1])]='['; row[at(q[2])]='*'; row[at(q[3])]=']'; row[at(q[4])]='|'
    print(label,''.join(row))
ascii_box(alcohol,'Before'); ascii_box(cleaned,'After')
