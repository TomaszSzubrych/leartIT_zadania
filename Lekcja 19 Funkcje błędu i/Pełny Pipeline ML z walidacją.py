import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split,KFold,cross_val_score,GridSearchCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression,Ridge
from sklearn.ensemble import RandomForestRegressor,HistGradientBoostingRegressor
from sklearn.metrics import root_mean_squared_error,r2_score,mean_absolute_error

data=fetch_california_housing(); X=pd.DataFrame(data.data,columns=data.feature_names); y=data.target
print('Feature summary:\n',X.describe().round(2)); print('Target quantiles:',np.quantile(y,[0,.25,.5,.75,1])); print('Feature-target correlations:\n',X.assign(target=y).corr().target.sort_values(ascending=False))
fig,axes=plt.subplots(1,3,figsize=(13,4)); axes[0].hist(y,bins=40); axes[0].set_title('Target'); axes[1].boxplot(X.MedInc); axes[1].set_title('MedInc outliers'); axes[2].scatter(X.MedInc,y,s=2,alpha=.15); axes[2].set_title('MedInc vs target'); plt.tight_layout(); plt.show()
X['RoomsPerOccupant']=X.AveRooms/X.AveOccup.clip(lower=.1); X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=.2,random_state=42)
cv=KFold(5,shuffle=True,random_state=42); candidates={'Linear':make_pipeline(StandardScaler(),LinearRegression()),'Ridge':make_pipeline(StandardScaler(),Ridge(alpha=10)),'RandomForest':RandomForestRegressor(n_estimators=120,max_depth=18,n_jobs=-1,random_state=42)}; results=[]
for name,model in candidates.items():
    start=time.perf_counter(); scores=-cross_val_score(model,X_train,y_train,cv=cv,scoring='neg_root_mean_squared_error',n_jobs=-1); seconds=time.perf_counter()-start; results.append((name,scores.mean(),scores.std(ddof=1),seconds)); print(name,'CV RMSE',scores.mean(),'+/-',scores.std(ddof=1),'seconds',seconds)
search=GridSearchCV(RandomForestRegressor(random_state=42,n_jobs=-1),{'n_estimators':[100,160],'max_depth':[14,20]},cv=3,scoring='neg_root_mean_squared_error',n_jobs=-1).fit(X_train,y_train)
prediction=search.predict(X_test); print('Best params',search.best_params_,'test RMSE',root_mean_squared_error(y_test,prediction),'MAE',mean_absolute_error(y_test,prediction),'R2',r2_score(y_test,prediction))
best=search.best_estimator_; importances=best.feature_importances_; order=np.argsort(importances)[::-1]; print('Feature importance:',list(zip(X.columns[order],importances[order])))
print('Green IT comparison: compare measured CV runtime with RMSE; choose a simpler model if its error is acceptable.')
