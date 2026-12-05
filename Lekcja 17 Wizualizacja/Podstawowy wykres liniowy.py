import numpy as np
import matplotlib.pyplot as plt

x=np.linspace(-10,10,100); y=x**2
fig,ax=plt.subplots(figsize=(8,5)); ax.plot(x,y,color='steelblue',linewidth=2)
ax.set(title='Funkcja kwadratowa',xlabel='X',ylabel='Y = X squared'); ax.grid(True,alpha=.3)
plt.tight_layout(); plt.show()
print('Summary: plotted 100 samples of y=x^2 over [-10, 10].')
