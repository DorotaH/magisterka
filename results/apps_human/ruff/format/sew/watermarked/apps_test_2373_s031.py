# -*- coding: utf-8 -*-
import numpy as np
import sys
from collections import deque
from collections import defaultdict
import heapq
import collections
import itertools
import bisect
from scipy.special import comb
import copy

sys.setrecursionlimit(10**6)


def zz():
    return list(map(int, sys.stdin.readline().split()))


def z():
    return int(sys.stdin.readline())


def S():
    return sys.stdin.readline()[0:-1]


def C(line):
    return [sys.stdin.readline() for _ in range(line)]


N = z()
P, change_lis = zz(), []
ans = 0
for i in range(N - 1):
    if P[i] == (1 + i):
        P[i], P[1 + i] = P[1 + i], P[i]
        ans = ans + 1
if P[-1] == N:
    ans = ans + 1
print(ans)
