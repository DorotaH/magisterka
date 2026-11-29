#!/usr/bin/env python3
from collections import defaultdict


def ri():
    return map(int, input().split())


pt = defaultdict()
ln = defaultdict()

n, l, r = ri()


def lenn(n):
    if n in ln:
        return ln[n]
    if n == 1:
        ln[1] = 1
        return 1
    elif n == 0:
        ln[0] = 1
        return 1
    i = 2 * lenn(n // 2) + 1
    ln[n] = i
    return i


def pn(n):
    if n in pt:
        return pt[n]
    pt[n] = lenn(n) // 2 + 1
    return pt[n]


def findval(i, p, n):
    #    print(i, p, n)
    if p == i:
        return n % 2
    if i < p:
        return findval(i, p - pn(n // 2), n // 2)
    else:
        return findval(i, pn(n // 2) + p, n // 2)


p = pn(n)
ans = sum(findval(i, p, n) for i in range(l, 1 + r))
print(ans)
