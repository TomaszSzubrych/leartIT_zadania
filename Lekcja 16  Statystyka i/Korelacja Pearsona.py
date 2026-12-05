import math
import numpy as np

def flowers(seed=42):
    rng=np.random.default_rng(seed); centers=np.array([[5,3.4,1.5,.2],[5.9,2.8,4.3,1.3],[6.6,3,5.6,2]])
    return np.vstack([rng.normal(c,[.35,.35,.45,.25],(50,4)) for c in centers])
def pearson_corr(x,y): return np.corrcoef(x,y)[0,1]
def ascii_scatter(x,y,rows=20,cols=60):
    grid=[[' ']*cols for _ in range(rows)]; slope,intercept=np.polyfit(x,y,1)
    for a,b in zip(x,y):
        c=np.clip(int((a-x.min())/(x.max()-x.min())*(cols-1)),0,cols-1); r=rows-1-np.clip(int((b-y.min())/(y.max()-y.min())*(rows-1)),0,rows-1); grid[r][c]='.'
    for c in range(cols):
        xv=x.min()+c/(cols-1)*(x.max()-x.min()); yv=slope*xv+intercept
        r=rows-1-np.clip(int((yv-y.min())/(y.max()-y.min())*(rows-1)),0,rows-1)
        if grid[r][c]==' ': grid[r][c]='-'
    for row in grid: print(''.join(row))
X=flowers(); x,y=X[:,2],X[:,3]; r=pearson_corr(x,y); t=r*math.sqrt((len(x)-2)/(1-r*r)); p_approx=math.erfc(abs(t)/math.sqrt(2))
ascii_scatter(x,y); print(f'Pearson r={r:.4f}; approximate p={p_approx:.4g}; strong positive relationship={r>.7}')
