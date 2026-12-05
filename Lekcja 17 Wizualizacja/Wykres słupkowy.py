from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

try: titanic=sns.load_dataset('titanic')
except Exception as exc: raise SystemExit(f'Could not load seaborn Titanic dataset: {exc}')
means=titanic.groupby('pclass',observed=True)['fare'].mean(); fig,ax=plt.subplots()
bars=ax.bar(means.index.astype(str),means.values,color=['#4c78a8','#f58518','#54a24b'])
ax.bar_label(bars,fmt='%.2f'); ax.set(title='Mean Titanic fare by passenger class',xlabel='Passenger class',ylabel='Mean fare')
plt.tight_layout(); plt.show()
