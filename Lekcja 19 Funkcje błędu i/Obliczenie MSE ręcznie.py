import numpy as np
from sklearn.metrics import mean_squared_error,mean_absolute_error

y_true=np.array([10,20,30,40,50]); y_pred=np.array([12,18,33,37,52]); error=y_true-y_pred
mse=float(np.mean(error**2)); mae=float(np.mean(np.abs(error)))
print('Manual MSE',mse,'manual MAE',mae)
print('sklearn MSE',mean_squared_error(y_true,y_pred),'sklearn MAE',mean_absolute_error(y_true,y_pred))
