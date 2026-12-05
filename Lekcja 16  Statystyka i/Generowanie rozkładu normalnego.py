import numpy as np

rng=np.random.default_rng(seed=42); x=rng.normal(loc=50,scale=10,size=1000)
inside=((x>=40)&(x<=60)).mean()
counts,edges=np.histogram(x,bins=20); scale=max(counts.max(),1)
for i,count in enumerate(counts): print(f'{edges[i]:5.1f}..{edges[i+1]:5.1f} | '+'#'*round(count/scale*30))
print(f'Empirical P(40<=X<=60): {inside:.3%}; normal theory: 68.27%')
print('The interval bounds are mu-sigma=40 and mu+sigma=60.')
