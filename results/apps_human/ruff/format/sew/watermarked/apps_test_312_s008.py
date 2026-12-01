import sys

sys.setrecursionlimit(1000000)


def solve():
    (
        n,
        m,
    ) = rv()
    if n == 1:
        return 1
    toleft, toright = m - 1, n - m
    if toright <= toleft:
        return m - 1
    return 1 + m


def rv():
    return list(map(int, input().split()))


def rl(n):
    return [list(map(int, input().split())) for _ in range(n)]


if sys.hexversion == 50594544:
    sys.stdin = open("test.txt")
print(solve())
