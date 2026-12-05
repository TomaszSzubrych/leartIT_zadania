import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import learning_curve,StratifiedKFold
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

d=load_digits(); cv=StratifiedKFold(5,shuffle=True,random_state=42); models={'Decision Tree':DecisionTreeClassifier(random_state=42),'Random Forest':RandomForestClassifier(n_estimators=50,max_depth=5,random_state=42)}
fig,axes=plt.subplots(1,2,figsize=(12,5))
for ax,(name,model) in zip(axes,models.items()):
    sizes,train,val=learning_curve(model,d.data,d.target,cv=cv,train_sizes=[.1,.25,.5,.75,1],scoring='accuracy',n_jobs=-1)
    ax.plot(sizes,train.mean(axis=1),'o-',label='Train'); ax.plot(sizes,val.mean(axis=1),'o-',label='CV'); ax.set(title=name,xlabel='Training samples',ylabel='Accuracy'); ax.legend(); ax.grid(alpha=.2)
plt.tight_layout(); plt.show(); print('Interpretation: a large train-validation gap suggests overfitting; low scores on both suggest underfitting.')
