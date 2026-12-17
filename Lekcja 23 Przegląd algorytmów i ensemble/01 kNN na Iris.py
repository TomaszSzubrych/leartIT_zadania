# Zadanie 1: kNN na datasecie Iris (k=3)
import sys
sys.stdout.reconfigure(encoding="utf-8")

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, classification_report, confusion_matrix

# Wczytanie danych
iris = load_iris()
X = iris.data
y = iris.target

# Podział 80/20 ze stratyfikacją
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Standaryzacja (ważna dla kNN, bo liczy odległości)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Trening modelu kNN z k=3
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train_scaled, y_train)

# Predykcja
y_pred = knn.predict(X_test_scaled)

# Metryki
print(f"Accuracy:  {accuracy_score(y_test, y_pred):.4f}")
print(f"Precision: {precision_score(y_test, y_pred, average='macro'):.4f}")
print(f"Recall:    {recall_score(y_test, y_pred, average='macro'):.4f}")

print("\nRaport klasyfikacji:")
print(classification_report(y_test, y_pred, target_names=iris.target_names))

print("Macierz pomyłek (Confusion Matrix):")
print(confusion_matrix(y_test, y_pred))
