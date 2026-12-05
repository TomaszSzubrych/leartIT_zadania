import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split,GridSearchCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import SGDRegressor
from sklearn.metrics import root_mean_squared_error

d=fetch_california_housing(); Xtr,Xte,ytr,yte=train_test_split(d.data,d.target,test_size=.2,random_state=42)
# Regularizacja ogranicza niestabilność SGD na rzeczywistym zbiorze; trzy
# wymagane w PDF hiperparametry nadal są przeszukiwane poniżej.
pipe=make_pipeline(StandardScaler(),SGDRegressor(random_state=42,tol=1e-4,alpha=.1))
grid={'sgdregressor__learning_rate':['constant','optimal','adaptive'],'sgdregressor__eta0':[.001,.01,.1],'sgdregressor__max_iter':[500,1000,2000]}
search=GridSearchCV(pipe,grid,cv=3,scoring='r2',n_jobs=1,return_train_score=True).fit(Xtr,ytr); pred=search.predict(Xte)
print('Best:',search.best_params_,'CV R2:',search.best_score_,'test R2:',search.score(Xte,yte),'test RMSE:',root_mean_squared_error(yte,pred))
# Każda komórka pokazuje średnie R2 z walidacji dla eta0 i max_iter.
results=pd.DataFrame(search.cv_results_)
rates=grid['sgdregressor__learning_rate']
fig,axes=plt.subplots(1,len(rates),figsize=(15,4),constrained_layout=True)
for ax,rate in zip(axes,rates):
    subset=results[results['param_sgdregressor__learning_rate']==rate]
    matrix=subset.pivot(index='param_sgdregressor__max_iter',columns='param_sgdregressor__eta0',values='mean_test_score').astype(float)
    image=ax.imshow(matrix.to_numpy(),aspect='auto',cmap='viridis')
    ax.set(title=f'learning_rate={rate}',xlabel='eta0',ylabel='max_iter',xticks=range(len(matrix.columns)),xticklabels=matrix.columns,yticks=range(len(matrix.index)),yticklabels=matrix.index)
    for row in range(matrix.shape[0]):
        for col in range(matrix.shape[1]):
            ax.text(col,row,f'{matrix.iloc[row,col]:.3g}',ha='center',va='center',fontsize=8,color='white')
fig.colorbar(image,ax=axes,label='Mean CV R2',shrink=.8)
plt.show()
