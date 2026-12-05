import math
import numpy as np

rng=np.random.default_rng(42); n=500
outcomes_a=rng.binomial(1,.10,size=n); outcomes_b=rng.binomial(1,.12,size=n)
successes_a=int(outcomes_a.sum()); successes_b=int(outcomes_b.sum())
alpha_a,beta_a=1+successes_a,1+n-successes_a; alpha_b,beta_b=1+successes_b,1+n-successes_b
samples_a=rng.beta(alpha_a,beta_a,size=10000); samples_b=rng.beta(alpha_b,beta_b,size=10000)
probability=np.mean(samples_b>samples_a)
pooled=(successes_a+successes_b)/(2*n); se=math.sqrt(pooled*(1-pooled)*(2/n)); z=(successes_b/n-successes_a/n)/se; p_z=math.erfc(abs(z)/math.sqrt(2))
print(f'A: {successes_a}/{n}; B: {successes_b}/{n}')
print(f'Posterior P(p_B > p_A)={probability:.4f}; classical two-sided z={z:.3f}, p={p_z:.5f}')
counts_a,edges=np.histogram(samples_a,bins=20); counts_b,_=np.histogram(samples_b,bins=edges); scale=max(counts_a.max(),counts_b.max())
for left,right,a,b in zip(edges,edges[1:],counts_a,counts_b): print(f'{left:.3f}-{right:.3f} | {"#"*round(a/scale*20)} {"."*round(b/scale*20)}')
print('Posterior samples use independent Beta(1,1) priors and Beta-Binomial conjugacy.')
