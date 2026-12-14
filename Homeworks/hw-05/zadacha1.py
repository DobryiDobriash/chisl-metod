def f(x):
    return x**3 - 2*x - 5

def bisect(f, a, b, eps=1e-6, max_iter=100):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError ("Смена знака отсутствует на отрезке")

    journal = []

    for r in range(max_iter):
        c = (a + b) / 2
        fc = f(c)

        journal.append((f, a, b, c, fc, b-a))

        if fc == 0:
            return c, journal
        if fa * fc < 0:
            b, fb = c,fc
        else:
            a, fa = c,fc
        if b - a < eps:
            return (a+b)/2, journal

    return (a + b) / 2, journal

root, journal = bisect(f, 2, 3, 1e-6, 100)
print(root)
print(f(root))
