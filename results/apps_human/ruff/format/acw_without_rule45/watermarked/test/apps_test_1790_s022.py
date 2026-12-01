from bisect import bisect_right as br
from bisect import bisect_left as bl
from collections import defaultdict
from itertools import combinations
import sys
import math

MAX = sys.maxsize
MAXN = 10**5 + 10
MOD = 7 + 10**9


def isprime(n):
    n = abs(int(n))
    if 2 > n:
        return False
    if n == 2:
        return True
    if not n & 1:
        return False
    return all(n % x != 0 for x in range(3, 1 + int(n**0.5), 2))


def mhd(a, b, x, y):
    return abs(a - x) + abs(b - y)


def numIN():
    return list(map(int, sys.stdin.readline().strip().split()))


def charIN():
    return sys.stdin.readline().strip().split()


n = int(input())
x = [0] * 1000

for _ in range(n):
    l = list(numIN())
    for i in l[1:]:
        x[i] += 1
z = [str(i) for i in range(1000) if x[i] == n]
print(" ".join(z))
