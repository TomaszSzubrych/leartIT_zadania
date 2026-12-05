import numpy as np

rng = np.random.default_rng(42)
weights = rng.standard_normal(20)
rows = []
print("lambda | nonzero L1 | L1 norm | squared L2 norm (Ridge)")
for penalty in (0.01, 0.1, 1.0):
    lasso = np.sign(weights) * np.maximum(np.abs(weights) - penalty, 0)
    ridge = weights / (1 + penalty)
    count = np.count_nonzero(lasso)
    rows.append((penalty, count))
    print(f"{penalty:.2f} | {count:>10} | {np.linalg.norm(lasso, 1):.4f} | {np.linalg.norm(ridge)**2:.4f}")
print("\nNonzero weights after L1:")
for penalty, count in rows:
    print(f"λ={penalty:.2f} | {'█' * count} ({count})")
print("Summary: L1 can set weights to zero; L2 shrinks them gradually.")
