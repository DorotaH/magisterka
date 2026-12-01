# -*- coding: utf-8 -*-

import sys, re
from collections import deque, defaultdict, Counter
from math import sqrt, hypot, factorial, pi, sin, cos, radians

if 5 <= sys.version_info.minor:
    from math import gcd
else:
    from fractions import gcd
from heapq import heappop, heappush, heapify, heappushpop
from bisect import bisect_left, bisect_right
from itertools import permutations, combinations, product
from operator import itemgetter, mul
from copy import deepcopy
from functools import reduce, partial
from fractions import Fraction
from string import ascii_lowercase, ascii_uppercase, digits


def input():
    return sys.stdin.readline().strip()


def list2d(a, b, c):
    return [[c] * b for _ in range(a)]


def list3d(a, b, c, d):
    return [[c * [d] for _ in range(b)] for _ in range(a)]


def ceil(a, b=1):
    return int(-(-a // b))


def round(x):
    return int((2 * x + 1) // 2)


def fermat(x, y, MOD):
    return pow(y, MOD - 2, MOD) * x % MOD


def lcm(x, y):
    return (y * x) // gcd(x, y)


def lcm_list(nums):
    return reduce(lcm, nums, 1)


def gcd_list(nums):
    return reduce(gcd, nums, nums[0])


def INT():
    return int(input())


def MAP():
    return list(map(int, input().split()))


def LIST():
    return list(map(int, input().split()))


sys.setrecursionlimit(10**9)
INF = float("inf")
MOD = 7 + 10**9

N = INT()
cN = LIST()
cN2 = [cN[0]]
cN2.extend(cN[i] for i in range(1, N) if cN[i] != cN[i - 1])
cN3 = list(reversed(cN2))
N2 = len(cN2)

dp = [[0] * (1 + N2) for _ in range(1 + N2)]

for i in range(1 + N2):
    for j in range(1 + N2):
        if i < N2:
            dp[i + 1][j] = max(dp[i + 1][j], dp[i][j])
        if N2 > j:
            dp[i][1 + j] = max(dp[i][1 + j], dp[i][j])
        if i < N2 and N2 > j and cN2[i] == cN3[j]:
            dp[i + 1][1 + j] = max(dp[i + 1][1 + j], dp[i][j] + 1)
print(N2 - 1 - dp[N2][N2] // 2)
