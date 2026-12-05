import numpy as np

def flowers(seed=42):
    rng=np.random.default_rng(seed); centers=np.array([[5,3.4,1.5,.2],[5.9,2.8,4.3,1.3],[6.6,3,5.6,2]])
    return np.vstack([rng.normal(c,[.35,.35,.45,.25],(50,4)) for c in centers]),np.repeat(np.arange(3),50)
def distances(A,B):
    d2=(A*A).sum(1)[:,None]+(B*B).sum(1)[None,:]-2*A@B.T
    return np.sqrt(np.maximum(d2,0))

X,y=flowers(); idx=np.random.default_rng(42).permutation(150); train,test=idx[:120],idx[120:]
D=distances(X[test],X[train]); pred=[]
for row in D:
    nearest=np.argsort(row)[:5]; pred.append(np.bincount(y[train][nearest],minlength=3).argmax())
pred=np.asarray(pred); cm=np.zeros((3,3),dtype=int); np.add.at(cm,(y[test],pred),1)
print('Accuracy:',(pred==y[test]).mean()); print('Confusion matrix (true rows):\n',cm)
print('Summary: k-NN with k=5 was implemented using NumPy only.')
