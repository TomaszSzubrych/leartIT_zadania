from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import SGDRegressor
from sklearn.metrics import mean_squared_error

d=fetch_california_housing(); Xtr,Xte,ytr,yte=train_test_split(d.data,d.target,test_size=.2,random_state=42)
m=make_pipeline(StandardScaler(),SGDRegressor(max_iter=3000,tol=1e-4,random_state=42)).fit(Xtr,ytr)
train=mean_squared_error(ytr,m.predict(Xtr)); test=mean_squared_error(yte,m.predict(Xte))
print(f'Train MSE={train:.4f}; test MSE={test:.4f}; ratio={test/train:.2f}')
print('A large test/train gap may indicate overfitting; interpret both errors.')
