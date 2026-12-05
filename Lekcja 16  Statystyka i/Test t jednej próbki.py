from pathlib import Path
import math
import pandas as pd
import numpy as np

path=Path(__file__).resolve().parents[1]/'SQL - Zapytania i łączenia'/'titanic.csv'
if not path.exists(): raise FileNotFoundError(f'Titanic data missing: {path}')
df=pd.read_csv(path); ages=df['Age'].dropna().to_numpy(); n=len(ages); mu0=30
t=(ages.mean()-mu0)/(ages.std(ddof=1)/math.sqrt(n)); p=math.erfc(abs(t)/math.sqrt(2))
print(f'n={n}, mean={ages.mean():.3f}, t={t:.3f}, approximate two-sided p={p:.6g}')
print('Decision at alpha=.05:', 'reject H0' if p<.05 else 'do not reject H0')
print('Mean position: mu0=30 '+('--- xbar='+f'{ages.mean():.2f}' if ages.mean()>=30 else 'xbar='+f'{ages.mean():.2f} --- mu0'))
