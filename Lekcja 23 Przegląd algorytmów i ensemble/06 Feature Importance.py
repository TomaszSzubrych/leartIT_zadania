# Zadanie 6: Porównanie Feature Importance (Decision Tree vs Random Forest) na Breast Cancer
import sys
sys.stdout.reconfigure(encoding="utf-8")

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

# Wczytanie danych
cancer = load_breast_cancer()
feature_names = cancer.feature_names
X_train, X_test, y_train, y_test = train_test_split(
    cancer.data, cancer.target, test_size=0.2, random_state=42, stratify=cancer.target
)

# Trening obu modeli
dt = DecisionTreeClassifier(random_state=42)
dt.fit(X_train, y_train)

rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)

# Top 10 cech dla Decision Tree
dt_imp = dt.feature_importances_
dt_top10 = np.argsort(dt_imp)[-10:]

# Top 10 cech dla Random Forest
rf_imp = rf.feature_importances_
rf_top10 = np.argsort(rf_imp)[-10:]

# Podwójny wykres barh obok siebie
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

ax1.barh([feature_names[i] for i in dt_top10], dt_imp[dt_top10], color="steelblue")
ax1.set_title("Top 10 cech — Decision Tree")
ax1.set_xlabel("Ważność")
ax1.grid(axis="x", alpha=0.3)

ax2.barh([feature_names[i] for i in rf_top10], rf_imp[rf_top10], color="seagreen")
ax2.set_title("Top 10 cech — Random Forest")
ax2.set_xlabel("Ważność")
ax2.grid(axis="x", alpha=0.3)

plt.tight_layout()
plt.show()

print("Różnice między Decision Tree a Random Forest:")
print("- Pojedyncze drzewo skupia prawie całą ważność na 1-2 cechach (wiele cech ma 0).")
print("- Random Forest uśrednia wyniki ze 100 drzew, więc ważność jest rozłożona równomierniej i stabilniej.")
