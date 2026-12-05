import seaborn as sns
import matplotlib.pyplot as plt

try: tips=sns.load_dataset('tips')
except Exception as exc: raise SystemExit(f'Could not load seaborn Tips dataset: {exc}')
grid=sns.FacetGrid(tips,col='time',row='smoker',margin_titles=True)
grid.map_dataframe(sns.histplot,x='tip',kde=True); grid.set_axis_labels('Tip','Count'); grid.fig.subplots_adjust(top=.9)
grid.fig.suptitle('Tip distributions by meal time and smoking status'); plt.show()
