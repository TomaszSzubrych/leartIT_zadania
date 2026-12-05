import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import KFold,cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import SGDRegressor

d=fetch_california_housing(); cv=KFold(5,shuffle=True,random_state=42)
models={'constant':SGDRegressor(learning_rate='constant',eta0=.01,max_iter=2000,tol=1e-3,random_state=42),'adaptive':SGDRegressor(learning_rate='adaptive',eta0=.1,max_iter=2000,tol=1e-3,random_state=42),'invscaling':SGDRegressor(learning_rate='invscaling',eta0=.01,max_iter=2000,tol=1e-3,random_state=42)}; results=[]
for name,model in models.items():
    scores=-cross_val_score(make_pipeline(StandardScaler(),model),d.data,d.target,cv=cv,scoring='neg_root_mean_squared_error',n_jobs=-1); results.append(scores); print(name,f'RMSE={scores.mean():.3f} +/- {scores.std(ddof=1):.3f}')
plt.boxplot(results,tick_labels=list(models)); plt.ylabel('5-fold RMSE'); plt.xticks(rotation=20); plt.tight_layout(); plt.show()
