"""Zadanie 19: stopnie 1, 2, 3, 5, 10 dla sygnału sześciennego."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

rng=np.random.default_rng(42); x=np.linspace(-3,3,200).reshape(-1,1)
y=.5*x[:,0]**3-2*x[:,0]**2+x[:,0]+rng.normal(0,2,200)
xt,xv,yt,yv=train_test_split(x,y,test_size=.2,random_state=42)
rows=[]; models={}
for degree in (1,2,3,5,10):
    model=make_pipeline(PolynomialFeatures(degree=degree,include_bias=False),LinearRegression()).fit(xt,yt); models[degree]=model
    rows.append({"stopień":degree,"R2_train":r2_score(yt,model.predict(xt)),"R2_test":r2_score(yv,model.predict(xv))})
table=pd.DataFrame(rows).set_index("stopień"); print(table.to_string(float_format=lambda v:f"{v:.4f}"))
grid=np.linspace(-3,3,400).reshape(-1,1); plt.scatter(x,y,s=12,alpha=.35,label="dane")
for degree,model in models.items(): plt.plot(grid,model.predict(grid),label=f"d={degree}")
plt.legend(ncol=2); plt.title("Regresja liniowa i wielomianowa"); plt.tight_layout(); plt.show()
best=table["R2_test"].idxmax(); print(f"Najlepszy testowy stopień: {best}; d=1 pokazuje underfitting, a luka train-test dla d=10 informuje o overfittingu.")
