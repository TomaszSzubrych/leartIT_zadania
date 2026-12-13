"""Zadanie 1: porównanie train vs test accuracy dla regresji logistycznej przy różnych wartościach C."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42, stratify=iris.target
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

c_values = [0.001, 0.01, 0.1, 1, 10, 100]
train_accs = []
test_accs = []

print(f"{'C':>8} | {'Train Acc':>10} | {'Test Acc':>10}")
print("-" * 34)
for c in c_values:
    model = LogisticRegression(C=c, max_iter=1000, random_state=42)
    model.fit(X_train_s, y_train)
    tr_acc = accuracy_score(y_train, model.predict(X_train_s))
    te_acc = accuracy_score(y_test, model.predict(X_test_s))
    train_accs.append(tr_acc)
    test_accs.append(te_acc)
    print(f"{c:>8} | {tr_acc:>10.4f} | {te_acc:>10.4f}")

plt.figure(figsize=(8, 4.5))
plt.semilogx(c_values, train_accs, "b-o", label="Train accuracy")
plt.semilogx(c_values, test_accs, "r-s", label="Test accuracy")
plt.xlabel("Parametr C (odwrotność siły regularyzacji, skala log)")
plt.ylabel("Accuracy")
plt.title("Train vs Test Accuracy w zależności od C (Iris)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

print("\nWniosek: bardzo małe C (silna regularyzacja) powoduje underfitting, natomiast duże C")
print("pozwala modelowi mocniej dopasować się do danych treningowych (ryzyko overfittingu).")
