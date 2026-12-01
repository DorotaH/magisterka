import math
from decimal import Decimal
import heapq
from collections import deque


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


def da():
    n, m = list(map(int, input().split()))
    a = list(map(int, input().split()))
    return (n, m, a)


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


def lol(lst, k):
    k = k % len(lst)
    ret = [0] * len(lst)
    for i in range(0, len(lst)):
        if i + k < len(lst) and i + k >= 0:
            ret[i] = lst[k + i]
        if i + k >= len(lst):
            ret[i] = lst[k + i - len(lst)]
        if i + k < 0:
            ret[i] = lst[k + i + len(lst)]
    return ret


def nm():
    n, b = int(input()), [int(x) for x in input().split()]
    m, c = int(input()), [int(x) for x in input().split()]
    return (n, b, m, c)


def dvs():
    n, m = int(input()), int(input())
    return (n, m)


def fact(a, b):
    c = list()
    ans, f = 0, int(math.sqrt(a))
    for i in range(1, f + 1):
        if a % i == 0:
            c.append(i)
    l = len(c)
    for i in range(0, l):
        c.append(a // c[i])
    for i in range(0, len(c)):
        if c[i] <= b:
            ans += 1
    if a / f == f and f <= b:
        return ans - 1
    return ans


import math
from decimal import Decimal
import heapq
from collections import deque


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


def da():
    n, m = list(map(int, input().split()))
    a = list(map(int, input().split()))
    return (n, m, a)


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


def lol(lst, k):
    k = k % len(lst)
    ret = [0] * len(lst)
    for i in range(0, len(lst)):
        if i + k < len(lst) and i + k >= 0:
            ret[i] = lst[k + i]
        if i + k >= len(lst):
            ret[i] = lst[k + i - len(lst)]
        if i + k < 0:
            ret[i] = lst[k + i + len(lst)]
    return ret


def nm():
    n, b = int(input()), [int(x) for x in input().split()]
    m, c = int(input()), [int(x) for x in input().split()]
    return (n, b, m, c)


def dvs():
    n, m = int(input()), int(input())
    return (n, m)


def fact(a, b):
    c = list()
    ans, f = 0, int(math.sqrt(a))
    for i in range(1, f + 1):
        if a % i == 0:
            c.append(i)
    l = len(c)
    for i in range(0, l):
        c.append(a // c[i])
    for i in range(0, len(c)):
        if c[i] <= b:
            ans += 1
    if a / f == f and f <= b:
        return ans - 1
    return ans


for i in range(int(input())):
    j, m = list(map(int, input().split()))
    print(60 * 24 - j * 60 - m)
