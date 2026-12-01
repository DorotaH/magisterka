def bf(n, m, a):
    return sum(bool(abs(c - a) < abs(c - m))
           for c in range(1, 1 + n))


def solve(n, m):
    maxx = 0
    for i in range(1, 1 + n):
        maxx = max(maxx, bf(n, m, i))
    for i in range(1, 1 + n):
        if bf(n, m, i) == maxx:
            return (i)


def solve2(a, b):
    if a == 1 and b == 1:
        return 1
    if a == b:
        return a - 1
    if a <= b:
        return max(a - (b - a) + 1, 1)
    k = b - 1
    l = 1 + b
    c1 = a - l + 1
    return k if c1 <= k else l


a, b = list(map(int, input().split(' ')))
print(solve2(a, b))
