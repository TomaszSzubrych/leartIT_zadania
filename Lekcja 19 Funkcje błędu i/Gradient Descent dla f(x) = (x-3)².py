import numpy as np
import matplotlib.pyplot as plt

def f(x): return (x-3)**2
def gradient(x): return 2*(x-3)
x=10.; rate=.1; path=[x]
for _ in range(50): x-=rate*gradient(x); path.append(x)
grid=np.linspace(-1,11,300); plt.plot(grid,f(grid),label='f(x)'); plt.plot(path,[f(v) for v in path],'ro-',markersize=3,label='GD path'); plt.xlabel('x'); plt.ylabel('f(x)'); plt.legend(); plt.grid(alpha=.2); plt.show()
print(f'Final x={x:.8f} (minimum x=3)')
