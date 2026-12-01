from bisect import bisect_right as br
from bisect import bisect_left as bl
from collections import *
from itertools import *
import functools
import sys
from math import *

MAX, MAXN = sys.maxsize, 10**5 + 10
MOD = 10**9 + 7


def isprime(n):
    n = abs(int(n))
    if n < 2:
        return False
    if 2 == n:
        return True
    if not n & 1:
        return False
    for x in range(3, int(n**0.5) + 1, 2):
        if 0 == n % x:
            return False
    return True


def mhd(a, b, x, y):
    return abs(a - x) + abs(b - y)


def numIN(x=" "):
    return list(map(int, sys.stdin.readline().strip().split(x)))


def charIN(x=" "):
    return sys.stdin.readline().strip().split(x)


def arrIN():
    return list(numIN())


def dis(x, y):
    a = y[0] - x[0]
    b = x[1] - y[1]
    return pow((a * a + b * b), 0.5)


def lgcd(a):
    g = a[0]
    for i in range(1, len(a)):
        g = math.gcd(g, a[i])
    return g


def ms(a):
    msf = -MAX
    meh = 0
    st = en = be = 0
    for i in range(len(a)):
        meh = meh + a[i]
        if msf < meh:
            msf = meh
            st = be
            en = i
        if meh < 0:
            meh = 0
            be = i + 1
    return (msf, st, en)


def res(ans, t):
    print("Case #{}: {}".format(t, ans))


n, m = numIN()
a, b = arrIN(), arrIN()
e1 = 0
e2 = 0
o1 = 0
o2 = 0

for i in a:
    if not i % 2:
        e1 += 1
    else:
        o1 += 1

for i in b:
    if not i % 2:
        e2 += 1
    else:
        o2 += 1


print(min(o1, e2) + min(e1, o2))
