import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import root_mean_squared_error,r2_score

d=fetch_california_housing(); Xtr,Xte,ytr,yte=train_test_split(d.data,d.target,test_size=.2,random_state=42)
m=make_pipeline(StandardScaler(),LinearRegression()).fit(Xtr,ytr); pred=m.predict(Xte)
print('RMSE',root_mean_squared_error(yte,pred),'R2',r2_score(yte,pred))
plt.scatter(yte,pred,s=8,alpha=.3); lo=min(yte.min(),pred.min()); hi=max(yte.max(),pred.max()); plt.plot([lo,hi],[lo,hi],'r--'); plt.xlabel('Actual'); plt.ylabel('Predicted'); plt.title('California Housing'); plt.tight_layout(); plt.show()
