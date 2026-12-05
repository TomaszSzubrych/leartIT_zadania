from sklearn.datasets import load_digits
from sklearn.model_selection import cross_val_score,StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression

d=load_digits(); cv=StratifiedKFold(5,shuffle=True,random_state=42)
models={'Scaler+PCA+LogisticRegression':make_pipeline(StandardScaler(),PCA(n_components=.95),LogisticRegression(max_iter=3000)), 'Scaler+LogisticRegression':make_pipeline(StandardScaler(),LogisticRegression(max_iter=3000))}
for name,model in models.items():
    scores=cross_val_score(model,d.data,d.target,cv=cv); print(name,f'{scores.mean():.4f} +/- {scores.std(ddof=1):.4f}')
