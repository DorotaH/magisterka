from fractions import Fraction
from math import sqrt

n, p = int(input()), []

for i in range(n):
    p.append(list(map(int, input().split())))

ans = 0

for i in range(n - 1):
    for j in range(1 + i, n):
        flag = True
        x1 = p[i][0]
        y1 = p[i][1]
        x2 = p[j][0]
        y2 = p[j][1]
        d = pow((x2 - x1), 2) + pow((y2 - y1), 2)
        for k in range(n):
            if k == i or k == j:
                continue
            x3, y3 = p[k][0], p[k][1]
            e = (
                pow((x3 - x1), 2)
                + pow((y3 - y1), 2)
                + pow((x3 - x2), 2)
                + pow((y3 - y2), 2)
            )
            if d < e:
                flag = False
                break
        if flag:
            ans = sqrt(d) / 2.0

if 0 != ans:
    print(ans)
    return

ans = 100000000

for i in range(n - 2):
    for j in range(1 + i, n - 1):
        for k in range(j + 1, n):
            a, b = p[i][0], p[i][1]
            c, d = p[j][0], p[j][1]
            e, f = p[k][0], p[k][1]
            if (a == c == e) or (b == d == f):
                continue
            ny, dy = (
                (e - a) * (a * a + b * b - c * c - d * d)
                - (c - a) * (a * a + b * b - e * e - f * f),
                2 * (e - a) * (b - d) - 2 * (c - a) * (b - f),
            )
            if 0 == dy:
                continue
            py = Fraction(ny, dy)
            if not (c != a):
                px = 2 * (b - f) * py - a * a - b * b + e * e + f * f
                px /= 2 * (e - a)
            else:
                px = 2 * (b - d) * py - a * a - b * b + c * c + d * d
                px /= 2 * (c - a)
            r, flag = (c - px) ** 2 + (d - py) ** 2, True
            for l in range(n):
                if l in (i, j, k):
                    continue
                x, y = p[l][0], p[l][1]
                s = (x - px) ** 2 + (y - py) ** 2
                if s > r:
                    flag = False
                    break
            if flag:
                q = r.numerator / r.denominator
                q = sqrt(q)
                ans = min(ans, q)

print(ans)
