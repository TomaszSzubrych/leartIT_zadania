import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error

def huber(residual,delta):
    absolute=np.abs(residual); return np.where(absolute<=delta,.5*residual**2,delta*(absolute-.5*delta))
def huber_gradient(residual,delta): return np.clip(residual,-delta,delta)
rng=np.random.default_rng(42); y=rng.normal(0,1,200); y[-8:]+=rng.choice([-1,1],8)*12; prediction=np.median(y)
residual=y-prediction
for delta in (.5,1.,2.): print('delta',delta,'mean Huber',huber(residual,delta).mean(),'gradient norm',np.linalg.norm(huber_gradient(residual,delta)))
print('MSE',mean_squared_error(y,np.full_like(y,prediction)),'Huber delta=1',huber(residual,1).mean())
r=np.linspace(-10,10,400); plt.plot(r,.5*r**2,label='Squared loss'); plt.plot(r,huber(r,1),label='Huber delta=1'); plt.xlabel('Residual'); plt.ylabel('Loss'); plt.legend(); plt.grid(alpha=.2); plt.show()
