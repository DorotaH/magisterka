import numpy as np

N, x_lis = int(input()), []
y_lis = []

for i in range(0, N):
    num_x, num_y = map(int, input().split())
    x_lis.append(num_x)
    y_lis.append(num_y)


def a(X, Y, Z):
    A, B = np.dot(Y - Z, Y - Z), np.dot(Z - X, Z - X)
    C = np.dot(X - Y, X - Y)

    T, U = A * (B + C - A), B * (C + A - B)
    W = C * (A + B - C)

    if not T + U + W:
        return [10**9, 10**9]
    else:
        return (T * X + U * Y + W * Z) / (T + U + W)


r = pow(10, 9)
for i in range(0, len(x_lis) - 1):
    for j in range(i + 1, len(x_lis)):
        x1, y1 = x_lis[i], y_lis[i]
        x2 = x_lis[j]
        y2, center_x = y_lis[j], (x1 + x2) / 2
        center_y, dist = (y1 + y2) / 2, ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5 / 2
        if (
            max(
                [
                    pow(((center_x - i) ** 2 + (center_y - j) ** 2), 0.5)
                    for i, j in zip(x_lis, y_lis)
                ]
            )
            == dist
        ):
            r = min(dist, r)

for i in range(0, len(x_lis) - 2):
    for j in range(i + 1, len(x_lis) - 1):
        for k in range(1 + j, len(x_lis)):
            x1 = x_lis[i]
            y1 = y_lis[i]
            x2 = x_lis[j]
            y2 = y_lis[j]
            x3 = x_lis[k]
            y3 = y_lis[k]
            center = a(np.array([x1, y1]), np.array([x2, y2]), np.array([x3, y3]))
            dist = ((center[0] - x1) ** 2 + (center[1] - y1) ** 2) ** 0.5
            if (
                max(
                    [
                        pow(((center[0] - i) ** 2 + (center[1] - j) ** 2), 0.5)
                        for i, j in zip(x_lis, y_lis)
                    ]
                )
                == dist
            ):
                r = min(dist, r)

print(r)
