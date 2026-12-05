from sklearn.datasets import make_multilabel_classification
from sklearn.model_selection import train_test_split
from sklearn.multioutput import MultiOutputClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import hamming_loss,accuracy_score

X,Y=make_multilabel_classification(n_samples=1500,n_features=20,n_classes=5,n_labels=2,random_state=42)
Xtr,Xte,Ytr,Yte=train_test_split(X,Y,test_size=.2,random_state=42)
for name,base in [('Logistic',LogisticRegression(max_iter=2000)),('Random Forest',RandomForestClassifier(n_estimators=150,random_state=42))]:
    model=MultiOutputClassifier(base).fit(Xtr,Ytr); pred=model.predict(Xte)
    print(name,'Hamming loss',hamming_loss(Yte,pred),'subset accuracy',accuracy_score(Yte,pred))
