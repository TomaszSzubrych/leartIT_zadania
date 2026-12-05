import numpy as np

rng=np.random.default_rng(42); means=rng.uniform(0,10,size=(10000,30)).mean(axis=1)
counts,edges=np.histogram(means,bins=25)
for left,right,count in zip(edges,edges[1:],counts): print(f'{left:.2f}..{right:.2f} '+'#'*round(count/counts.max()*40))
expected_se=10/np.sqrt(12*30)
print(f'Simulated mean={means.mean():.3f}; expected=5; simulated SE={means.std(ddof=1):.3f}; expected SE={expected_se:.3f}')
