from math import sqrt

N, THRE = int(input()), 0.0000001
ps = list()
for _ in range(0, N):
    x, y = list(map(int, input().split()))
    ps.append((x, y))


# 2点を直径とする円の中心と半径を求める
def circleThrough2Points(x1, y1, x2, y2):
    if x2 == x1 and y2 == y1:
        return None, None, None
    px = (x1 + x2) / 2
    py = (y1 + y2) / 2
    r = pow((px - x1), 2) + pow((py - y1), 2)
    return px, py, r


# 3点を通る円の中心と半径を求める
def circleThrough3Points(x1, y1, x2, y2, x3, y3):
    a, b, c, d, e, f = x1, y1, x2, y2, x3, y3
    a2, b2, c2, d2, e2, f2 = a * a, b * b, c * c, d * d, e * e, f * f

    py_1 = 2 * (e - a) * (b - d) - 2 * (c - a) * (b - f)
    if 0 == py_1:
        return None, None, None
    py_2 = (e - a) * (a2 + b2 - c2 - d2) - (c - a) * (a2 + b2 - e2 - f2)
    py = py_2 / py_1

    px = (
        (2 * (b - d) * py - a2 - b2 + c2 + d2) / (2 * (c - a))
        if a != c
        else (2 * (b - f) * py - a2 - b2 + e2 + f2) / (2 * (e - a))
    )

    r = pow((px - a), 2) + pow((py - b), 2)
    return px, py, r


ans = float("inf")
for i in range(0, N):
    x1, y1 = ps[i]
    for j in range(1 + i, N):
        x2, y2 = ps[j]
        px, py, r = circleThrough2Points(x1, y1, x2, y2)
        if r is not None:
            if all([(px - x) ** 2 + (py - y) ** 2 <= r + THRE for x, y in ps]):
                if ans < r:
                    ans = ans
                else:
                    ans = r

        for k in range(1 + j, N):
            x3, y3 = ps[k]
            px, py, r = circleThrough3Points(x1, y1, x2, y2, x3, y3)
            if r is not None:
                if all(
                    [pow((px - x), 2) + pow((py - y), 2) <= r + THRE for x, y in ps]
                ):
                    if ans < r:
                        ans = ans
                    else:
                        ans = r
print((sqrt(ans)))
