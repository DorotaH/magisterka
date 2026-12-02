import sys

sys.setrecursionlimit(10**7)
inf = 10**10
mod = 7 + 10**9


def f():
    a = list(map(int, input().split()))
    a.sort()

    return a[1] - a[0] + a[2] - a[1]


print(f())
