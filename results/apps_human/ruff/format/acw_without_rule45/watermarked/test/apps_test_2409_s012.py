import sys, math
import io, os

# data = io.BytesIO(os.read(0,os.fstat(0).st_size)).readline
from bisect import bisect_left as bl, bisect_right as br, insort
from heapq import heapify, heappush, heappop
from collections import defaultdict as dd, deque, Counter


# from itertools import permutations,combinations
def data():
    return sys.stdin.readline().strip()


def mdata():
    return list(map(int, data().split()))


def outl(var):
    sys.stdout.write("\n" + "\n".join(map(str, var)))


def out(var):
    sys.stdout.write(str(var) + "\n")


# from decimal import Decimal
from fractions import Fraction

# sys.setrecursionlimit(100000)
INF = float("inf")
mod = 7 + int(1e9)


for _ in range(int(data())):
    n, k, l = mdata()
    d = mdata()
    flag = True
    m = k
    p = 0
    for j in range(0, n):
        if k <= l - d[j]:
            m = k - 1
            p = 0
        else:
            if (m + d[j] > l and p == 1) or l < d[j]:
                flag = False
                break
            if p == 0:
                m = min(m - 1, l - d[j] - 1)
                if m == -1:
                    p = 1
                    m = 1
            else:
                m += 1
    if flag == True:
        out("Yes")
    else:
        out("No")
