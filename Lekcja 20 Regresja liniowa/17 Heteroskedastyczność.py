"""Zadanie 17: pomocnicza regresja BP, korelacje |reszt| i log1p(target)."""
import numpy as np
import sys
sys.stdout.reconfigure(encoding="utf-8")
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
from sklearn.datasets import fetch_california_housing
import pandas as pd

def california_data():
    dataset = fetch_california_housing()
    return pd.DataFrame(dataset.data, columns=dataset.feature_names), pd.Series(dataset.target, name="MedHouseVal")


X,y=california_data()
Xt,Xv,yt,yv=train_test_split(X,y,test_size=.2,random_state=42)
model=LinearRegression().fit(Xt,yt); pred=model.predict(Xt); resid=yt.to_numpy()-pred
aux=LinearRegression().fit(Xt,resid**2); r2_aux=aux.score(Xt,resid**2); lm=len(yt)*r2_aux
corr=pd.Series({col:np.corrcoef(np.abs(resid),Xt[col])[0,1] for col in Xt.columns}).sort_values(key=np.abs,ascending=False)
print(f"R² regresji pomocniczej e²~X: {r2_aux:.5f}; n*R²={lm:.2f}; liczba cech k={X.shape[1]}.")
print("Ranking korelacji |e| z cechami:\n",corr.to_string())
fig,ax=plt.subplots(1,2,figsize=(11,4)); ax[0].scatter(pred,np.abs(resid),s=8,alpha=.25); ax[0].set(xlabel="ŷ",ylabel="|reszta|",title="Kontrola lejka")
ax[1].barh(corr.index[::-1],corr.values[::-1]); ax[1].set(title="Korelacja |reszt| z cechami"); fig.tight_layout(); plt.show()
plain_r2=r2_score(yv,LinearRegression().fit(Xt,yt).predict(Xv))
log_model=LinearRegression().fit(Xt,np.log1p(yt)); log_r2=r2_score(np.log1p(yv),log_model.predict(Xv))
print(f"R² test na skali oryginalnej={plain_r2:.4f}; R² test log1p(target)={log_r2:.4f} (R² log liczone na skali log).")
print("n*R² pomocniczej regresji jest diagnostyczną aproksymacją; jego rozkład chi-kwadrat nie jest tu dokładnym testem White'a dla wszystkich kwadratów i interakcji.")
