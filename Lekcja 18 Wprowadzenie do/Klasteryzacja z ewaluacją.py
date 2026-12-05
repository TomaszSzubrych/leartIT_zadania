import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score,adjusted_rand_score
from sklearn.preprocessing import StandardScaler

d=load_iris(); X=StandardScaler().fit_transform(d.data)
for k in (2,3,4,5):
    labels=KMeans(n_clusters=k,n_init=20,random_state=42).fit_predict(X)
    print(f'k={k}: silhouette={silhouette_score(X,labels):.3f}, adjusted_rand={adjusted_rand_score(d.target,labels):.3f}')
