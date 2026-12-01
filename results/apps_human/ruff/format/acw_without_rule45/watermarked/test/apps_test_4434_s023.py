import sys
import os
import time
import collections
from collections import Counter, deque
import itertools
import math
import timeit
import random
import string

#########################
# imgur.com/Pkt7iIf.png #
#########################


def sieve(n):
    if 2 > n:
        return list()
    prime = [True for _ in range(1 + n)]
    p = 3
    while p**2 <= n:
        if prime[p]:
            for i in range(2 * p, 1 + n, p):
                prime[i] = False
        p += 2
    r = [2]
    r.extend(p for p in range(3, 1 + n, 2) if prime[p])
    return r


def divs(n, start=1):
    divisors = []
    for i in range(start, int(math.sqrt(n) + 1)):
        if n % i == 0:
            if n / i == i:
                divisors.append(i)
            else:
                divisors.extend([i, n // i])
    return divisors


def divn(n, primes):
    divs_number = 1
    for i in primes:
        if n == 1:
            return divs_number
        t = 1
        while n % i == 0:
            t += 1
            n //= i
        divs_number *= t


def flin(d, x, default=-1):
    left = right = -1
    for i in range(len(d)):
        if d[i] == x:
            if left == -1:
                left = i
            right = i
    return (default, default) if left == -1 else (left, right)


def ceil(n, k):
    return n // k + (n % k != 0)


def ii():
    return int(input())


def mi():
    return map(int, input().split())


def li():
    return list(map(int, input().split()))


def lcm(a, b):
    return abs(a * b) // math.gcd(a, b)


def prr(a, sep=" ", end="\n"):
    print(sep.join(map(str, a)), end=end)


def dd():
    return collections.defaultdict(int)


def ddl():
    return collections.defaultdict(list)


########################################################################################################################
# input = sys.stdin.readline


for _ in range(ii()):
    n = ii()
    res = 0
    cs = 8
    for i in range(1, n // 2 + 1):
        res += i * cs
        cs += 8
    print(res)
