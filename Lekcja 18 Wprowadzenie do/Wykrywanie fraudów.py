import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import precision_score,recall_score,f1_score,roc_auc_score,ConfusionMatrixDisplay,confusion_matrix,roc_curve
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

X,y=make_classification(n_samples=5000,n_features=20,n_informative=8,weights=[.98,.02],random_state=42)
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
models={'Logistic':make_pipeline(StandardScaler(),LogisticRegression(class_weight=None,max_iter=2000)), 'Logistic balanced':make_pipeline(StandardScaler(),LogisticRegression(class_weight='balanced',max_iter=2000)), 'Random Forest':RandomForestClassifier(class_weight=None,n_estimators=200,random_state=42), 'Random Forest balanced':RandomForestClassifier(class_weight='balanced',n_estimators=200,random_state=42), 'SVC':make_pipeline(StandardScaler(),SVC(class_weight=None,probability=True,random_state=42)), 'SVC balanced':make_pipeline(StandardScaler(),SVC(class_weight='balanced',probability=True,random_state=42))}
fig,axes=plt.subplots(1,2,figsize=(11,4))
for name,m in models.items():
    m.fit(Xtr,ytr); pred=m.predict(Xte); score=m.predict_proba(Xte)[:,1]
    print(name,'precision',precision_score(yte,pred,zero_division=0),'recall',recall_score(yte,pred),'F1',f1_score(yte,pred),'ROC-AUC',roc_auc_score(yte,score))
    fpr,tpr,_=roc_curve(yte,score); axes[0].plot(fpr,tpr,label=name)
    if 'balanced' in name and name.startswith('Logistic'):
        ConfusionMatrixDisplay(confusion_matrix(yte,pred),display_labels=['legitimate','fraud']).plot(ax=axes[1],values_format='d',colorbar=False)
axes[0].plot([0,1],[0,1],'k--'); axes[0].set(xlabel='False positive rate',ylabel='True positive rate',title='Fraud ROC curves'); axes[0].legend(fontsize=7)
axes[1].set_title('Balanced Logistic confusion matrix'); fig.tight_layout(); plt.show()
print('Business note: false negatives miss fraud; false positives create manual review cost.')
