import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier

d=load_wine(); m=RandomForestClassifier(n_estimators=300,random_state=42).fit(d.data,d.target); order=np.argsort(m.feature_importances_)
fig,ax=plt.subplots(figsize=(8,7)); bars=ax.barh(np.array(d.feature_names)[order],m.feature_importances_[order]); ax.bar_label(bars,fmt='%.3f'); ax.set(title='Wine Random Forest feature importance',xlabel='Importance'); plt.tight_layout(); plt.show()
