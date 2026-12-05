import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_regression
from sklearn.linear_model import LinearRegression

X,y=make_regression(n_samples=200,n_features=1,noise=20,random_state=42); x=X[:,0]
def predict(x,w,b): return w*x+b
def compute_mse(y,prediction): return np.mean((y-prediction)**2)
def compute_gradients(x,y,w,b):
    error=predict(x,w,b)-y
    return 2*np.mean(error*x),2*np.mean(error)
w=b=0.; rate=.05; history=[]
for _ in range(1500):
    gw,gb=compute_gradients(x,y,w,b); w-=rate*gw; b-=rate*gb; history.append(compute_mse(y,predict(x,w,b)))
ref=LinearRegression().fit(X,y); print('Manual coefficients:',w,b,'sklearn:',ref.coef_[0],ref.intercept_)
fig,axes=plt.subplots(1,2,figsize=(10,4)); axes[0].scatter(x,y,s=12); order=np.argsort(x); axes[0].plot(x[order],predict(x[order],w,b),color='red'); axes[1].plot(history); axes[1].set_yscale('log'); axes[1].set_title('Loss vs iteration'); plt.tight_layout(); plt.show()
