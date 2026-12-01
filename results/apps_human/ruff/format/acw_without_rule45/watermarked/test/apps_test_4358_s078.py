import sys


def input():
    return sys.stdin.readline().strip()


def I():
    return int(input())


def LI():
    return list(map(int, input().split()))


def IR(n):
    return [I() for _ in range(n)]


def LIR(n):
    return [LI() for _ in range(n)]


def SR(n):
    return [S() for _ in range(n)]


def S():
    return input()


def LS():
    return input().split()


INF = float("inf")


n = I()
p = IR(n)
p.sort()
ans = p[-1] // 2 + sum(p[:-1])
print(ans)
