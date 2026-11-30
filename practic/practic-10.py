import numpy as np

A = np.array([
    [1., 2., 3., 4.],
    [2., 3., 4., 1.],
    [3., 4., 1., 2.],
    [4., 1., 2., 3.],
])
b = np.array([30., 25., 24., 27.])

def print_aug(A, b, title=""):
    if title:
        print(f"\n{title}")
    n = len(A)
    for i in range(n):
        row = "  ".join(f"{A[i][j]:9.4f}" for j in range(n))
        print(f"[ {row} | {b[i]:9.4f} ]")

def gauss(A, b, pivot=True, verbose=True, eps=1e-12):
    A = [r[:] for r in A]
    b = b[:]
    n = len(A)
    swaps = 0
    if verbose:
        print_aug(A, b, "Исходная [A | b]")
    for k in range(n):
        if pivot:
            p = max(range(k, n), key=lambda i: abs(A[i][k]))
            if abs(A[p][k]) < eps:
                raise ValueError("Матрица вырождена")
            if p != k:
                A[k], A[p] = A[p], A[k]
                b[k], b[p] = b[p], b[k]
                swaps += 1
                if verbose:
                    print(f"\nШаг {k+1}: меняем строки {k+1} и {p+1}")
                    print_aug(A, b)
        else:
            if abs(A[k][k]) < eps:
                raise ValueError(f"Нулевой ведущий a[{k}][{k}] — нужен pivoting")
        for i in range(k + 1, n):
            f = A[i][k] / A[k][k]
            if abs(f) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= f * A[k][j]
            b[i] -= f * b[k]
            if verbose:
                print(f"\nШаг {k+1}: R{i+1} = R{i+1} − ({f:.4f}) · R{k+1}")
                print_aug(A, b)
    x = [0.0] * n
    if verbose:
        print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose:
            print(f"x{i+1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")
    return np.array(x), swaps

print("=" * 65)
print("1. РАСШИРЕННАЯ МАТРИЦА [A | b]")
print("=" * 65)
print_aug(A, b)

print("\n" + "=" * 65)
print("2. ПРОВЕРКА НЕВЫРОЖДЕННОСТИ")
print("=" * 65)
print(f"det A      = {np.linalg.det(A):.6f}")
print(f"rank A     = {np.linalg.matrix_rank(A)}")
print(f"rank [A|b] = {np.linalg.matrix_rank(np.column_stack([A, b]))}")
print(f"cond A     = {np.linalg.cond(A):.6f}")
print("→ det≠0, rank=4=n → невырождена, единственное решение")

print("\n" + "=" * 65)
print("3. МЕТОД ГАУССА БЕЗ ВЫБОРА ВЕДУЩЕГО ЭЛЕМЕНТА")
print("=" * 65)
x_nopivot, _ = gauss(A, b, pivot=False)
print("\nРешение (без pivoting):", np.round(x_nopivot, 6))

print("\n" + "=" * 65)
print("4. МЕТОД ГАУССА С ВЫБОРОМ ВЕДУЩЕГО ЭЛЕМЕНТА")
print("=" * 65)
x_pivot, swaps = gauss(A, b, pivot=True)
print("\nРешение (с pivoting):", np.round(x_pivot, 6))
print(f"Перестановок строк: {swaps}")

print("\n" + "=" * 65)
print("5. СРАВНЕНИЕ С numpy.linalg.solve")
print("=" * 65)
x_np = np.linalg.solve(A, b)
print("numpy.linalg.solve:", np.round(x_np, 6))
print("без pivoting совпадает:", np.allclose(x_nopivot, x_np))
print("с pivoting  совпадает:", np.allclose(x_pivot, x_np))

print("\n" + "=" * 65)
print("6. ПРОВЕРКА ПОДСТАНОВКОЙ")
print("=" * 65)
for i in range(4):
    lhs = sum(A[i][j] * x_pivot[j] for j in range(4))
    print(f"Уравнение {i+1}: {lhs:.6f} == {b[i]:.6f} -> {np.isclose(lhs, b[i])}")
print(f"\nНевязка ||Ax−b|| = {np.linalg.norm(A @ x_pivot-b):.2e}")