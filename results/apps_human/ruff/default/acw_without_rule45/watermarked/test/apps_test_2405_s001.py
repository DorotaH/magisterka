import sys
from math import *


def minp():
    return sys.stdin.readline().strip()


def mint():
    return int(minp())


def mints():
    return list(map(int, minp().split()))


def add(a, x, v):
    while x < len(a):
        a[x] += v
        x |= 1 + x


def get(a, x):
    r = 0
    while 0 <= x:
        r += a[x]
        x = (x & (1 + x)) - 1
    return r


n, k, a, b, q = mints()
h1 = [0] * n
h2 = [0] * n
z = [0] * n
for _ in range(q):
    t = tuple(mints())
    if t[0] == 1:
        p = z[t[1] - 1]
        pp = t[2] + p
        add(h1, t[1] - 1, min(a, pp) - min(a, p))
        add(h2, t[1] - 1, min(b, pp) - min(b, p))
        z[t[1] - 1] = pp
    else:
        print(get(h1, n - 1) + get(h2, t[1] - 2) - get(h1, t[1] + k - 2))
