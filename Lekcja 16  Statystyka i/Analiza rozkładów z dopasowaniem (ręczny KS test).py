from pathlib import Path
import math
import numpy as np
import pandas as pd

csv=next(Path(__file__).resolve().parents[1].glob('SQL - Zapytania i */titanic.csv'),None)
if csv is None: raise FileNotFoundError('Titanic CSV is missing from the SQL lesson folder.')
df=pd.read_csv(csv); fare=df['Fare'].dropna().to_numpy(); fare=fare[fare>0]
if len(fare)==0: raise ValueError('No positive fares found.')
sorted_fare=np.sort(fare); n=len(fare); empirical=np.arange(1,n+1)/n

def normal_cdf(x,mu,sigma): return .5*(1+math.erf((x-mu)/(sigma*math.sqrt(2))))
def evaluate(name,cdf,pdf):
    theory=np.array([cdf(float(v)) for v in sorted_fare]); D=max(np.max(np.abs(empirical-theory)),np.max(np.abs((np.arange(n)/n)-theory)))
    p=min(1.,2*math.exp(-2*n*D*D)); print(f'{name:12} KS D={D:.5f}; approximate p={p:.5g}'); return name,D,p,pdf
mu,sigma=fare.mean(),fare.std(ddof=1)
mu_log,sigma_log=np.log(fare).mean(),np.log(fare).std(ddof=1); rate=1/fare.mean()
fits=[evaluate('normal',lambda x:normal_cdf(x,mu,sigma),lambda x:math.exp(-.5*((x-mu)/sigma)**2)/(sigma*math.sqrt(2*math.pi))),evaluate('lognormal',lambda x:normal_cdf(math.log(x),mu_log,sigma_log),lambda x:math.exp(-.5*((math.log(x)-mu_log)/sigma_log)**2)/(x*sigma_log*math.sqrt(2*math.pi))),evaluate('exponential',lambda x:1-math.exp(-rate*x),lambda x:rate*math.exp(-rate*x))]
best=min(fits,key=lambda item:item[1]); print('Best fit by smallest D:',best[0])
# ASCII histogram with approximate density markers for each fitted distribution.
counts,edges=np.histogram(fare,bins=20); scale=max(counts.max(),1); grid=np.linspace(fare.min(),np.quantile(fare,.95),20)
for left,right,count,x in zip(edges,edges[1:],counts,grid): print(f'{left:7.1f}-{right:7.1f} | {"#"*round(count/scale*30)}')
print('PDF values on grid (normal/lognormal/exponential):')
for x in grid[::2]: print(f'{x:7.2f}: '+', '.join(f'{name}={pdf(x):.5f}' for name,_,_,pdf in fits))
