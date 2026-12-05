import time
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split,StratifiedKFold,cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

d=load_wine(); Xtr,Xte,ytr,yte=train_test_split(d.data,d.target,test_size=.2,random_state=42,stratify=d.target)
estimators=[10,50,100,200]; depths=[3,5,10,None]; scores=np.zeros((len(depths),len(estimators))); times=np.zeros_like(scores); cv=StratifiedKFold(5,shuffle=True,random_state=42)
for i,depth in enumerate(depths):
    for j,n in enumerate(estimators):
        start=time.perf_counter(); model=RandomForestClassifier(n_estimators=n,max_depth=depth,random_state=42); fold_scores=cross_val_score(model,Xtr,ytr,cv=cv,n_jobs=-1); times[i,j]=time.perf_counter()-start; scores[i,j]=fold_scores.mean()
        print(f'n_estimators={n}, max_depth={depth}: CV accuracy={scores[i,j]:.3f} +/- {fold_scores.std(ddof=1):.3f}, seconds={times[i,j]:.3f}')
fig,ax=plt.subplots(); image=ax.imshow(scores,vmin=0,vmax=1,cmap='viridis'); ax.set(xticks=range(4),xticklabels=estimators,yticks=range(4),yticklabels=[str(d) for d in depths],xlabel='n_estimators',ylabel='max_depth',title='Test accuracy'); fig.colorbar(image,ax=ax); plt.show()
best=np.unravel_index(scores.argmax(),scores.shape); best_model=RandomForestClassifier(n_estimators=estimators[best[1]],max_depth=depths[best[0]],random_state=42).fit(Xtr,ytr); test_accuracy=accuracy_score(yte,best_model.predict(Xte)); print('Best CV configuration:',estimators[best[1]],depths[best[0]],'held-out test accuracy:',test_accuracy)
