"""Zadanie 20: pełny projekt; także źródłowa wersja komórkowa notebooka."""
import math
import numpy as np
import sys
sys.stdout.reconfigure(encoding="utf-8")
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.compose import ColumnTransformer
from sklearn.datasets import fetch_california_housing
from sklearn.dummy import DummyRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, SGDRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import KFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.base import clone
import math

def normal_ppf(p):
    """Kwantyl rozk?adu standardowego N(0, 1), wyznaczony metod? bisekcji."""
    if not 0 < p < 1:
        return -math.inf if p <= 0 else math.inf
    lo, hi = -10.0, 10.0
    for _ in range(60):
        mid = (lo + hi) / 2
        cdf = 0.5 * (1 + math.erf(mid / math.sqrt(2)))
        if cdf < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2

def jarque_bera(x):
    import numpy as np
    x = np.asarray(x, dtype=float)
    deviations = x - x.mean()
    scale = np.sqrt(np.mean(deviations**2))
    if scale == 0:
        return 0.0, 1.0
    skew = np.mean((deviations / scale)**3)
    excess = np.mean((deviations / scale)**4) - 3
    statistic = len(x) / 6 * (skew**2 + excess**2 / 4)
    return statistic, math.exp(-statistic / 2)


# 1. Dane i cechy
housing = fetch_california_housing()
X = pd.DataFrame(housing.data, columns=housing.feature_names)
y = pd.Series(housing.target, name="MedHouseVal")
X["RoomsPerHousehold"] = X.AveRooms / X.AveOccup.clip(lower=0.1)
X["BedroomsPerRoom"] = X.AveBedrms / X.AveRooms.clip(lower=0.1)
X["PopulationPerHousehold"] = X.Population / X.AveOccup.clip(lower=0.1)
features = list(X.columns)
print("Dane:", X.shape, "target:", y.shape)

# 2. EDA: rozkłady cech, boxploty, korelacje i target outlier count.
fig, ax = plt.subplots(1, 2, figsize=(15, 5))
X.hist(bins=30, figsize=(14, 10), layout=(4, 3)); plt.suptitle("Rozkłady cech"); plt.tight_layout(); plt.show()
plt.figure(figsize=(14, 5)); sns.boxplot(data=X, orient="h", showfliers=False); plt.title("Boxploty cech (bez rysowania punktów odstających)"); plt.tight_layout(); plt.show()
plt.figure(figsize=(11, 9)); sns.heatmap(X.assign(MedHouseVal=y).corr(), cmap="RdBu_r", center=0); plt.title("Macierz korelacji"); plt.tight_layout(); plt.show()
q1, q3 = y.quantile([.25, .75]); iqr = q3-q1
outliers = int(((y < q1-1.5*iqr) | (y > q3+1.5*iqr)).sum())
print(f"Target: mediana={y.median():.3f} (jednostki 100 tys. USD), outliery regułą 1.5×IQR: {outliers} ({outliers/len(y):.1%}).")

# 3. Podział i pipeline: imputacja, standaryzacja; scaler dopasowuje się wyłącznie w foldzie treningowym.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, random_state=42)
def scaled_pipeline(estimator):
    return Pipeline([("imputer", SimpleImputer(strategy="median")), ("scaler", StandardScaler()), ("model", estimator)])
models = {
    "Dummy mean": Pipeline([("imputer", SimpleImputer(strategy="median")), ("model", DummyRegressor(strategy="mean"))]),
    "LinearRegression": scaled_pipeline(LinearRegression()),
    "SGDRegressor": scaled_pipeline(SGDRegressor(max_iter=3000, tol=1e-4, alpha=0.001, random_state=42, early_stopping=True)),
}
cv = KFold(n_splits=5, shuffle=True, random_state=42)
print("\n5-fold CV R²:")
cv_rows=[]
for name, estimator in models.items():
    # CV uses a reproducible 6000-row sample to keep execution practical.
    cv_idx = X.sample(n=6000, random_state=42).index
    scores = cross_val_score(estimator, X.loc[cv_idx], y.loc[cv_idx], cv=cv, scoring="r2", n_jobs=-1)
    cv_rows.append({"model":name,"CV_R2_mean":scores.mean(),"CV_R2_std":scores.std()})
