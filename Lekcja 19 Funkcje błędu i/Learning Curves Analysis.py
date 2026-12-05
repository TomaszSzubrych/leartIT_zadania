import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import learning_curve,KFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import SGDRegressor

d=fetch_california_housing(); model=make_pipeline(StandardScaler(),SGDRegressor(max_iter=2000,tol=1e-3,random_state=42))
sizes,train,val=learning_curve(model,d.data,d.target,train_sizes=[.1,.25,.5,.75,1],cv=KFold(5,shuffle=True,random_state=42),scoring='neg_mean_squared_error',n_jobs=-1)
train_mse=-train.mean(axis=1); val_mse=-val.mean(axis=1)
plt.plot(sizes,train_mse,'o-',label='Train'); plt.plot(sizes,val_mse,'o-',label='Validation'); plt.xlabel('Training size'); plt.ylabel('MSE'); plt.legend(); plt.grid(alpha=.2); plt.show()
print('Train MSE:',train_mse); print('Validation MSE:',val_mse); print('A persistent gap suggests variance; high close curves suggest bias. Consider regularization, more data, or richer features as appropriate.')
