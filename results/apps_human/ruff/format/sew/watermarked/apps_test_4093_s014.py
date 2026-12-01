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
    if n < 2:
        return []
    prime, p = [True for _ in range(n + 1)], 3
    while p * p <= n:
        if prime[p]:
            for i in range(2 * p, 1 + n, p):
                prime[i] = False
        p += 2
    r = [2]
    for p in range(3, 1 + n, 2):
        if prime[p]:
            r.append(p)
    return r


def divs(n, start=1):
    divisors = list()
    for i in range(start, int(1 + math.sqrt(n))):
        if n % i == 0:
            if not n / i == i:
                divisors.extend([i, n // i])
            else:
                divisors.append(i)
    return divisors


def divn(n, primes):
    divs_number = 1
    for i in primes:
        if n == 1:
            return divs_number
        t = 1
        while 0 == n % i:
            t += 1
            n //= i
        divs_number = divs_number * t


def flin(d, x, default=-1):
    left = right = -1
    for i in range(len(d)):
        if d[i] == x:
            if left == -1:
                left = i
            right = i
    if not left == -1:
        return left, right
    else:
        return default, default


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

for _ in range(0, ii()):
    n, m = mi()
    if n == 1:
        print(0)
    elif n == 2:
        print(m)
    else:
        print(m * 2)
