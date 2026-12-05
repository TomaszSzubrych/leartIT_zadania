import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split

X,y=make_regression(n_samples=1000,n_features=10,noise=10,random_state=42); Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42); mean=Xtr.mean(0); std=Xtr.std(0); Xtr=(Xtr-mean)/std; Xte=(Xte-mean)/std
def train(schedule):
    w=np.zeros(Xtr.shape[1]); b=0.; losses=[]; rates=[]; rng=np.random.default_rng(42)
    for epoch in range(100):
        lr=.01 if schedule=='constant' else .01*.5**(epoch//20) if schedule=='step' else .01*np.exp(-.05*epoch); rates.append(lr)
        for i in rng.permutation(len(Xtr)):
            error=Xtr[i]@w+b-ytr[i]; w-=lr*2*error*Xtr[i]; b-=lr*2*error
        losses.append(np.mean((Xtr@w+b-ytr)**2))
    return w,b,losses,rates,np.mean((Xte@w+b-yte)**2)
fig,axes=plt.subplots(1,2,figsize=(11,4))
for mode in ('constant','step','exponential'):
    w,b,loss,rates,test=train(mode); axes[0].plot(loss,label=mode); axes[1].plot(rates,label=mode); print(mode,'train MSE',loss[-1],'test MSE',test)
axes[0].set(title='Training MSE',xlabel='Epoch'); axes[1].set(title='Learning rate',xlabel='Epoch'); axes[0].legend(); axes[1].legend(); plt.tight_layout(); plt.show()
