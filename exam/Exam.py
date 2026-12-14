import numpy as np

A = np.array([[4, -1, 1], [-1, 4, -1], [1, -1, 4]])

b = np.array([7, 1, 3])
x_exact = np.linalg.solve(A, b)

for i in range(3):
    diag = abs(A[i, i])
    other = np.sum(np.abs(A[i])) - diag
    print(f"строка {i+1}: |a_ii| = {diag} > сумма остальных = {other} -> {diag > other}")
print()

x = np.zeros(3)
n = len(b)
print(" k  |       x       |       y       |       z       | ||x+k - x*||")
print(f" 0 | {x[0]:>11.6f} | {x[0]:>11.6f} | {x[0]:>11.6f} | {np.linalg.norm(x - x_exact):.6f}")
for k in range(1, 3):
    x_new = np.xeros(n)
    for i in range(n):
        s = sum(A[i, j] * x[j] for j in range(n) if j != i)
        x_new[i] =(b[i] - s) / A[i, i]
        x = x_new
        print(f"{k:>2} | {x[0]:>11.6f} | {x[0]:>11.6f} | {x[0]:>11.6f} | {np.linalg.norm(x - x_exact):.6f}")

r = b-A@x
print("\nневязка после 2-й итерации r =", r, " ||r|| =", round(np.linalg.norm(r), 6))
print("точное решение x* =", x_exact)
print(" ошибка ||x2 - x*|| =", round(np.linalg.norm(x - x_exact), 6))