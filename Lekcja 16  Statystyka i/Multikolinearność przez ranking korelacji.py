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

df=make_synthetic_wine(n_samples=1600,seed=42); cols=[c for c in df.columns if c!='quality']; remaining=cols.copy(); removed=[]
def heatmap(frame):
    C=frame.corr().to_numpy(); symbols=' .:-=+*#@'; print(' '.join(f'{c[:8]:>9}' for c in frame.columns))
    for name,row in zip(frame.columns,C): print(f'{name[:8]:>8} '+''.join(symbols[min(8,int((v+1)*4))] for v in row))
print('Correlation heatmap before pruning:'); heatmap(df[remaining])
while len(remaining)>1:
    C=df[remaining].corr().to_numpy(copy=True); np.fill_diagonal(C,0); i,j=np.unravel_index(np.argmax(np.abs(C)),C.shape)
    if abs(C[i,j])<=.7: break
    mean_corr=np.abs(C).mean(axis=0); drop=remaining[i] if mean_corr[i]>=mean_corr[j] else remaining[j]
    print(f'Remove {drop}: highest pair {remaining[i]}/{remaining[j]} r={C[i,j]:+.3f}; mean |r|={mean_corr[remaining.index(drop)]:.3f}')
    removed.append(drop); remaining.remove(drop)
print('Removed features:',removed); print('Remaining:',remaining); print('Correlation heatmap after pruning:'); heatmap(df[remaining])
