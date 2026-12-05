import matplotlib.pyplot as plt
import seaborn as sns

try: penguins=sns.load_dataset('penguins')
except Exception as exc: raise SystemExit(f'Could not load seaborn Penguins dataset: {exc}')
fig,axes=plt.subplots(2,2,figsize=(13,9))
sns.histplot(data=penguins,x='body_mass_g',kde=True,ax=axes[0,0]); sns.scatterplot(data=penguins,x='bill_length_mm',y='bill_depth_mm',hue='species',ax=axes[0,1])
sns.boxplot(data=penguins,x='species',y='flipper_length_mm',ax=axes[1,0]); sns.countplot(data=penguins,x='species',hue='sex',ax=axes[1,1])
axes[0,0].set_title('Body mass distribution'); axes[0,1].set_title('Bill dimensions by species'); axes[1,0].set_title('Flipper length by species'); axes[1,1].set_title('Counts by species and sex')
fig.tight_layout(); plt.show()
