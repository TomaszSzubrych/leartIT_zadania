import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
dot = np.dot(a, b)
cos_theta = np.clip(dot / (np.linalg.norm(a) * np.linalg.norm(b)), -1, 1)
angle = np.degrees(np.arccos(cos_theta))
print(f"Iloczyn skalarny: {dot}")
print(f"Kąt między wektorami: {angle:.2f}°")
print("Podsumowanie: kąt obliczono ze wzoru na cosinus kąta między wektorami.")
