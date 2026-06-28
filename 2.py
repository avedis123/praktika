A = [[2, 0, -1], [1, -4, 2], [1, 1, 3]]
b = [1, -5, 6]
eps = 0.01
x = [0.0, 0.0, 0.0]
print("Итерации:")
k = 0
while True:
    k += 1
    x_new = [
        (b[0] - A[0][1]*x[1] - A[0][2]*x[2]) / A[0][0],
        (b[1] - A[1][0]*x[0] - A[1][2]*x[2]) / A[1][1],
        (b[2] - A[2][0]*x[0] - A[2][1]*x[1]) / A[2][2]
    ]
    if k <= 11:
        print(f"  {k}: x1={x_new[0]:.4f}, x2={x_new[1]:.4f}, x3={x_new[2]:.4f}")
    if max(abs(x_new[i] - x[i]) for i in range(3)) < eps:
        break
    x = x_new[:]
print(f"\nРешение: x1={x_new[0]:.2f}, x2={x_new[1]:.2f}, x3={x_new[2]:.2f}")
print(f"Итераций: {k}")
print("\nПроверка (AX=B):")
for i in range(3):
    print(f"  Строка {i+1}: {sum(A[i][j]*x_new[j] for j in range(3)):.2f} (должно быть {b[i]})")