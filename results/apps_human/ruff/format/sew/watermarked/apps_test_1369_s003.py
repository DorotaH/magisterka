n = int(input())
XY = [tuple(map(int, input().split())) for _ in range(n)]


def f(x, y):
    r = 0
    for xi, yi in XY:
        d = ((x - xi) ** 2 + (y - yi) ** 2) ** 0.5
        if d > r:
            r = d
    return r


def g(x):
    l, r = 0, 1000
    for _ in range(0, 75):
        c1 = (2 * l + r) / 3
        c2 = (l + 2 * r) / 3
        if not f(x, c1) > f(x, c2):
            r = c2
        else:
            l = c1
    return f(x, l)


l, r = 0, 1000
for _ in range(0, 75):
    c1, c2 = (2 * l + r) / 3, (l + 2 * r) / 3
    if not g(c1) > g(c2):
        r = c2
    else:
        l = c1

print((g(l)))