print(pd.DataFrame(cv_rows).set_index("model").to_string(float_format=lambda z:f"{z:.4f}"))

# 4. Train on training split and compare final holdout metrics.
test_rows=[]; fitted={}
for name, estimator in models.items():
    model=clone(estimator).fit(X_train,y_train); fitted[name]=model
    pred=model.predict(X_test)
    test_rows.append({"model":name,"MSE":mean_squared_error(y_test,pred),"RMSE":np.sqrt(mean_squared_error(y_test,pred)),"MAE":mean_absolute_error(y_test,pred),"R2_test":r2_score(y_test,pred)})
metrics=pd.DataFrame(test_rows).set_index("model")
print("\nWyniki holdout:\n",metrics.to_string(float_format=lambda z:f"{z:.4f}"))
best_name=metrics["R2_test"].idxmax(); best=fitted[best_name]; pred=best.predict(X_test)
print(f"\nWybrany model: {best_name}; test R²={metrics.loc[best_name,'R2_test']:.4f}; cel > 0.6: {metrics.loc[best_name,'R2_test'] > .6}.")

# 5. Residual diagnostics: test residual histogram and manual normal Q-Q.
resid=y_test.to_numpy()-pred
fig,ax=plt.subplots(1,2,figsize=(11,4)); ax[0].hist(resid,bins=45,edgecolor="white"); ax[0].set(title=f"Reszty test — {best_name}",xlabel="reszta")
r_sorted=np.sort((resid-resid.mean())/resid.std()); n=len(r_sorted)
q=np.array([normal_ppf((i+.5)/n) for i in range(n)])
ax[1].scatter(q,r_sorted,s=8,alpha=.3); ax[1].plot([q.min(),q.max()],[q.min(),q.max()],"r--"); ax[1].set(title="Q-Q plot reszt",xlabel="kwantyl N(0,1)",ylabel="kwantyl empiryczny"); fig.tight_layout(); plt.show()

# 6. VIF on engineered predictors, computed on a reproducible sample; remove target leakage.
vif_X=X.sample(n=4000,random_state=42)
vif_rows=[]
for feature in vif_X.columns:
    other=vif_X.drop(columns=feature)
    aux=LinearRegression().fit(other,vif_X[feature])
    aux_r2=aux.score(other,vif_X[feature])
    vif_rows.append({"cecha":feature,"VIF":1/(1-aux_r2) if aux_r2<1 else np.inf})
vif_table=pd.DataFrame(vif_rows).sort_values("VIF",ascending=False)
print("\nVIF (próbka 4000):\n",vif_table.to_string(index=False,float_format=lambda z:f"{z:.2f}"))

# 7. Business interpretation: coefficients in standardized-feature units for linear models.
print("\nWnioski biznesowe:")
if best_name == "LinearRegression":
    coefs=pd.Series(best.named_steps["model"].coef_,index=features).sort_values(key=np.abs,ascending=False)
    print("Trzy największe standaryzowane współczynniki (związki warunkowe, nie dowód przyczynowości):")
    print(coefs.head(3).to_string())
else:
    linear=fitted["LinearRegression"]
    coefs=pd.Series(linear.named_steps["model"].coef_,index=features).sort_values(key=np.abs,ascending=False)
    print("Najważniejsze standaryzowane współczynniki modelu LinearRegression (porównywalny model interpretacyjny):")
    print(coefs.head(3).to_string())
print("Wartości targetu są w jednostkach 100 tys. USD. MedInc zwykle niesie silny sygnał; lokalizacja i skład gospodarstwa także wpływają na cenę. Współczynniki opisują zależności przy stałych pozostałych cechach.")
