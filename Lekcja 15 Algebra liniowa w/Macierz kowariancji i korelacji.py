import numpy as np

def flowers(seed=42):
    rng=np.random.default_rng(seed); centers=np.array([[5,3.4,1.5,.2],[5.9,2.8,4.3,1.3],[6.6,3,5.6,2]])
    X=np.vstack([rng.normal(c,[.35,.35,.45,.25],(50,4)) for c in centers])
    return X,['sepal_length','sepal_width','petal_length','petal_width']

X,names=flowers(); covariance=np.cov(X,rowvar=False); correlation=np.corrcoef(X,rowvar=False)
for label,matrix in [('Covariance',covariance),('Correlation',correlation)]:
    print('\n'+label); print(' '*15+' '.join(f'{name[:8]:>10}' for name in names))
    for name,row in zip(names,matrix): print(f'{name:>14} '+' '.join(f'{v:10.3f}' for v in row))
strength=np.abs(correlation-np.eye(4)); i,j=np.unravel_index(np.argmax(strength),strength.shape); r=correlation[i,j]
print(f'Highest pair: {names[i]} / {names[j]}, r={r:.3f}; '+('positive' if r>0 else 'negative')+', '+('strong' if abs(r)>=.7 else 'weak/moderate'))
print('First ten pairs:',list(zip(X[:10,i].round(2),X[:10,j].round(2))))
print('Summary: the strongest feature relationship was identified.')
