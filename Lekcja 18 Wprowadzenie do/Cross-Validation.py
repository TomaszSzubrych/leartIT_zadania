import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import StratifiedKFold,cross_val_score
from sklearn.ensemble import RandomForestClassifier

d=load_iris(); cv=StratifiedKFold(n_splits=5,shuffle=True,random_state=42); scores=cross_val_score(RandomForestClassifier(n_estimators=200,random_state=42),d.data,d.target,cv=cv)
print(f'5-fold accuracy mean={scores.mean():.4f}, std={scores.std(ddof=1):.4f}; folds={scores}')
plt.boxplot(scores,tick_labels=['Random Forest']); plt.ylabel('Accuracy'); plt.title('Stratified 5-fold CV'); plt.show()
