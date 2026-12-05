import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split,cross_val_score,GridSearchCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler,FunctionTransformer
from sklearn.linear_model import LinearRegression,Ridge
from sklearn.ensemble import RandomForestRegressor,HistGradientBoostingRegressor
from sklearn.metrics import root_mean_squared_error,r2_score

d=fetch_california_housing(); X=pd.DataFrame(d.data,columns=d.feature_names); y=d.target
print(X.describe().round(2)); print('Target quantiles:',np.quantile(y,[0,.25,.5,.75,1])); print('Correlation with target:\n',X.assign(target=y).corr().target.sort_values(ascending=False))
fig,axes=plt.subplots(1,2,figsize=(10,4)); axes[0].hist(y,bins=40); axes[0].set_title('Target distribution'); axes[1].boxplot(X['MedInc']); axes[1].set_title('MedInc outliers'); plt.tight_layout(); plt.show()
X['RoomsPerOccupant']=X['AveRooms']/X['AveOccup'].clip(lower=.1); X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=.2,random_state=42)
models={'Linear':make_pipeline(StandardScaler(),LinearRegression()),'Ridge':make_pipeline(StandardScaler(),Ridge()),'RandomForest':RandomForestRegressor(n_estimators=120,max_depth=18,n_jobs=-1,random_state=42)}; cv_results=[]
for name,m in models.items():
    start=time.perf_counter(); scores=cross_val_score(m,X_train,y_train,cv=5,scoring='neg_root_mean_squared_error',n_jobs=-1); elapsed=time.perf_counter()-start; cv_results.append((name,-scores.mean(),scores.std(),elapsed)); print(name,'CV RMSE',-scores.mean(),'+/-',scores.std(),'seconds',elapsed)
best=RandomForestRegressor(random_state=42,n_jobs=-1); search=GridSearchCV(best,{'n_estimators':[100,160],'max_depth':[14,20]},cv=3,scoring='neg_root_mean_squared_error',n_jobs=-1).fit(X_train,y_train)
pred=search.predict(X_test); print('Best params',search.best_params_,'test RMSE',root_mean_squared_error(y_test,pred),'R2',r2_score(y_test,pred))
print('Green IT note: compare CV runtime and error; prefer simpler/faster models when accuracy is adequate.')
