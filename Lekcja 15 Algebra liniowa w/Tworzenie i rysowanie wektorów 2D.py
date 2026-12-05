import numpy as np
v1=np.array([3,4]); v2=np.array([1,2]); vectors=[v1,v2,v1+v2,v1-v2]; labels=['v1','v2','v1+v2','v1-v2']
def narysuj_wektory_2d(vectors,labels):
    xmin=min(0,*(int(v[0]) for v in vectors)); xmax=max(0,*(int(v[0]) for v in vectors)); ymin=min(0,*(int(v[1]) for v in vectors)); ymax=max(0,*(int(v[1]) for v in vectors))
    grid=[['.']*(xmax-xmin+1) for _ in range(ymax-ymin+1)]
    for vector,label in zip(vectors,labels): grid[ymax-int(vector[1])][int(vector[0])-xmin]=label[0]
    for row in grid: print(''.join(row))
    print(dict(zip(labels,[tuple(v) for v in vectors])))
narysuj_wektory_2d(vectors,labels)
for name,v in zip(labels,vectors): print(name,v,np.linalg.norm(v))
print('Summary: vectors, sum, difference and L2 norms.')
