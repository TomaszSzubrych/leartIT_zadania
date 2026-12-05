import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
from sklearn.svm import OneClassSVM
from sklearn.metrics import precision_score,recall_score

rng=np.random.default_rng(42); n=1000; time=np.arange(n); temperature=20+2*np.sin(time/40)+rng.normal(0,.5,n); y=np.zeros(n,int); anomaly_idx=rng.choice(n,40,replace=False); temperature[anomaly_idx]+=rng.choice([-1,1],40)*rng.uniform(5,10,40); y[anomaly_idx]=1
X=temperature.reshape(-1,1); models={'Isolation Forest':IsolationForest(contamination=.04,random_state=42),'One-Class SVM':OneClassSVM(nu=.04,gamma='scale')}
fig,axes=plt.subplots(len(models),1,figsize=(11,6),sharex=True)
for ax,(name,model) in zip(axes,models.items()):
    pred=(model.fit_predict(X)==-1).astype(int); print(name,'precision',precision_score(y,pred),'recall',recall_score(y,pred)); ax.plot(time,temperature,lw=.7); ax.scatter(time[pred==1],temperature[pred==1],c='red',s=12,label='detected anomaly'); ax.set_title(name); ax.legend()
plt.tight_layout(); plt.show()
