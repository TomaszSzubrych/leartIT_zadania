import matplotlib.pyplot as plt
import seaborn as sns

try: titanic=sns.load_dataset('titanic')
except Exception as exc: raise SystemExit(f'Could not load seaborn Titanic dataset: {exc}')
fig,ax=plt.subplots(); sns.boxplot(data=titanic,x='class',y='age',hue='sex',ax=ax)
ax.set(title='Passenger age by class and sex',xlabel='Passenger class',ylabel='Age'); plt.tight_layout(); plt.show()
