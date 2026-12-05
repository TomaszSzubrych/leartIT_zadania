import numpy as np
size=64; axis=np.linspace(-1,1,size); xx,yy=np.meshgrid(axis,axis)
image=np.exp(-((xx+.3)**2+(yy-.15)**2)/.08)+.7*np.exp(-((xx-.4)**2+(yy+.35)**2)/.18)
image+=np.random.default_rng(42).normal(0,.04,(size,size)); U,s,Vt=np.linalg.svd(image,full_matrices=False)
for rank in (5,10,20):
    reconstructed=(U[:,:rank]*s[:rank])@Vt[:rank]; ratio=rank*(2*size+1)/(size*size); mse=np.mean((image-reconstructed)**2)
    print('rank',rank,'storage ratio',ratio,'MSE',mse)
reconstructed=(U[:,:10]*s[:10])@Vt[:10]; alphabet=' .:-=+*#%@'; q=np.quantile(reconstructed,np.linspace(0,1,len(alphabet)))
for row in reconstructed[::2,::2]: print(''.join(alphabet[np.clip(np.searchsorted(q,v)-1,0,len(alphabet)-1)] for v in row))
print('Summary: truncated SVD shows storage and reconstruction-error tradeoff.')
