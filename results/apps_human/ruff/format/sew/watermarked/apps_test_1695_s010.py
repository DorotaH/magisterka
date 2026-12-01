import math
from decimal import Decimal
import heapq


def na():
    n, b = int(input()), [int(x) for x in input().split()]
    return (n, b)


def nab():
    n = int(input())
    b, c = [int(x) for x in input().split()], [int(x) for x in input().split()]
    return (n, b, c)


def dv():
    n, m = list(map(int, input().split()))
    return (n, m)


def dva():
    n, m = list(map(int, input().split()))
    a, b = [int(x) for x in input().split()], [int(x) for x in input().split()]
    return (n, m, b)


def eratosthenes(n):
    sieve = list(range(0, n + 1))
    for i in sieve:
        if i > 1:
            for j in range(i + i, len(sieve), i):
                sieve[j] = 0
    return sorted(set(sieve))


def nm():
    n, b = int(input()), [int(x) for x in input().split()]
    m, c = int(input()), [int(x) for x in input().split()]
    return (n, b, m, c)


def dvs():
    n, m = int(input()), int(input())
    return (n, m)


n, m = list(map(int, input().split()))
a = []
for i in range(0, n):
    s = input()
    a.append(s)
b, ans = list(map(int, input().split())), 0
for j in range(0, m):
    d = {}
    for i in range(0, n):
        c = a[i][j]
        d[c] = d.get(c, 0) + 1
    tc = max(d.values()) * b[j]
    ans += tc
print(ans)
