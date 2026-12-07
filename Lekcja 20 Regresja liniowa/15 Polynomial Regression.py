"""Zadanie 15: stopnie wielomianu dla sygnału kwadratowego."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

rng=np.random.default_rng(42)
x=np.linspace(-4,4,240).reshape(-1,1)
y=(x[:,0]**2+2*x[:,0]+1)+rng.normal(0,3,len(x))
xt,xv,yt,yv=train_test_split(x,y,test_size=.2,random_state=42)
rows=[]; models={}
for degree in (1,2,3,5):
    model=make_pipeline(PolynomialFeatures(degree=degree,include_bias=False),LinearRegression()).fit(xt,yt)
    models[degree]=model
    rows.append({"stopień":degree,"R2_train":r2_score(yt,model.predict(xt)),"R2_test":r2_score(yv,model.predict(xv))})
print(pd.DataFrame(rows).set_index("stopień").to_string(float_format=lambda z:f"{z:.4f}"))
grid=np.linspace(x.min(),x.max(),300).reshape(-1,1)
plt.scatter(x,y,s=12,alpha=.4,label="dane")
for degree,model in models.items(): plt.plot(grid,model.predict(grid),label=f"stopień {degree}")
plt.legend(); plt.title("Dopasowanie wielomianów"); plt.tight_layout(); plt.show()
print("Stopień 2 odpowiada generującemu sygnałowi; wyższy stopień może zmniejszać błąd train bez poprawy generalizacji.")
