import numpy as np

def flowers(seed=42):
    rng=np.random.default_rng(seed); centers=np.array([[5,3.4,1.5,.2],[5.9,2.8,4.3,1.3],[6.6,3,5.6,2]])
    X=np.vstack([rng.normal(c,[.35,.35,.45,.25],(50,4)) for c in centers]); labels=np.repeat(['A','B','C'],50)
    return X,labels
X,labels=flowers(); centered=X-X.mean(axis=0); cov=centered.T@centered/(len(X)-1)
values,vectors=np.linalg.eigh(cov); order=np.argsort(values)[::-1]; W=vectors[:,order[:2]]
projected=centered@W; x,y=projected.T; rows,cols=20,50; grid=[['.']*cols for _ in range(rows)]
for px,py,label in zip(x,y,labels):
    col=np.clip(int((px-x.min())/(x.max()-x.min())*(cols-1)),0,cols-1)
    row=rows-1-np.clip(int((py-y.min())/(y.max()-y.min())*(rows-1)),0,rows-1)
    grid[row][col]=label if grid[row][col]=='.' else '*'
print('PCA scatter: A/B/C class, * overlap')
for line in grid: print(''.join(line))
print('Variance explained by first two PCs:',values[order[:2]].sum()/values.sum())
print('Summary: data projected onto the first two eigenvectors from task 14.')
