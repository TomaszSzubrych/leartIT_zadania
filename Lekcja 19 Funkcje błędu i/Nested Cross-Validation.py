from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import KFold,GridSearchCV,cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge

d=fetch_california_housing(); X,y=d.data,d.target; outer=KFold(5,shuffle=True,random_state=42); inner=KFold(3,shuffle=True,random_state=43)
scores=[]
for train_idx,test_idx in outer.split(X):
    search=GridSearchCV(make_pipeline(StandardScaler(),Ridge()),{'ridge__alpha':[.1,1,10,100]},cv=inner,scoring='neg_root_mean_squared_error',n_jobs=-1)
    search.fit(X[train_idx],y[train_idx]); score=-search.score(X[test_idx],y[test_idx]); scores.append(score); print('outer RMSE',score,'alpha',search.best_params_)
simple=-cross_val_score(make_pipeline(StandardScaler(),Ridge(alpha=1)),X,y,cv=outer,scoring='neg_root_mean_squared_error',n_jobs=-1)
print('Nested CV RMSE mean/std:',sum(scores)/len(scores),__import__('numpy').std(scores,ddof=1)); print('Fixed alpha CV RMSE mean/std:',simple.mean(),simple.std(ddof=1))
