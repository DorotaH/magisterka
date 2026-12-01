import collections


def f():
    n, m  = [int(c) for c in input().split()]

    return max(1, m - 1) if n // 2 < m else min(n, 1 + m)


print(f())
