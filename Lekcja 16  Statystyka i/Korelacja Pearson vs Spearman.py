import numpy as np

def corr(a,b): return np.corrcoef(a,b)[0,1]
def ranks(a): return np.argsort(np.argsort(a)).astype(float)
rng=np.random.default_rng(42); x=np.linspace(-3,3,100); noise=rng.normal(0,.8,100)
datasets=[('linear',x,2*x+noise),('quadratic',x,x**2+noise),('outliers',np.r_[x,[-3,-2,-1,1,2]],np.r_[2*x+noise,[-30,35,40,-45,50]])]
for name,a,b in datasets:
    pearson=corr(a,b); spearman=corr(ranks(a),ranks(b))
    print(f'{name:12} Pearson={pearson:.3f}; Spearman={spearman:.3f}; difference={spearman-pearson:+.3f}')
    print('Sample scatter pairs:',list(zip(a[::10].round(2),b[::10].round(2))))
print('Summary: Spearman measures monotonic rank association and is less sensitive to outliers.')
