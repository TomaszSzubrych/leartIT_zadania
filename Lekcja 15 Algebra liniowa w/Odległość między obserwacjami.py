import numpy as np

def make_synthetic_flowers(seed=42):
    rng=np.random.default_rng(seed)
    centers=np.array([[5,3.4,1.5,.2],[5.9,2.8,4.3,1.3],[6.6,3,5.6,2]])
    return np.vstack([rng.normal(c,[.35,.35,.45,.25],(50,4)) for c in centers])

X=make_synthetic_flowers(); difference=X[0]-X[-1]
print('Różnica:',np.round(difference,3))
print('Odległość L2:',np.linalg.norm(difference))
print('Odległość L1:',np.linalg.norm(difference,ord=1))
print('Podsumowanie: obliczono odległości pierwszego i ostatniego kwiatu.')
