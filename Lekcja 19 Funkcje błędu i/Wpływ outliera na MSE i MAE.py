import numpy as np
import matplotlib.pyplot as plt

rng=np.random.default_rng(42); values=rng.normal(50,10,20); augmented=np.r_[values,200]
def metrics(x):
    prediction=x.mean(); return np.mean((x-prediction)**2),np.mean(np.abs(x-prediction))
before=metrics(values); after=metrics(augmented)
print('before MSE, MAE:',before,'after:',after,'increase:',(after[0]-before[0],after[1]-before[1]))
fig,ax=plt.subplots(); ax.scatter(np.arange(len(augmented)),augmented); ax.axhline(augmented.mean(),color='red',label='mean prediction'); ax.annotate('outlier',(20,200)); ax.set(xlabel='Observation',ylabel='Value',title='Outlier effect'); ax.legend(); plt.show()
