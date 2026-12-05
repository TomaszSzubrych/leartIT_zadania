import time
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_regression

X,y=make_regression(n_samples=1000,n_features=1,noise=30,random_state=42); x=X[:,0]; rng=np.random.default_rng(42)
def train(mode):
    w=b=0.; rate=.01; history=[]; begin=time.perf_counter()
    for epoch in range(100):
        order=rng.permutation(len(x)); batch=len(x) if mode=='batch' else 32 if mode=='mini-batch' else 1
        for start in range(0,len(x),batch):
            ix=order[start:start+batch]; error=w*x[ix]+b-y[ix]; w-=rate*2*np.mean(error*x[ix]); b-=rate*2*np.mean(error)
        history.append(np.mean((w*x+b-y)**2))
    return time.perf_counter()-begin,history
for mode in ('batch','mini-batch','stochastic'):
    elapsed,loss=train(mode); print(mode,'seconds',elapsed,'final MSE',loss[-1],'epochs',len(loss)); plt.plot(loss,label=mode)
plt.xlabel('Epoch'); plt.ylabel('MSE'); plt.legend(); plt.title('Batch variants'); plt.show()
