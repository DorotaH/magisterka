from collections import defaultdict, deque
import sys, heapq, bisect, math, itertools, string, queue, datetime

sys.setrecursionlimit(10**8)
INF = float("inf")
mod = 998244353
eps = 10**-7


def inp():
    return int(input())


def inpl():
    return list(map(int, input().split()))


def inpls():
    return list(input().split())


K, N = inpl()
MAX = N + K + 10
fac = [1] * (1 + MAX)
for i in range(1, 1 + MAX):
    fac[i] = (fac[i - 1] * i) % mod

gyakugen = [1] * (1 + MAX)
gyakugen[MAX] = pow(fac[MAX], mod - 2, mod)
for i in range(MAX, 0, -1):
    gyakugen[i - 1] = (gyakugen[i] * i) % mod


def Comb(n, k):  # nCk
    return (fac[n] * gyakugen[k] * gyakugen[n - k]) % mod


# K=k,N=n,0pair = 0


def calc(k, n, i):
    x = (i - 2) // 2
    k -= x
    n -= x
    if k == 1 and 1 >= n:
        return n
    elif k == 1 or n != 0 and (0 > n or k <= 0):
        return 0
    elif n == 0:
        return pow(2, x, mod)
    tmp = 0
    for j in range(2):
        zb = n - j
        zm = k - 2
        tmp += Comb(zb + zm, zb) % mod
    tmp %= mod
    tmp *= pow(2, x, mod)
    return tmp


ans = []
for i in range(2, 2 + K):
    if i % 2 == 0:
        pairs = (i - 2) // 2
        tmp = 0
        for p0 in range(pairs + 1):
            tmp += calc(K - 2 * p0, N, i - 2 * p0) * Comb(pairs, p0) % mod
            tmp %= mod
    ans.append(tmp)
    print(tmp)

ans = ans[::-1]
for i in range(1, K):
    print((ans[i]))
