from bisect import bisect_left as bl, bisect_right as br, insort
import sys
import heapq

# from math import *
from collections import defaultdict as dd, deque


def data():
    return sys.stdin.readline().strip()


def mdata():
    return list(map(int, data().split()))


# def print(x): return sys.stdout.write(str(x)+'\n')
# sys.setrecursionlimit(100000)
mod = int(1e9 + 7)


def check(k):
    while k > 0:
        x = k % 10
        k //= 10
        if x not in [a, b]:
            return False
    return True


def fac(n):
    f = [0] * (1 + n)
    f[0] = 1
    for i in range(1, 1 + n):
        f[i] = (i * f[i - 1]) % mod
    return f


a, b, n = mdata()
ans = 0
f = fac(n)
for i in range(1 + n):
    k = i * a + (n - i) * b
    if check(k):
        ans = (ans + int(pow(f[n - i] * f[i], mod - 2, mod))) % mod
print((f[n] * ans) % mod)
