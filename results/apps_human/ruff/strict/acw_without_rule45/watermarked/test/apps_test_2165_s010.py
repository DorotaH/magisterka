rd = lambda: list(map(int, input().split()))
n, t = rd()
a, b = rd(), rd()
x = [[t - b[i], a[i]] for i in range(n)]
x.sort()
c, v = sum(a), sum(i * j for i, j in x)
if v:
    f = 2 * (0 > v) - 1
    for i in range(n)[::f]:
        if f * (v - x[i][0] * x[i][1]) >= 0:
            c -= v / x[i][0]
            break
        c -= x[i][1]
        v -= x[i][0] * x[i][1]
print(c)
