import numpy as np
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

d=fetch_california_housing(); X=d.data[:,:3]; Xtr,Xte=train_test_split(X,test_size=.2,random_state=42)
scaler=StandardScaler(); train_scaled=scaler.fit_transform(Xtr); test_scaled=scaler.transform(Xte)
wrong=StandardScaler().fit_transform(np.vstack([Xtr,Xte])); wrong_test=wrong[len(Xtr):]
print('Training original means/stds:',Xtr.mean(0),Xtr.std(0)); print('Scaled training:',train_scaled.mean(0),train_scaled.std(0))
print('Test transformed by train scaler:',test_scaled.mean(0),test_scaled.std(0))
print('Max test difference vs leakage fit on all rows:',np.max(np.abs(test_scaled-wrong_test)))
