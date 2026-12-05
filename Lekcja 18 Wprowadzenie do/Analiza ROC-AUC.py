import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import roc_curve,roc_auc_score

d=load_breast_cancer(); Xtr,Xte,ytr,yte=train_test_split(d.data,d.target,test_size=.2,random_state=42,stratify=d.target)
models={'Logistic Regression':make_pipeline(StandardScaler(),LogisticRegression(max_iter=2000)), 'Random Forest':RandomForestClassifier(n_estimators=300,random_state=42), 'SVM':make_pipeline(StandardScaler(),SVC(probability=True,random_state=42))}
for name,model in models.items():
    model.fit(Xtr,ytr); scores=model.predict_proba(Xte)[:,1]; fpr,tpr,_=roc_curve(yte,scores); auc=roc_auc_score(yte,scores); plt.plot(fpr,tpr,label=f'{name} AUC={auc:.3f}'); print(name,'AUC',auc)
plt.plot([0,1],[0,1],'k--'); plt.xlabel('False positive rate'); plt.ylabel('True positive rate'); plt.title('ROC curves'); plt.legend(); plt.grid(alpha=.2); plt.show()
