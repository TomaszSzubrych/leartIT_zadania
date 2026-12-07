"""Zadanie 14: LinearRegression vs HuberRegressor przy 5% skażonych targetów."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, HuberRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
from sklearn.datasets import fetch_california_housing
import pandas as pd

def california_data():
    dataset = fetch_california_housing()
    return pd.DataFrame(dataset.data, columns=dataset.feature_names), pd.Series(dataset.target, name="MedHouseVal")


X, y = california_data()
X = X.sample(n=7000, random_state=42)
y = y.loc[X.index].copy()
rng = np.random.default_rng(42)
indices = rng.choice(len(y), size=int(.05*len(y)), replace=False)
y_cont = y.to_numpy().copy()
y_cont[indices] += rng.uniform(5, 15, len(indices))
X_train, X_test, yc_train, yc_test, y_clean_train, y_clean_test = train_test_split(X, y_cont, y.to_numpy(), test_size=.2, random_state=42)
models = {"OLS": LinearRegression(), "Huber": make_pipeline(StandardScaler(), HuberRegressor(max_iter=500))}
rows=[]; fitted={}
for name, model in models.items():
    model.fit(X_train, yc_train); fitted[name]=model
    pred=model.predict(X_test)
    for label, target in [("czysty target test", y_clean_test), ("skażony target test", yc_test)]:
        rows.append({"model":name,"ocena":label,"R2":r2_score(target,pred),"MSE":mean_squared_error(target,pred),"MAE":mean_absolute_error(target,pred)})
print(pd.DataFrame(rows).to_string(index=False, float_format=lambda v:f"{v:.4f}"))
preds={k:m.predict(X_test) for k,m in fitted.items()}
fig,ax=plt.subplots(1,2,figsize=(12,4))
ax[0].scatter(preds["OLS"], yc_test, s=8, alpha=.25, label="OLS")
ax[0].scatter(preds["Huber"], yc_test, s=8, alpha=.25, label="Huber")
ax[0].set(xlabel="predykcja",ylabel="target skażony",title="Predykcje na zbiorze testowym"); ax[0].legend()
for name,pred in preds.items(): ax[1].hist(yc_test-pred,bins=40,alpha=.45,label=name)
ax[1].set(title="Reszty na target skażonym",xlabel="reszta"); ax[1].legend(); fig.tight_layout(); plt.show()
