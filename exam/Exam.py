
import numpy as np
import matplotlib.pyplot as plt


def jacobi(A, b, x0=None, eps=1e-10,
           max_iter=1000, verbose=False):
    """
    Метод Якоби для решения Ax = b.

    Возвращает:
        x — найденное приближение
        journal — журнал итераций
        status — статус выполнения
    """
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)

    if x0 is None:
        x = np.zeros(n)
    else:
        x = np.array(x0, dtype=float)

    diag = np.diag(A)

    if np.any(np.abs(diag) < 1e-15):
        raise ValueError("На диагонали есть нули")

    journal = []
    prev_residual = None

    for k in range(1, max_iter + 1):

        # Итерация Якоби
        x_new = (b - A @ x + diag * x) / diag

        # Невязка и шаг
        residual = np.linalg.norm(A @ x_new - b)
        step = np.linalg.norm(x_new - x)

        journal.append({
            "iter": k,
            "residual": residual,
            "step": step
        })

        if verbose:
            print(f"\nИтерация {k}:")
            print(f"x = {x_new}")
            print(f"Невязка = {residual:.6f}")
            print(f"Шаг = {step:.6f}")

        # Проверка расходимости
        if (prev_residual is not None
                and residual > 1e6 * prev_residual):
            return x_new, journal, "diverged"

        prev_residual = residual

        # Условие остановки
        if step < eps or residual < eps:
            return x_new, journal, "ok"

        x = x_new

    return x, journal, "max_iter"


def plot_convergence(journal):
    """Графики невязки и шага по итерациям."""

    iters = [r["iter"] for r in journal]
    residuals = [r["residual"] for r in journal]
    steps = [r["step"] for r in journal]

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    axes[0].semilogy(
        iters, residuals, "o-",
        color="steelblue", lw=2
    )
    axes[0].set_xlabel("Итерация")
    axes[0].set_ylabel(r"$\|Ax^{(k)}-b\|$")
    axes[0].set_title("Невязка")
    axes[0].set_xticks(iters)
    axes[0].grid(True, alpha=0.3)

    axes[1].semilogy(
        iters, steps, "s-",
        color="crimson", lw=2
    )
    axes[1].set_xlabel("Итерация")
    axes[1].set_ylabel(r"$\|x^{(k)}-x^{(k-1)}\|$")
    axes[1].set_title("Шаг")
    axes[1].set_xticks(iters)
    axes[1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()


# Исходные данные задачи
A = np.array([
    [4, -1, 1],
    [-1, 4, -1],
    [1, -1, 4]
], dtype=float)

b = np.array([7, 1, 3], dtype=float)

x0 = np.array([0, 0, 0], dtype=float)

# Точное решение
x_exact = np.linalg.solve(A, b)

print("Матрица A:")
print(A)

print("\nНачальное приближение:", x0)

# Проверка диагонального преобладания
print("\nПроверка диагонального преобладания:")

for i in range(len(A)):
    diag = abs(A[i, i])
    off = np.sum(np.abs(A[i])) - diag

    print(
        f"Строка {i + 1}: "
        f"{diag:.1f} > {off:.1f} — "
        f"{'OK' if diag > off else 'ПЛОХО'}"
    )

# Коэффициент сжатия
diag = np.abs(np.diag(A))
off = np.sum(np.abs(A), axis=1) - diag
q = np.max(off / diag)

print(f"\nКоэффициент сжатия q = {q}")

if q < 1:
    print("Метод Якоби сходится")

# Выполнение двух итераций
x, journal, status = jacobi(
    A, b,
    x0=x0,
    eps=1e-10,
    max_iter=2,
    verbose=True
)

# Вычисление невязки и погрешности
r = A @ x - b
error = np.linalg.norm(x - x_exact)

print("\nИТОГОВЫЕ РЕЗУЛЬТАТЫ")
print(f"Статус: {status}")
print(f"Итераций: {len(journal)}")
print(f"Решение: {np.round(x, 6)}")
print(f"Точное: {np.round(x_exact, 6)}")
print(f"Вектор невязки: {r}")
print(f"Норма невязки: {np.linalg.norm(r):.6f}")
print(f"Погрешность: {error:.6f}")

# Сравнение с точным решением
print(f"Совпадает: {np.allclose(x, x_exact, atol=1e-8)}")

# Построение графиков
plot_convergence(journal)
