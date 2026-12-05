from pathlib import Path
import math
import numpy as np
import pandas as pd

path=Path(__file__).resolve().parents[1]/'SQL - Zapytania i łączenia'/'titanic.csv'
if not path.exists(): raise FileNotFoundError(f'Titanic data missing: {path}')
df=pd.read_csv(path); survived=df.loc[df.Survived==1,'Age'].dropna().to_numpy(); died=df.loc[df.Survived==0,'Age'].dropna().to_numpy()
se=math.sqrt(survived.var(ddof=1)/len(survived)+died.var(ddof=1)/len(died)); t=(survived.mean()-died.mean())/se
rng=np.random.default_rng(42); combined=np.r_[survived,died]; observed=abs(survived.mean()-died.mean()); exceed=0
for _ in range(2000):
    shuffled=rng.permutation(combined); difference=abs(shuffled[:len(survived)].mean()-shuffled[len(survived):].mean()); exceed+=difference>=observed
p=(exceed+1)/2001; pooled=math.sqrt(((len(survived)-1)*survived.var(ddof=1)+(len(died)-1)*died.var(ddof=1))/(len(survived)+len(died)-2)); d=(survived.mean()-died.mean())/pooled
print(f'Survivor age mean={survived.mean():.2f}; non-survivor={died.mean():.2f}; Welch t={t:.3f}; permutation p={p:.4f}; Cohen d={d:.3f}')
print('Summary: permutation p-value tests whether the observed mean difference is unusual under exchangeability.')
