from pathlib import Path
import numpy as np
import pandas as pd

path=Path(__file__).resolve().parents[1]/'SQL - Zapytania i łączenia'/'titanic.csv'
if not path.exists(): raise FileNotFoundError(f'Titanic data missing: {path}')
df=pd.read_csv(path); table=pd.crosstab(df.Pclass,df.Survived).to_numpy(); n=table.sum(); expected=table.sum(1,keepdims=True)@table.sum(0,keepdims=True)/n
chi2=np.sum((table-expected)**2/expected); rng=np.random.default_rng(42); row=table.sum(1); col=table.sum(0); exceed=0; sims=3000
for _ in range(sims):
    simulated=np.zeros_like(table); remaining=col.copy()
    for i in range(len(row)-1): simulated[i]=rng.multivariate_hypergeometric(remaining,int(row[i])); remaining-=simulated[i]
    simulated[-1]=remaining; e=simulated.sum(1,keepdims=True)@simulated.sum(0,keepdims=True)/n
    score=np.sum(np.divide((simulated-e)**2,e,out=np.zeros_like(e,dtype=float),where=e>0)); exceed+=score>=chi2
p=(exceed+1)/(sims+1); cramers_v=np.sqrt(chi2/(n*min(table.shape[0]-1,table.shape[1]-1)))
print('Rows Pclass, columns Survived:\n',table); print('Expected:\n',np.round(expected,2)); print(f'chi2={chi2:.3f}; Monte Carlo p={p:.4f}; Cramer V={cramers_v:.3f}')
print('Stacked percentages:')
for cls,row_values in zip(pd.crosstab(df.Pclass,df.Survived,normalize='index').index,pd.crosstab(df.Pclass,df.Survived,normalize='index').to_numpy()): print(cls,'survived',f'{row_values[1]:.1%}','died',f'{row_values[0]:.1%}')
