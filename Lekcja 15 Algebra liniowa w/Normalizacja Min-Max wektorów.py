import numpy as np

def make_synthetic_flowers(seed=42):
    rng=np.random.default_rng(seed)
    centers=np.array([[5,3.4,1.5,.2],[5.9,2.8,4.3,1.3],[6.6,3,5.6,2]])
    stds=np.array([.35,.35,.45,.25])
    X=np.vstack([rng.normal(c,stds,(50,4)) for c in centers])
    y=np.repeat(np.arange(3),50)
    return X,y,['sepal_length','sepal_width','petal_length','petal_width'],['A','B','C']

X,y,feature_names,target_names=make_synthetic_flowers()
x=X[:,2]; low,high=x.min(),x.max()
if high==low: raise ValueError('Cecha stała nie może być normalizowana.')
normalized=(x-low)/(high-low)
print('Pierwsze 10 przed:',np.round(x[:10],3))
print('Pierwsze 10 po:   ',np.round(normalized[:10],3))
print('Min/max po normalizacji:',normalized.min(),normalized.max())
print('Podsumowanie: petal_length przeskalowano do [0, 1].')
