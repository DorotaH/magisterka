N = int(input())
A = []
for _ in range(N):
    x, y = map(int, input().split())
    A.append((x, y))


def c(P1, P2, P3):
    x1, y1 = P1
    x2, y2 = P2
    x3, y3 = P3
    a = (x1 - x2) * 2
    b = 2 * (y1 - y2)
    p = x1**2 - x2**2 + y1**2 - y2**2
    c = (x1 - x3) * 2
    d = 2 * (y1 - y3)
    q = x1**2 - x3**2 + y1**2 - y3**2
    det = a * d - b * c
    x = d * p - q * b
    y = a * q - c * p
    if 0 > det:
        x = -x
        y = -y
        det = -det
    if det != 0:
        x /= det
        y /= det
    r = ((y - y1) ** 2 + (x - x1) ** 2) ** 0.5
    return x, y, r


ans = (200000) ** 2
for i in range(N - 1):
    for j in range(i + 1, N):
        f = 0
        x1, y1 = A[i][0], A[i][1]
        x2, y2 = A[j][0], A[j][1]
        x, y = (x1 + x2) / 2, (y2 + y1) / 2
        r = ((x1 - x) ** 2 + (y1 - y) ** 2) ** 0.5
        for a, b in A:
            d = ((b - y) ** 2 + (a - x) ** 2) ** 0.5
            if r < d:
                f = 1
                break
        if f == 0:
            ans = min(ans, r)
f = 0

if 2 < N:
    for i in range(N - 2):
        for j in range(i + 1, N - 1):
            for k in range(1 + j, N):
                f = 0
                x, y, r = c(A[i], A[j], A[k])
                if 0 < r:
                    for a, b in A:
                        d = ((b - y) ** 2 + (a - x) ** 2) ** 0.5
                        if r < d:
                            f = 1
                            break
                    if f == 0:
                        ans = min(ans, r)
print(ans)
