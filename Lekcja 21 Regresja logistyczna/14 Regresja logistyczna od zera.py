"""Zadanie 14: regresja logistyczna od zera (pure NumPy) + porównanie ze sklearn."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def make_synthetic_medical(n_samples=500, n_features=30, random_state=42):
    """Syntetyczny zbiór medyczny 500x30 do klasyfikacji binarnej."""
    rng = np.random.default_rng(random_state)
    X = rng.normal(0, 1, size=(n_samples, n_features))
    true_w = np.zeros(n_features)
    true_w[:6] = [1.5, -1.2, 1.0, -0.9, 0.8, -0.7]
    logits = X @ true_w + rng.normal(0, 0.5, size=n_samples)
    y = (logits > 0).astype(int)
    return X, y


def sigmoid(z):
    z = np.clip(z, -500, 500)
    return 1.0 / (1.0 + np.exp(-z))


def sigmoid_derivative(z):
    s = sigmoid(z)
    return s * (1.0 - s)


def log_loss(y_true, y_pred_proba):
    eps = 1e-15
    p = np.clip(y_pred_proba, eps, 1 - eps)
    return -np.mean(y_true * np.log(p) + (1 - y_true) * np.log(1 - p))


# Wyprowadzenie gradientu Log Loss względem wag w:
# L(w) = -1/n * sum[ y * log(s) + (1-y) * log(1-s) ], gdzie s = sigmoid(X @ w)
# dL/ds = -(y/s - (1-y)/(1-s)) = (s - y) / (s * (1 - s))
# ds/dz = s * (1 - s)   (pochodna sigmoidy!)
# Z reguły łańcuchowej: dL/dz = dL/ds * ds/dz = (s - y)
# Ponieważ z = X @ w, otrzymujemy: grad_w = (1/n) * X.T @ (sigmoid(X @ w) - y)

X, y = make_synthetic_medical(n_samples=500, n_features=30, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Standaryzacja cech przed treningiem
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

# Dodajemy kolumnę jedynek dla wyrazu wolnego (bias)
X_train_b = np.column_stack([np.ones(len(X_train_s)), X_train_s])
X_test_b = np.column_stack([np.ones(len(X_test_s)), X_test_s])

# Batch Gradient Descent: 500 iteracji, lr = 0.01
lr = 0.01
n_iters = 500
w = np.zeros(X_train_b.shape[1])
losses = []

for _ in range(n_iters):
    z = X_train_b @ w
    p = sigmoid(z)
    losses.append(log_loss(y_train, p))
    grad = (1.0 / len(y_train)) * (X_train_b.T @ (p - y_train))
    w -= lr * grad

# Predykcja własnego modelu
custom_proba = sigmoid(X_test_b @ w)
custom_pred = (custom_proba >= 0.5).astype(int)
custom_acc = accuracy_score(y_test, custom_pred)

# Model sklearn dla porównania (z lekką regularyzacją dopasowaną do skali kroków GD)
sk_model = LogisticRegression(max_iter=1000, random_state=42)
sk_model.fit(X_train_s, y_train)
sk_acc = accuracy_score(y_test, sk_model.predict(X_test_s))

print(f"Log Loss po 1 iteracji:   {losses[0]:.4f}")
print(f"Log Loss po {n_iters} iteracjach: {losses[-1]:.4f}")
print(f"Accuracy (własny GD):     {custom_acc:.4f}")
print(f"Accuracy (sklearn):       {sk_acc:.4f}")
print(f"Różnica accuracy:         {abs(custom_acc - sk_acc):.4f}")

# Tabela porównania pierwszych 10 wag (po unormowaniu skali oraz surowych)
df_w = pd.DataFrame({
    "cecha": [f"x{i}" for i in range(10)],
    "w_custom": w[1:11],
    "w_sklearn": sk_model.coef_[0][:10],
    "roznica": np.abs(w[1:11] - sk_model.coef_[0][:10]),
})
print("\nPorównanie pierwszych 10 wag:")
print(df_w.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

# Wykres Log Loss vs iteracja
plt.figure(figsize=(8, 4.5))
plt.plot(range(1, n_iters + 1), losses, color="blue", linewidth=2)
plt.xlabel("Iteracja")
plt.ylabel("Log Loss")
plt.title("Spadek funkcji kosztu (Log Loss) w trakcie Gradient Descent")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
