import numpy as np

rng=np.random.default_rng(42); sample=rng.normal(50,10,100)
bootstrap=np.array([rng.choice(sample,len(sample),replace=True).mean() for _ in range(10000)])
low,high=np.percentile(bootstrap,[2.5,97.5])
print(f'Sample mean={sample.mean():.3f}; percentile 95% bootstrap CI=[{low:.3f}, {high:.3f}]')
print(f'Bootstrap SE={bootstrap.std(ddof=1):.3f}; replications={len(bootstrap)}')
