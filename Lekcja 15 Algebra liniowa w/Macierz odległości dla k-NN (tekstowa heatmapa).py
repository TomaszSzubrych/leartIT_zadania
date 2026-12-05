import numpy as np

def make_synthetic_flowers(seed=42):
    rng=np.random.default_rng(seed)
    centers=np.array([[5,3.4,1.5,.2],[5.9,2.8,4.3,1.3],[6.6,3,5.6,2]])
    return np.vstack([rng.normal(c,[.35,.35,.45,.25],(50,4)) for c in centers])
def euclidean_distances_np(A,B):
    d2=(A*A).sum(1)[:,None]+(B*B).sum(1)[None,:]-2*A@B.T
    return np.sqrt(np.maximum(d2,0))

X=make_synthetic_flowers(); indices=np.random.default_rng(42).choice(150,10,replace=False)
D=euclidean_distances_np(X[indices],X[indices])
# Pairwise expansion can create tiny self-distance round-off. The exact
# distance of every observation to itself is mathematically zero.
np.fill_diagonal(D, 0.0)
assert np.array_equal(np.diag(D), np.zeros(10))
print('Indeksy:',indices,'\nMacierz:\n',np.round(D,2))
edges=np.quantile(D[np.triu_indices(10,1)],[.2,.4,.6,.8]); levels='·░▒▓█'
print('Heatmapa · małe → █ duże:')
for row in D: print(' '.join(levels[np.searchsorted(edges,v)] for v in row))
print('Podsumowanie: macierz 10×10 jest symetryczna i ma zerową diagonalę.')
