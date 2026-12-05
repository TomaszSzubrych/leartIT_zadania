import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

rng=np.random.default_rng(42); n=1000
df=pd.DataFrame({'Recency':rng.gamma(2,30,n).clip(1,365),'Frequency':rng.poisson(5,n)+1,'Monetary':rng.gamma(2,100,n)})
X=StandardScaler().fit_transform(df); results=[]
for k in range(2,9):
    model=KMeans(n_clusters=k,n_init=10,random_state=42).fit(X); results.append((k,model.inertia_,silhouette_score(X,model.labels_)))
print('k | inertia | silhouette'); [print(*row) for row in results]
best=max(results,key=lambda row:row[2])[0]; labels=KMeans(n_clusters=best,n_init=20,random_state=42).fit_predict(X); df['segment']=labels
print('Segment profiles:\n',df.groupby('segment')[['Recency','Frequency','Monetary']].mean().round(1))
print('Name segments by profile: low recency/high frequency and spend -> Champions; high recency/low activity -> At Risk; others -> Regular.')
