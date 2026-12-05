from pathlib import Path
import numpy as np
import pandas as pd

csv=Path(__file__).resolve().parents[1]/'SQL - Zapytania i łączenia'/'titanic.csv'
if not csv.exists(): raise FileNotFoundError(f'Required Titanic data not found: {csv}')
df=pd.read_csv(csv)
if not {'Fare','Pclass'}.issubset(df.columns): raise ValueError('Titanic file must contain Fare and Pclass columns.')
fare=df['Fare'].astype(float); group_means=df.groupby('Pclass')['Fare'].transform('mean'); group_stds=df.groupby('Pclass')['Fare'].transform('std').replace(0,np.nan)
fare_normalized_np=(fare.to_numpy()-group_means.to_numpy())/group_stds.to_numpy()
df['Fare_normalized']=fare_normalized_np
print(df.groupby('Pclass')['Fare_normalized'].agg(['mean','std']).round(4))
print(df[['Pclass','Fare','Fare_normalized']].head(10).to_string(index=False))
print('Summary: Fare was standardized within Pclass by pandas group statistics and NumPy broadcasting.')
