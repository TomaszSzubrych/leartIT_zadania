import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split

X,y=make_regression(n_samples=500,n_features=5,noise=50,random_state=42); Xtr,Xrest,ytr,yrest=train_test_split(X,y,test_size=.3,random_state=42); Xval,Xte,yval,yte=train_test_split(Xrest,yrest,test_size=.5,random_state=42)
mean=Xtr.mean(0); std=Xtr.std(0); Xtr=(Xtr-mean)/std; Xval=(Xval-mean)/std; Xte=(Xte-mean)/std
def train(early):
    w=np.zeros(Xtr.shape[1]); b=0.; best=(float('inf'),None,None); wait=0; history=[]; rate=.01
    for epoch in range(1000):
        error=Xtr@w+b-ytr; w-=rate*2*(Xtr.T@error)/len(ytr); b-=rate*2*error.mean()
        val_loss=np.mean((Xval@w+b-yval)**2); history.append(val_loss)
        if val_loss<best[0]-1e-8: best=(val_loss,w.copy(),b); wait=0
        else: wait+=1
        if early and wait>=10: break
    if early: w,b=best[1],best[2]
    return epoch+1,history,np.mean((Xte@w+b-yte)**2),best[0]
for early,name in [(False,'no early stopping'),(True,'early stopping')]:
    epochs,hist,test,best=train(early); print(name,'epochs',epochs,'best validation',best,'test MSE',test); plt.plot(hist,label=name)
plt.xlabel('Epoch'); plt.ylabel('Validation MSE'); plt.legend(); plt.title('Early stopping'); plt.show()
