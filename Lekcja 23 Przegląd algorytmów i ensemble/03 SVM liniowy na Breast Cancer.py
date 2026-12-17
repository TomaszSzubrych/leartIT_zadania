# Zadanie 3: SVM z jądrem liniowym na datasecie Breast Cancer
import sys
sys.stdout.reconfigure(encoding="utf-8")

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report

# Wczytanie danych
cancer = load_breast_cancer()
X = cancer.data
y = cancer.target

# Podział na train i test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Standaryzacja danych
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Trening SVM z jądrem liniowym
svm = SVC(kernel="linear", C=1.0, random_state=42)
svm.fit(X_train_scaled, y_train)

# Predykcja i metryki
y_pred = svm.predict(X_test_scaled)

print(f"Accuracy:  {accuracy_score(y_test, y_pred):.4f}")
print(f"Precision: {precision_score(y_test, y_pred):.4f}")
print(f"Recall:    {recall_score(y_test, y_pred):.4f}")
print(f"F1-score:  {f1_score(y_test, y_pred):.4f}")

print("\nRaport klasyfikacji:")
print(classification_report(y_test, y_pred, target_names=cancer.target_names))

# Informacja o wektorach nośnych
print(f"Liczba wektorów nośnych razem: {sum(svm.n_support_)}")
print(f"Wektory nośne na klasę ({cancer.target_names[0]}, {cancer.target_names[1]}): {svm.n_support_}")
