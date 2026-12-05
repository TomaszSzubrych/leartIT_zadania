import math
import numpy as np

def normal_cdf(x): return .5*(1+math.erf(x/math.sqrt(2)))
def normal_ppf(p):
    lo,hi=-8.,8.
    for _ in range(80):
        mid=(lo+hi)/2
        if normal_cdf(mid)<p: lo=mid
        else: hi=mid
    return (lo+hi)/2
p1,p2,alpha,power=.10,.12,.05,.80
z_alpha=normal_ppf(1-alpha/2); z_beta=normal_ppf(power)
n=math.ceil((z_alpha+z_beta)**2*(p1*(1-p1)+p2*(1-p2))/(p1-p2)**2)
print(f'Required sample size: {n} per group (formula target about 3835).')
rng=np.random.default_rng(42); reps=1000
success_a=rng.binomial(n,p1,size=reps); success_b=rng.binomial(n,p2,size=reps)
a=success_a/n; b=success_b/n; pooled=(success_a+success_b)/(2*n); se=np.sqrt(pooled*(1-pooled)*2/n)
z=np.divide(a-b,se,out=np.zeros_like(a),where=se>0); pvals=np.vectorize(math.erfc)(np.abs(z)/math.sqrt(2))
empirical=(pvals<alpha).mean(); print(f'Empirical power from {reps} simulated experiments: {empirical:.3f}')
print('A small 2 percentage point lift requires many observations because random conversion variation is large relative to the effect.')
