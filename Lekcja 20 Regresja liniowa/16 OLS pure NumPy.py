"""Zadanie 16: analityczny OLS, sklearn i lstsq; przykład współliniowości."""
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.datasets import fetch_california_housing
import pandas as pd

def california_data():
    dataset = fetch_california_housing()
    return pd.DataFrame(dataset.data, columns=dataset.feature_names), pd.Series(dataset.target, name="MedHouseVal")


X,y=california_data()
rng=np.random.default_rng(42)
idx=rng.choice(len(y),size=3000,replace=False)
A=np.column_stack([np.ones(len(idx)),X.iloc[idx].to_numpy()]); target=y.iloc[idx].to_numpy()
beta_inv=np.linalg.inv(A.T@A)@A.T@target
beta_lstsq=np.linalg.lstsq(A,target,rcond=None)[0]
sk=LinearRegression().fit(X.iloc[idx],target)
beta_sklearn=np.r_[sk.intercept_,sk.coef_]
print("Max |manual inverse - sklearn|:",np.max(np.abs(beta_inv-beta_sklearn)))
print("Max |lstsq - sklearn|:",np.max(np.abs(beta_lstsq-beta_sklearn)))
print("manual:",beta_inv); print("sklearn:",beta_sklearn); print("lstsq:",beta_lstsq)
# Near-collinear columns make X'X's condition number roughly the square of X's.
z=rng.normal(size=300); x1=z+rng.normal(0,1e-5,len(z)); x2=z+rng.normal(0,1e-5,len(z))
ill=np.column_stack([np.ones(len(z)),x1,x2]); yy=4+2*x1-1*x2+rng.normal(0,.01,len(z))
print("\nMacierz źle uwarunkowana:")
print("cond(X)=",np.linalg.cond(ill),"cond(X'X)=",np.linalg.cond(ill.T@ill))
try:
    unstable=np.linalg.inv(ill.T@ill)@ill.T@yy
except np.linalg.LinAlgError:
    unstable=np.full(3,np.nan)
stable=np.linalg.lstsq(ill,yy,rcond=None)[0]
print("beta przez inv(X'X):",unstable)
print("beta przez lstsq:",stable)
print("Przy prawie współliniowych cechach odwrotność X'X wzmacnia błędy numeryczne; lstsq jest stabilniejszym wyborem.")
