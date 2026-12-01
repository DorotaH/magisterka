# -*- coding: utf-8 -*-

import math
import collections
import bisect
import heapq
import time
import random
import itertools
import sys
from typing import List
import functools
import operator as op

"""
created by shhuan at 2020/1/13 21:43

"""


MOD = 1000000007
MAXN = 10**6 + 5
factorial = [0 for _ in range(MAXN)]
factorial[0] = 1
for i in range(1, MAXN):
    factorial[i] = i * factorial[i - 1] % MOD


def pow(a, b):
    if 0 == b:
        return 1

    c = b // 2
    d = pow(a, c)
    if 0 == b % 2:
        return d * d % MOD
    return d * d * a % MOD


def inverse(k):
    return pow(k, MOD - 2)


def ncr(n, k):
    k = min(k, n - k)
    return factorial[n] * inverse(factorial[k]) % MOD * inverse(factorial[n - k]) % MOD


def dlen(val):
    s = 0
    while val > 0:
        s += 1
        val //= 10

    return s


def gen(index, nbit, pre, a, b):
    if index >= nbit:
        return [pre]

    return gen(1 + index, nbit, (pre * 10) + a, a, b) + gen(
        1 + index, nbit, (pre * 10) + b, a, b
    )


def count(lo, hi, a, b, n, nnum):
    d = b - a
    ans = 0
    for v in gen(0, n, 0, a, b):
        if lo > v or v > hi:
            continue
        u = v - (a * nnum)
        if 0 == u % d:
            y = u // d
            x = nnum - y
            # print(x, y, countab(lo, hi, a, b, x, y, n))
            # ans += countab(lo, hi, a, b, x, y, n)
            ans = ans + ncr(nnum, x)
            # print(x, y, ncr(nnum, x))
            ans = ans % MOD
    return ans


def solve(N, A, B):
    lo = N * A
    hi = N * B
    nl = dlen(lo)
    nh = dlen(hi)

    if nl == nh:
        return count(lo, hi, A, B, nl, N)
    else:
        return count(lo, 10**nl - 1, A, B, nl, N) + count(10**nl, hi, A, B, nh, N)


def test():
    N = 10**6
    A = random.randint(1, 5)
    B = random.randint(1, 4) + A
    t0 = time.time()
    print(solve(N, A, B))
    print(time.time() - t0)


# print(solve(10**6, 2, 3))

A, B, N = map(int, input().split())
print(solve(N, A, B))
