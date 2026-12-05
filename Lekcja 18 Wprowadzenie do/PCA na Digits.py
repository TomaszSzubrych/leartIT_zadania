import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

d=load_digits(); model=make_pipeline(StandardScaler(),PCA(n_components=2,random_state=42)); Z=model.fit_transform(d.data)
plt.scatter(Z[:,0],Z[:,1],c=d.target,cmap='tab10',s=10,alpha=.7); plt.colorbar(label='Digit'); plt.xlabel('PC1'); plt.ylabel('PC2'); plt.title('Digits PCA (2 components)'); plt.show()
pca=model.named_steps['pca']; print('Explained variance by two PCs:',pca.explained_variance_ratio_.sum())
