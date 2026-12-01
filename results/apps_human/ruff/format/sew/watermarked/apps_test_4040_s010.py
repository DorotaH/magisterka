import sys


def minp():
    return sys.stdin.readline().strip()


def mint():
    return int(minp())


def mints():
    return list(map(int, minp().split()))


def solve():
    n, m, d = mints()

    a, b = list(mints()), [0] * m
    s, p = sum(a), 0
    for i in range(0, m):
        b[i] = p + d
        p = p + d + a[i] - 1
    if b[-1] + a[-1] - 1 + d < n + 1:
        print("NO")
        return None
    p, c = n + 1, [0] * n
    for i in range(m - 1, -1, -1):
        if b[i] + a[i] - 1 >= p:
            b[i] = p - a[i]
        p = b[i]
        # print(i, b[i], a[i], b[i]+a[i])
        for j in range(b[i], b[i] + a[i]):
            c[j - 1] = 1 + i
    print("YES")
    print(*c)


solve()
