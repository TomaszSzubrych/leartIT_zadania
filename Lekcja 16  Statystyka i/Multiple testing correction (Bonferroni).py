import math
import numpy as np
import pandas as pd

def make_synthetic_wine(n_samples=1600,seed=42):
    rng=np.random.default_rng(seed)
    alcohol=rng.normal(10.4,1.1,size=n_samples).clip(8.4,14.9)
    volatile_acidity=rng.gamma(2.0,.25,size=n_samples).clip(.1,1.6)
    sulphates=rng.gamma(5.0,.13,size=n_samples).clip(.33,2.0)
    citric_acid=rng.uniform(0,.75,size=n_samples)
    residual_sugar=rng.gamma(2.0,1.2,size=n_samples).clip(.9,15.0)
    chlorides=rng.gamma(3.0,.03,size=n_samples).clip(.012,.61)
    free_so2=rng.gamma(3.0,5.0,size=n_samples).clip(1,72)
    total_so2=free_so2*rng.uniform(2,4.5,size=n_samples)
    density=rng.normal(.9967,.0019,size=n_samples)
    ph=rng.normal(3.31,.154,size=n_samples).clip(2.74,4.01)
    fixed_acidity=rng.gamma(7.0,1.2,size=n_samples).clip(4.6,15.9)
    raw=5+.32*(alcohol-10.4)-1.15*(volatile_acidity-.5)+.57*(sulphates-.65)+.05*(citric_acid-.3)+rng.normal(0,.5,size=n_samples)
    quality=np.round(np.clip(raw,3,8)).astype(int)
    return pd.DataFrame({'fixed acidity':fixed_acidity,'volatile acidity':volatile_acidity,'citric acid':citric_acid,'residual sugar':residual_sugar,'chlorides':chlorides,'free sulfur dioxide':free_so2,'total sulfur dioxide':total_so2,'density':density,'pH':ph,'sulphates':sulphates,'alcohol':alcohol,'quality':quality})

df=make_synthetic_wine(); cols=[c for c in df.columns if c!='quality']; y=df['quality'].to_numpy(); n=len(y); alpha=.05; adjusted=alpha/len(cols); rows=[]
def corr(a,b): return np.corrcoef(a,b)[0,1]
for col in cols:
    r=corr(df[col].to_numpy(),y); t=abs(r)*math.sqrt((n-2)/max(1e-15,1-r*r)); p=math.erfc(t/math.sqrt(2)); rows.append((col,r,p,p<alpha,p<adjusted))
print('feature | r | p-value | sig before | sig after Bonferroni')
for row in rows: print(f'{row[0]:22} | {row[1]:+.3f} | {row[2]:.5g} | {row[3]} | {row[4]}')
print('Significant before:',sum(r[3] for r in rows),'after:',sum(r[4] for r in rows),'adjusted alpha:',adjusted)
