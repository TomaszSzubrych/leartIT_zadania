"""Zadanie 19: uproszczony algorytm SMOTE od zera (pure NumPy) i porównanie strategii."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def manual_smote(X_min, k=5, n_synthetic=100, rng=None):
    """Generuje syntetyczne próbki klasy mniejszościowej przez interpolację z k sąsiadami."""
    if rng is None:
        rng = np.random.default_rng(42)
    n_samples = len(X_min)
    k_eff = min(k, n_samples - 1)
    synthetic = []

    # Dla każdej próbki szukamy k najbliższych sąsiadów w klasie mniejszościowej
    neighbors_list = []
    for i in range(n_samples):
        dists = np.linalg.norm(X_min - X_min[i], axis=1)
        nearest = np.argsort(dists)[1 : k_eff + 1]  # pomijamy sam punkt (odległość 0)
        neighbors_list.append(nearest)

    for _ in range(n_synthetic):
        idx = rng.integers(0, n_samples)
        neighbor_idx = rng.choice(neighbors_list[idx])
        alpha = rng.uniform(0.0, 1.0)
        x_new = X_min[idx] + alpha * (X_min[neighbor_idx] - X_min[idx])
        synthetic.append(x_new)

    return np.array(synthetic)


# Syntetyczny zbiór 2D z silnym niezbalansowaniem (99:1)
X, y = make_classification(
    n_samples=1000,
    n_features=2,
    n_informative=2,
    n_redundant=0,
    n_clusters_per_class=1,
    weights=[0.99, 0.01],
    random_state=42,
)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

idx_0 = np.where(y_train == 0)[0]
idx_1 = np.where(y_train == 1)[0]
n_needed = len(idx_0) - len(idx_1)

rng = np.random.default_rng(42)

# Strategia 2: ręczny random oversampling (duplikacja próbek klasy 1)
idx_1_over = rng.choice(idx_1, size=len(idx_0), replace=True)
X_over = np.vstack([X_train_s[idx_0], X_train_s[idx_1_over]])
y_over = np.concatenate([np.zeros(len(idx_0), dtype=int), np.ones(len(idx_0), dtype=int)])

# Strategia 3: ręczny SMOTE
X_syn = manual_smote(X_train_s[idx_1], k=5, n_synthetic=n_needed, rng=rng)
X_smote = np.vstack([X_train_s, X_syn])
y_smote = np.concatenate([y_train, np.ones(len(X_syn), dtype=int)])

datasets = [
    ("Bez oversamplingu", X_train_s, y_train),
    ("Random Oversampling", X_over, y_over),
    ("Ręczny SMOTE", X_smote, y_smote),
]

rows = []
for name, X_tr, y_tr in datasets:
    clf = LogisticRegression(max_iter=1000, random_state=42).fit(X_tr, y_tr)
    y_pred = clf.predict(X_test_s)
    rows.append({
        "Strategia": name,
        "F1": f1_score(y_test, y_pred, zero_division=0),
        "Precision": precision_score(y_test, y_pred, zero_division=0),
        "Recall": recall_score(y_test, y_pred, zero_division=0),
    })

print("=== PORÓWNANIE STRATEGII OVERSAMPLINGU (99:1) ===")
print(pd.DataFrame(rows).to_string(index=False, float_format=lambda v: f"{v:.4f}"))

# Wykres 3-panelowy
fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
for ax, (title, X_tr, y_tr) in zip(axes, datasets):
    ax.scatter(X_tr[y_tr == 0, 0], X_tr[y_tr == 0, 1], alpha=0.3, s=15, label="Klasa 0")
    ax.scatter(X_tr[y_tr == 1, 0], X_tr[y_tr == 1, 1], alpha=0.7, s=25, color="red", label="Klasa 1")
    ax.set_title(title)
    ax.set_xlabel("Cecha 1")
    ax.set_ylabel("Cecha 2")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

plt.tight_layout()
plt.show()

print("\nWnioski:")
print("- Bez oversamplingu model niemal ignoruje klasę mniejszościową (bardzo niski recall/F1).")
print("- Random oversampling tylko kopiuje istniejące punkty klasy 1 (ryzyko przeuczenia w tych samych miejscach).")
print("- SMOTE tworzy nowe punkty między sąsiadami klasy mniejszościowej, co daje gładszą granicę decyzyjną.")
