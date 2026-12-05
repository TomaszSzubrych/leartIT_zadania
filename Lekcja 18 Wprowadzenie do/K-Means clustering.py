import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans

X,_=make_blobs(n_samples=300,centers=3,random_state=42,cluster_std=1.2); ks=range(1,9); inertias=[]
for k in ks: inertias.append(KMeans(n_clusters=k,n_init=10,random_state=42).fit(X).inertia_)
plt.plot(list(ks),inertias,'o-'); plt.xlabel('k'); plt.ylabel('Inertia'); plt.title('Elbow method'); plt.grid(alpha=.3); plt.show()
model=KMeans(n_clusters=3,n_init=10,random_state=42).fit(X); plt.scatter(X[:,0],X[:,1],c=model.labels_,s=18); plt.scatter(*model.cluster_centers_.T,marker='X',s=180,c='red'); plt.title('KMeans clusters and centroids'); plt.show()
