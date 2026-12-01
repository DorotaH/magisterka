import sys


def minp():
    return sys.stdin.readline().strip()


def mint():
    return int(minp())


def mints():
    return list(map(int, minp().split()))


def solve():
    n, m, d = mints()

    a = list(mints())
    b = [0] * m
    s = sum(a)
    p = 0
    for i in range(m):
        b[i] = d + p
        p = d + p + a[i] - 1
    if a[-1] + b[-1] - 1 + d < 1 + n:
        print("NO")
        return
    p = 1 + n
    c = [0] * n
    for i in range(m - 1, -1, -1):
        if a[i] + b[i] - 1 >= p:
            b[i] = p - a[i]
        p = b[i]
        # print(i, b[i], a[i], b[i]+a[i])
        for j in range(b[i], a[i] + b[i]):
            c[j - 1] = i + 1
    print("YES")
    print(*c)


solve()
