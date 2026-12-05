from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

d=load_wine(); Xtr,Xte,ytr,yte=train_test_split(d.data,d.target,test_size=.2,random_state=42,stratify=d.target)
models={'LogisticRegression':make_pipeline(StandardScaler(),LogisticRegression(max_iter=2000)), 'DecisionTree':DecisionTreeClassifier(random_state=42), 'KNN':make_pipeline(StandardScaler(),KNeighborsClassifier())}
for name,model in models.items(): model.fit(Xtr,ytr); print(f'{name:20} accuracy={accuracy_score(yte,model.predict(Xte)):.3f}')
