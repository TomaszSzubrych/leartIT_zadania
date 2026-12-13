"""Zadanie 12: interpretacja współczynników regresji logistycznej na datasecie Titanic."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler

# Wczytanie danych Titanic
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

# Preprocessing: uzupełnienie braków Age i Embarked
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

# Kodowanie Sex i Embarked
df["Sex_encoded"] = LabelEncoder().fit_transform(df["Sex"])  # female=0, male=1
embarked_dummies = pd.get_dummies(df["Embarked"], prefix="Embarked", dtype=int)
df = pd.concat([df, embarked_dummies], axis=1)

features = [
    "Pclass", "Sex_encoded", "Age", "SibSp", "Parch", "Fare",
    "Embarked_C", "Embarked_Q", "Embarked_S",
]
X = df[features].values
y = df["Survived"].values

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

model = LogisticRegression(max_iter=1000, random_state=42)
model.fit(X_train_s, y_train)
y_pred = model.predict(X_test_s)

print(f"Accuracy na zbiorze testowym: {accuracy_score(y_test, y_pred):.4f}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=["Nie przeżył", "Przeżył"]))

# Tabela współczynników posortowana wg |współczynnik|
coef_df = pd.DataFrame({
    "Cecha": features,
    "Współczynnik": model.coef_[0],
})
coef_df["Wpływ"] = coef_df["Współczynnik"].apply(lambda w: "Zwiększa szanse" if w > 0 else "Zmniejsza szanse")
coef_df = coef_df.sort_values("Współczynnik", key=abs, ascending=False)

print("=== WSPÓŁCZYNNIKI MODELU (posortowane od najważniejszych) ===")
print(coef_df.to_string(index=False))

# Wykres słupkowy współczynników
plt.figure(figsize=(9, 5))
colors = ["green" if w > 0 else "red" for w in coef_df["Współczynnik"]]
plt.barh(coef_df["Cecha"], coef_df["Współczynnik"], color=colors, alpha=0.8)
plt.axvline(0, color="black", linewidth=0.8)
plt.xlabel("Wartość współczynnika (dane standaryzowane)")
plt.title("Wpływ cech na prawdopodobieństwo przeżycia na Titanicu")
plt.gca().invert_yaxis()
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()
plt.show()

print("\nInterpretacja:")
print("- Sex_encoded (duży ujemny): mężczyźni (1) mieli znacznie mniejsze szanse przeżycia niż kobiety (0).")
print("- Pclass (ujemny): wyższy numer klasy (np. 3 klasa) oznaczał mniejsze szanse przeżycia.")
print("- Age (ujemny): młodsi pasażerowie i dzieci mieli większe szanse na ratunek.")
print("- Fare (dodatni): droższy bilet wiązał się z wyższymi szansami przeżycia.")
print("- SibSp (ujemny): większa liczba rodzeństwa/małżonków na pokładzie lekko obniżała szanse.")
