import numpy as np

def make_synthetic_flowers(seed=42):
    rng=np.random.default_rng(seed)
    centers=np.array([[5,3.4,1.5,.2],[5.9,2.8,4.3,1.3],[6.6,3,5.6,2]])
    return np.vstack([rng.normal(c,[.35,.35,.45,.25],(50,4)) for c in centers])

X=make_synthetic_flowers(); mean=X.mean(axis=0); std=X.std(axis=0)
if np.any(std==0): raise ValueError('Zerowe odchylenie cechy.')
X_standardized=(X-mean)/std
X_restored=X_standardized*std+mean
print('Kształt:',X_standardized.shape)
print('Średnie:',X_standardized.mean(axis=0))
print('Odchylenia:',X_standardized.std(axis=0))
print('Maksymalny błąd odtworzenia:',np.abs(X_restored-X).max())
print('Podsumowanie: standaryzacja i jej odwrotność zostały sprawdzone.')
