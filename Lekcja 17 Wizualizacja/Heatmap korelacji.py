import matplotlib.pyplot as plt
import seaborn as sns

try: tips=sns.load_dataset('tips')
except Exception as exc: raise SystemExit(f'Could not load seaborn Tips dataset: {exc}')
corr=tips.select_dtypes('number').corr(); fig,ax=plt.subplots(figsize=(7,6))
sns.heatmap(corr,annot=True,fmt='.2f',cmap='coolwarm',square=True,ax=ax)
ax.set_title('Tips numerical-feature correlation'); plt.tight_layout(); plt.show()
