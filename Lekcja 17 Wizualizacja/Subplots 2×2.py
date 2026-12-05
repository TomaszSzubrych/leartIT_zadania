import matplotlib.pyplot as plt
import seaborn as sns

try: tips=sns.load_dataset('tips')
except Exception as exc: raise SystemExit(f'Could not load seaborn Tips dataset: {exc}')
fig,axes=plt.subplots(2,2,figsize=(11,8))
sns.histplot(data=tips,x='total_bill',ax=axes[0,0]); sns.histplot(data=tips,x='tip',ax=axes[0,1])
sns.scatterplot(data=tips,x='total_bill',y='tip',ax=axes[1,0]); sns.boxplot(data=tips,x='day',y='tip',ax=axes[1,1])
axes[0,0].set_title('Total bill'); axes[0,1].set_title('Tip'); axes[1,0].set_title('Bill vs tip'); axes[1,1].set_title('Tip by day')
fig.tight_layout(); plt.show()
