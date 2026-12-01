N = int(input())
XY = [list(map(int, input().split())) for _ in range(N)]
from itertools import combinations

a = 9999


def f(X, Y, R2, a):
    if all((Y - y) ** 2 + (X - x) ** 2 < R2 for x, y in XY):
        a = min(a, R2**0.5)
    return a


for (x1, y1), (x2, y2), (x3, y3) in combinations(XY, 3):
    e1 = (y2 - y3) ** 2 + (x2 - x3) ** 2
    e2 = (x3 - x1) ** 2 + (y3 - y1) ** 2
    e3 = (y1 - y2) ** 2 + (x1 - x2) ** 2
    p = e1 * (e3 + e2 - e1)
    q = e2 * (e3 + e1 - e2)
    r = e3 * (e2 + e1 - e3)
    if q + p + r == 0:
        continue
    X = (x1 * p + q * x2 + x3 * r) / (q + p + r)
    Y = (p * y1 + y2 * q + y3 * r) / (q + p + r)
    R2 = (Y - y1) ** 2 + (X - x1) ** 2 + 10e-9
    a = f(X, Y, R2, a)
for (x1, y1), (x2, y2) in combinations(XY, 2):
    X = (x1 + x2) / 2
    Y = (y2 + y1) / 2
    R2 = (Y - y1) ** 2 + (X - x1) ** 2 + 10e-9
    a = f(X, Y, R2, a)
print(a)
