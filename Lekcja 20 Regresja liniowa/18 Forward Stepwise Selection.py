"""Zadanie 18: forward selection według 3-fold CV R²."""
import numpy as np
import sys
sys.stdout.reconfigure(encoding="utf-8")
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold,cross_val_score
from sklearn.datasets import fetch_california_housing
import pandas as pd

def california_data():
    dataset = fetch_california_housing()
    return pd.DataFrame(dataset.data, columns=dataset.feature_names), pd.Series(dataset.target, name="MedHouseVal")


X,y=california_data(); rng=np.random.default_rng(42); idx=rng.choice(len(y),size=2500,replace=False); X=X.iloc[idx]; y=y.iloc[idx]
remaining=list(X.columns); selected=[]; scores=[]; best_score=-np.inf
cv=KFold(3,shuffle=True,random_state=42)
while remaining:
    candidates=[]
    for feature in remaining:
        score=cross_val_score(LinearRegression(),X[selected+[feature]],y,cv=cv,scoring="r2",n_jobs=-1).mean()
        candidates.append((score,feature))
    score,feature=max(candidates)
    if selected and score <= best_score+1e-4:
        print(f"Stop: dodanie {feature} poprawia CV R² o mniej niż 0.0001."); break
    selected.append(feature); remaining.remove(feature); scores.append(score); best_score=score
    print(f"{len(selected)} cech: dodano {feature}; CV R²={score:.4f}")
plt.plot(range(1,len(scores)+1),scores,"o-"); plt.xlabel("liczba cech"); plt.ylabel("3-fold CV R²"); plt.title("Forward stepwise selection"); plt.tight_layout(); plt.show()
print("Wybrany zestaw:",selected)
