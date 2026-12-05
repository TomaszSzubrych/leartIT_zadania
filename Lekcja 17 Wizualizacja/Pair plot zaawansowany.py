import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def make_synthetic_wine(n_samples=1600,seed=42):
    rng=np.random.default_rng(seed); alcohol=rng.normal(10.4,1.1,n_samples).clip(8.4,14.9); volatile=rng.gamma(2,.25,n_samples).clip(.1,1.6)
    sulphates=rng.gamma(5,.13,n_samples).clip(.33,2); citric=rng.uniform(0,.75,n_samples); sugar=rng.gamma(2,1.2,n_samples).clip(.9,15)
    chlorides=rng.gamma(3,.03,n_samples).clip(.012,.61); free=rng.gamma(3,5,n_samples).clip(1,72); total=free*rng.uniform(2,4.5,n_samples)
    density=rng.normal(.9967,.0019,n_samples); ph=rng.normal(3.31,.154,n_samples).clip(2.74,4.01); fixed=rng.gamma(7,1.2,n_samples).clip(4.6,15.9)
    q=np.round(np.clip(5+.32*(alcohol-10.4)-1.15*(volatile-.5)+.57*(sulphates-.65)+.05*(citric-.3)+rng.normal(0,.5,n_samples),3,8)).astype(int)
    return pd.DataFrame({'fixed acidity':fixed,'volatile acidity':volatile,'citric acid':citric,'residual sugar':sugar,'chlorides':chlorides,'free sulfur dioxide':free,'total sulfur dioxide':total,'density':density,'pH':ph,'sulphates':sulphates,'alcohol':alcohol,'quality':q})
wine=make_synthetic_wine(); wine['quality_cat']=pd.cut(wine.quality,bins=[2,5,6,8],labels=['low','medium','high'])
features=wine.corr(numeric_only=True)['quality'].abs().nlargest(6).index.drop('quality').tolist()[:5]
data=wine[features+['quality_cat']].dropna(); grid=sns.PairGrid(data,vars=features,hue='quality_cat',diag_sharey=False)
grid.map_diag(sns.kdeplot,fill=True,common_norm=False); grid.map_upper(sns.regplot,scatter_kws={'s':8,'alpha':.3},line_kws={'color':'black'})
def density_contour(x,y,**kwargs): sns.kdeplot(x=x,y=y,fill=True,levels=10,thresh=.05,**kwargs)
grid.map_lower(density_contour); grid.add_legend(); grid.fig.suptitle('Wine quality: advanced pair plot',y=1.02); plt.show()
