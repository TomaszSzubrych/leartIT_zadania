import numpy as np
import matplotlib.pyplot as plt

rng=np.random.default_rng(42); y_true=rng.integers(0,10,500); y_pred=y_true.copy(); mask=rng.random(500)<.1
y_pred[mask]=(y_pred[mask]+rng.choice([-1,1,-1,2],size=mask.sum()))%10
cm=np.zeros((10,10),int); np.add.at(cm,(y_true,y_pred),1); normalized=cm/np.maximum(cm.sum(axis=1,keepdims=True),1)
f1=[]
for cls in range(10):
    tp=cm[cls,cls]; fp=cm[:,cls].sum()-tp; fn=cm[cls,:].sum()-tp; f1.append(2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0)
fig,axes=plt.subplots(2,2,figsize=(14,11)); im=axes[0,0].imshow(cm,cmap='Blues'); axes[0,0].set_title('Confusion counts'); fig.colorbar(im,ax=axes[0,0])
im=axes[0,1].imshow(normalized,vmin=0,vmax=1,cmap='Blues'); axes[0,1].set_title('Row-normalized confusion'); fig.colorbar(im,ax=axes[0,1])
axes[1,0].bar(range(10),f1); axes[1,0].set(title='Per-class F1',xlabel='Digit',ylabel='F1',xticks=range(10))
errors=np.flatnonzero(y_true!=y_pred)[:9];
for ax,index in zip(axes[1,1].figure.add_gridspec(3,3).subplots().flat,errors):
    ax.imshow(rng.random((8,8)),cmap='gray'); ax.set_title(f'True {y_true[index]}, pred {y_pred[index]}'); ax.axis('off')
axes[1,1].axis('off'); fig.tight_layout(); plt.show()
