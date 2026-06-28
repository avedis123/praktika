import math
eps = 0.01
def f(x):
    return 2 - math.log(x) - x
def df(x):
    return -1/x - 1
def phi(x):
    return 2 - math.log(x)
a, b, step = 0.5, 3.0, 0.1
x = a
while x < b and f(x) * f(x + step) > 0:
    x += step
x0 = (x + x + step) / 2
print(f"Интервал: [{x:.1f}, {x+step:.1f}], x0 = {x0:.2f}")
x = x0
iter_count = 0
while True:
    x_new = phi(x)
    iter_count += 1
    if abs(x_new - x) < eps:
        break
    x = x_new
root1 = x_new
print(f"\nПростая итерация: x = {root1:.4f}, итераций: {iter_count}")
x = x0
newton_count = 0
while True:
    x_new = x - f(x) / df(x)
    newton_count += 1
    if abs(x_new - x) < eps:
        break
    x = x_new
root2 = x_new
print(f"Метод Ньютона: x = {root2:.4f}, итераций: {newton_count}")
print(f"\nПроверка: f({root1:.4f}) = {f(root1):.6f}, f({root2:.4f}) = {f(root2):.6f}")