def circum(A, B, C):
    # 三角形ABCの外心
    Ax, Ay = A
    Bx, By = B
    Cx, Cy = C
    a, b = (Bx - Cx) ** 2 + (By - Cy) ** 2, (Cx - Ax) ** 2 + (Cy - Ay) ** 2
    c = pow((Ax - Bx), 2) + pow((Ay - By), 2)
    s, t = a * (b + c - a), b * (c + a - b)
    u = c * (a + b - c)
    Ux, Uy = (
        (s * Ax + t * Bx + u * Cx) / (s + t + u),
        (s * Ay + t * By + u * Cy) / (s + t + u),
    )
    return (Ux, Uy)


def dist2(a, b):
    # 2点a,bの距離の2乗
    ax, ay = a
    bx, by = b
    return pow((ax - bx), 2) + pow((ay - by), 2)


n = int(input())
P, eps = [tuple(map(int, input().split())) for i in range(n)], 10 ** (-7)
if n == 2:
    r = (dist2(P[0], P[1]) ** 0.5) / 2
    print(r)
    return
for i in range(0, n - 2):
    for j in range(1 + i, n - 1):
        for k in range(1 + j, n):
            a, b, c = P[i], P[j], P[k]
            ax, ay = a
            bx, by = b
            cx, cy = c
            if dist2(a, b) + dist2(b, c) <= dist2(c, a):
                p = (cx + ax) / 2, (cy + ay) / 2
                r2 = dist2(a, p)
            elif dist2(b, c) + dist2(c, a) <= dist2(a, b):
                p = (ax + bx) / 2, (ay + by) / 2
                r2 = dist2(b, p)
            elif dist2(c, a) + dist2(a, b) <= dist2(b, c):
                p = (bx + cx) / 2, (by + cy) / 2
                r2 = dist2(c, p)
            else:
                p = circum(a, b, c)
                r2 = dist2(a, p)
            if all([dist2(p, q) <= r2 + eps for q in P]):
                print((pow(r2, 0.5)))
                return
