from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.ensemble import VotingClassifier,RandomForestClassifier,ExtraTreesClassifier,GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

d=load_digits(); Xtr,Xte,ytr,yte=train_test_split(d.data,d.target,test_size=.2,random_state=42,stratify=d.target)
estimators=[('logistic',make_pipeline(StandardScaler(),LogisticRegression(max_iter=3000))),('rf',RandomForestClassifier(n_estimators=200,random_state=42)),('extra',ExtraTreesClassifier(n_estimators=200,random_state=42)),('knn',make_pipeline(StandardScaler(),KNeighborsClassifier(5))),('gb',GradientBoostingClassifier(random_state=42))]
for name,model in estimators: model.fit(Xtr,ytr); print(name,accuracy_score(yte,model.predict(Xte)))
voting=VotingClassifier(estimators=estimators,voting='soft',n_jobs=-1).fit(Xtr,ytr); print('Soft voting',accuracy_score(yte,voting.predict(Xte)))
