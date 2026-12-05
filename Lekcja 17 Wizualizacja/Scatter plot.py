import matplotlib.pyplot as plt
import seaborn as sns

try: iris=sns.load_dataset('iris')
except Exception as exc: raise SystemExit(f'Could not load seaborn Iris dataset: {exc}')
fig,ax=plt.subplots(); sns.scatterplot(data=iris,x='sepal_length',y='petal_length',hue='species',alpha=.6,ax=ax)
ax.set(title='Sepal length vs petal length',xlabel='Sepal length',ylabel='Petal length'); ax.legend(title='Species')
plt.tight_layout(); plt.show()
