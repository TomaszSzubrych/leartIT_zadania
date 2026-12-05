import numpy as np

def f(x): return (x-3)**2+5
def gradient(x): return 2*(x-3)
x=10.0; learning_rate=.1; path=[x]
for _ in range(50): x-=learning_rate*gradient(x); path.append(x)
xs=np.linspace(-3,7,50); ys=f(xs); rows,cols=15,50; grid=[[' ']*cols for _ in range(rows)]
for xv,yv in zip(xs,ys):
    c=int(np.clip(round((xv-xs.min())/(xs.max()-xs.min())*(cols-1)),0,cols-1)); r=int(np.clip(rows-1-round((yv-ys.min())/(ys.max()-ys.min())*(rows-1)),0,rows-1)); grid[r][c]='.'
for xv in path:
    c=int(np.clip(round((xv-xs.min())/(xs.max()-xs.min())*(cols-1)),0,cols-1)); r=int(np.clip(rows-1-round((f(xv)-ys.min())/(ys.max()-ys.min())*(rows-1)),0,rows-1)); grid[r][c]='*'
for row in grid: print(''.join(row))
print('Final x=',x,'f(x)=',f(x),'minimum at 3')
print('Summary: gradient descent moved toward the function minimum.')
