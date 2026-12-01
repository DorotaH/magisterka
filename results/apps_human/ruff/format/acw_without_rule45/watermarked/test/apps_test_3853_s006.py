import copy
import itertools
import string
import sys

###


def powmod(x, p, m):
    if 0 >= p:
        return 1
    return x % m if 1 >= p else powmod(x * x % m, p // 2, m) * (x % m) ** (p % 2) % m


###


def to_basex(num, x):
    while 0 < num:
        yield num % x
        num //= x


def from_basex(it, x):
    ret = 0
    p = 1
    for d in it:
        ret += d * p
        p *= x
    return ret


###


def l4(x):
    ret = 1
    while 4 < x:
        ret += 1
        x += 3
        x //= 4
    return ret


def core():
    n = int(input())
    # print(n)
    ans = 0
    for _ in range(n):
        k, a = (int(x) for x in input().split())
        # print(k, a)

        ans = max(ans, k + l4(a))
    print(ans)


core()
