import numpy as np

rng=np.random.default_rng(42); X=np.linspace(0,10,100); y=2.5*X+4+rng.normal(0,2,100)
design=np.column_stack([np.ones(len(X)),X]); intercept,slope=np.linalg.lstsq(design,y,rcond=None)[0]
prediction=design@np.array([intercept,slope]); mse=np.mean((y-prediction)**2)
print(f'Intercept={intercept:.4f}, slope={slope:.4f}, MSE={mse:.4f}')
print('Reference coefficients: intercept=4, slope=2.5')
print('Summary: analytical least squares estimated the linear-model coefficients.')
