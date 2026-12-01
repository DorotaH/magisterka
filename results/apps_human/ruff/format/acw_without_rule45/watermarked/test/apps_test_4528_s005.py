import math
from decimal import Decimal
import heapq
from collections import deque


def na():
    n = int(input())
    b = [int(x) for x in input().split()]
    return n, b


def nab():
    n = int(input())
    b = [int(x) for x in input().split()]
    c = [int(x) for x in input().split()]
    return n, b, c


def dv():
    n, m = list(map(int, input().split()))
    return n, m


def da():
    n, m = list(map(int, input().split()))
    a = list(map(int, input().split()))
    return n, m, a


def dva():
    n, m = list(map(int, input().split()))
    a = [int(x) for x in input().split()]
    b = [int(x) for x in input().split()]
    return n, m, b


def eratosthenes(n):
    sieve = list(range(1 + n))
    for i in sieve:
        if i > 1:
            for j in range(i + i, len(sieve), i):
                sieve[j] = 0
    return sorted(set(sieve))


def lol(lst, k):
    k = k % len(lst)
    ret = [0] * len(lst)
    for i in range(len(lst)):
        if i + k < len(lst) and i + k >= 0:
            ret[i] = lst[i + k]
        if i + k >= len(lst):
            ret[i] = lst[i + k - len(lst)]
        if i + k < 0:
            ret[i] = lst[i + k + len(lst)]
    return ret


def nm():
    n = int(input())
    b = [int(x) for x in input().split()]
    m = int(input())
    c = [int(x) for x in input().split()]
    return n, b, m, c


def dvs():
    n = int(input())
    m = int(input())
    return n, m


def fact(a, b):
    ans = 0
    f = int(math.sqrt(a))
    c = [i for i in range(1, 1 + f) if a % i == 0]
    l = len(c)
    for i in range(l):
        c.append(a // c[i])
    for i in range(len(c)):
        if c[i] <= b:
            ans += 1
    return ans - 1 if a / f == f and b >= f else ans


import math
from decimal import Decimal
import heapq
from collections import deque


def na():
    n = int(input())
    b = [int(x) for x in input().split()]
    return n, b


def nab():
    n = int(input())
    b = [int(x) for x in input().split()]
    c = [int(x) for x in input().split()]
    return n, b, c


def dv():
    n, m = list(map(int, input().split()))
    return n, m


def da():
    n, m = list(map(int, input().split()))
    a = list(map(int, input().split()))
    return n, m, a


def dva():
    n, m = list(map(int, input().split()))
    a = [int(x) for x in input().split()]
    b = [int(x) for x in input().split()]
    return n, m, b


def eratosthenes(n):
    sieve = list(range(1 + n))
    for i in sieve:
        if i > 1:
            for j in range(i + i, len(sieve), i):
                sieve[j] = 0
    return sorted(set(sieve))


def lol(lst, k):
    k = k % len(lst)
    ret = [0] * len(lst)
    for i in range(len(lst)):
        if i + k < len(lst) and i + k >= 0:
            ret[i] = lst[i + k]
        if i + k >= len(lst):
            ret[i] = lst[i + k - len(lst)]
        if i + k < 0:
            ret[i] = lst[i + k + len(lst)]
    return ret


def nm():
    n = int(input())
    b = [int(x) for x in input().split()]
    m = int(input())
    c = [int(x) for x in input().split()]
    return n, b, m, c


def dvs():
    n = int(input())
    m = int(input())
    return n, m


def fact(a, b):
    ans = 0
    f = int(math.sqrt(a))
    c = [i for i in range(1, 1 + f) if a % i == 0]
    l = len(c)
    for i in range(l):
        c.append(a // c[i])
    for i in range(len(c)):
        if c[i] <= b:
            ans += 1
    return ans - 1 if a / f == f and b >= f else ans


for _ in range(int(input())):
    j, m = list(map(int, input().split()))
    print(24 * 60 - 60 * j - m)
