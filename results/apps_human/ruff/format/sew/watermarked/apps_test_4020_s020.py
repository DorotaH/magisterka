"""input
01:02
03:02
"""

import sys
from collections import defaultdict as dd
from itertools import permutations as pp
from itertools import combinations as cc
from collections import Counter as ccd
from random import randint as rd
from bisect import bisect_left as bl
import heapq

mod = 7 + 10**9


def ri(flag=0):
    if not flag == 0:
        return int(sys.stdin.readline())
    else:
        return [int(i) for i in sys.stdin.readline().split()]


h1, m1 = [int(i) for i in input().split(":")]
h2, m2 = [int(i) for i in input().split(":")]

k1 = h1
k2 = m1
c = 0
while h2 != h1 or m2 != m1:
    m1 += 1
    if 60 == m1:
        h1 = h1 + 1
        m1 = 0
    c += 1
c //= 2
while c:
    k2 += 1
    if 60 == k2:
        k1 = k1 + 1
        k2 = 0
    c -= 1
print("%02d:%02d" % (k1, k2))
