import matplotlib.pyplot as plt
import seaborn as sns

try: iris=sns.load_dataset('iris')
except Exception as exc: raise SystemExit(f'Could not load seaborn Iris dataset: {exc}')
counts=iris['species'].value_counts(); explode=[.12 if c==counts.max() else 0 for c in counts]
fig,ax=plt.subplots(); ax.pie(counts,labels=counts.index,autopct='%1.1f%%',explode=explode,startangle=90)
ax.set_title('Iris species proportions'); ax.axis('equal'); plt.show()
