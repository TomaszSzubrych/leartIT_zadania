import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix,ConfusionMatrixDisplay,precision_score,recall_score,f1_score

d=load_breast_cancer(); Xtr,Xte,ytr,yte=train_test_split(d.data,d.target,test_size=.2,random_state=42,stratify=d.target)
m=RandomForestClassifier(n_estimators=300,random_state=42).fit(Xtr,ytr); pred=m.predict(Xte)
cm=confusion_matrix(yte,pred); ConfusionMatrixDisplay(cm,display_labels=d.target_names).plot(cmap='Blues',values_format='d'); plt.title('Breast Cancer Random Forest'); plt.tight_layout(); plt.show()
print('Precision',precision_score(yte,pred),'Recall',recall_score(yte,pred),'F1',f1_score(yte,pred))
