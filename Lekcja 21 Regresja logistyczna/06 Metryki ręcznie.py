"""Zadanie 6: Accuracy, Precision, Recall i F1 ręcznie z Confusion Matrix i porównanie ze sklearn.

Uwaga: model z zadania 2 (Iris 0 vs 1) daje macierz bez błędów, w której wszystkie metryki = 1.
Dla ciekawszej weryfikacji wzorów liczymy je dodatkowo na Breast Cancer, gdzie FP i FN > 0.
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
from sklearn.datasets import load_breast_cancer, load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def manual_metrics(cm):
    """Metryki ze wzorów na podstawie macierzy 2×2 [[TN, FP], [FN, TP]]."""
    tn, fp, fn, tp = (int(v) for v in cm.ravel())
    accuracy = (tp + tn) / (tp + tn + fp + fn)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return (tn, fp, fn, tp), {"Accuracy": accuracy, "Precision": precision, "Recall": recall, "F1": f1}


def evaluate(name, X, y):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    scaler = StandardScaler()
    model = LogisticRegression(max_iter=1000, random_state=42).fit(scaler.fit_transform(X_train), y_train)
    y_pred = model.predict(scaler.transform(X_test))
    (tn, fp, fn, tp), manual = manual_metrics(confusion_matrix(y_test, y_pred))
    sk = {"Accuracy": accuracy_score(y_test, y_pred), "Precision": precision_score(y_test, y_pred),
          "Recall": recall_score(y_test, y_pred), "F1": f1_score(y_test, y_pred)}
    print(f"\n=== {name} ===  TN={tn}, FP={fp}, FN={fn}, TP={tp}")
    print(f"{'Metryka':<10} | {'ręcznie':>8} | {'sklearn':>8} | zgodne")
    for metric in manual:
        same = abs(manual[metric] - sk[metric]) < 1e-12
        print(f"{metric:<10} | {manual[metric]:>8.4f} | {sk[metric]:>8.4f} | {'✔' if same else '✘'}")
        assert same


iris = load_iris(); mask = iris.target < 2
evaluate("Iris 0 vs 1 (model z zadania 2)", iris.data[mask], iris.target[mask])
cancer = load_breast_cancer()
evaluate("Breast Cancer (kontrola na danych z błędami)", cancer.data, cancer.target)
print("\nWniosek: wzory ręczne dają wyniki identyczne ze sklearn.metrics.")
