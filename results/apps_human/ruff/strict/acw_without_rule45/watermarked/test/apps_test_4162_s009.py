import sys

input = sys.stdin.readline  # for speed up
# sys.setrecursionlimit(10**9)

n = int(input())
a = list(map(int, input().split()))

import math

r = 0
for ii in range(1, n):
    r = (a[ii] * r) // math.gcd(r, a[ii])


def func(x):
    return sum(x % aa for aa in a)


print((func(r - 1)))
