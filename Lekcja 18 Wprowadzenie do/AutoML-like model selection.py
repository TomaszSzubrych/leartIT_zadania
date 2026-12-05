import time
from sklearn.datasets import load_wine
from sklearn.model_selection import StratifiedKFold,cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier,ExtraTreesClassifier,GradientBoostingClassifier
from sklearn.svm import SVC

d=load_wine(); cv=StratifiedKFold(5,shuffle=True,random_state=42)
models={'Logistic':make_pipeline(StandardScaler(),LogisticRegression(max_iter=2000)),'DecisionTree':DecisionTreeClassifier(random_state=42),'RandomForest':RandomForestClassifier(n_estimators=150,random_state=42),'ExtraTrees':ExtraTreesClassifier(n_estimators=150,random_state=42),'SVM':make_pipeline(StandardScaler(),SVC()),'GradientBoosting':GradientBoostingClassifier(random_state=42)}
results=[]
for name,model in models.items():
    start=time.perf_counter(); scores=cross_val_score(model,d.data,d.target,cv=cv); elapsed=time.perf_counter()-start; results.append((scores.mean(),name,elapsed)); print(name,f'accuracy={scores.mean():.3f} +/- {scores.std(ddof=1):.3f}, seconds={elapsed:.2f}')
print('Ranking:'); [print(i+1,name,score) for i,(score,name,_) in enumerate(sorted(results,reverse=True))]
