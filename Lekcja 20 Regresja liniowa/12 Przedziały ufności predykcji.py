"""Zadanie 12: 95% przedziały predykcji z klasycznego OLS na próbce 1000 wierszy."""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from lesson20_common import california_data, normal_ppf

X, y = california_data()
rng = np.random.default_rng(42)
idx = rng.choice(len(y), size=1000, replace=False)
X, y = X.iloc[idx], y.iloc[idx]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)
pred = model.predict(X_test)
resid = y_train.to_numpy() - model.predict(X_train)
n, p = X_train.shape
design = np.column_stack([np.ones(n), X_train.to_numpy()])
sigma2 = np.sum(resid**2)/(n-p-1)
cov_beta = sigma2 * np.linalg.pinv(design.T @ design)
test_design = np.column_stack([np.ones(len(X_test)), X_test.to_numpy()])
se_mean = np.sqrt(np.einsum("ij,jk,ik->i", test_design, cov_beta, test_design))
# Prediction interval includes uncertainty of a future observation (residual variance).
se_pred = np.sqrt(se_mean**2 + sigma2)
z = normal_ppf(.975)
lower, upper = pred-z*se_pred, pred+z*se_pred
coverage = np.mean((y_test.to_numpy() >= lower) & (y_test.to_numpy() <= upper))*100
print(f"Pokrycie 95% przedziałów predykcji: {coverage:.1f}% ({len(y_test)} obserwacji).")
order = np.argsort(pred)
plt.figure(figsize=(10, 5)); plt.scatter(pred, y_test, s=18, alpha=.7, label="wartości rzeczywiste")
plt.plot(pred[order], pred[order], color="black", label="predykcja")
plt.fill_between(pred[order], lower[order], upper[order], color="steelblue", alpha=.2, label="95% przedział predykcji")
plt.xlabel("predykcja"); plt.ylabel("wartość rzeczywista"); plt.legend(); plt.tight_layout(); plt.show()
