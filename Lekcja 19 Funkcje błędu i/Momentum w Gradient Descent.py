import numpy as np
import matplotlib.pyplot as plt

def gradient(point): return np.array([2*point[0],20*point[1]])
def run(use_momentum):
    point=np.array([4.,4.]); velocity=np.zeros(2); path=[point.copy()]
    for _ in range(1000):
        g=gradient(point)
        if use_momentum:
            velocity=.9*velocity+.1*g; point-=.03*velocity
        else: point-=.03*g
        path.append(point.copy())
        if np.linalg.norm(g)<1e-3: break
    return np.array(path)
fig,ax=plt.subplots(); xx,yy=np.meshgrid(np.linspace(-4,4,100),np.linspace(-4,4,100)); ax.contour(xx,yy,xx**2+10*yy**2,levels=25)
for use_momentum,label in [(False,'GD'),(True,'Momentum')]:
    path=run(use_momentum); ax.plot(path[:,0],path[:,1],label=f'{label} ({len(path)-1} steps)'); print(label,'steps',len(path)-1,'final',path[-1])
ax.legend(); ax.set(title='Gradient descent trajectories',xlabel='x',ylabel='y'); plt.show()
