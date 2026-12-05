from collections import Counter
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

d=load_iris(); Xtr,Xte,ytr,yte=train_test_split(d.data,d.target,test_size=.2,random_state=42,stratify=d.target)
for name,y in [('train',ytr),('test',yte)]:
    total=len(y); print(name,'n=',total,[(d.target_names[k],v,f'{v/total:.1%}') for k,v in sorted(Counter(y).items())])
print('Stratification preserves the class proportions across the split.')
