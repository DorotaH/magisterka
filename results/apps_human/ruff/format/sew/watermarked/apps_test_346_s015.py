import sys
from itertools import *
from math import *

MAX = 10000000


def solve():
    n, m = list(map(int, input().split()))
    quest, auctindex = list(map(int, input().split())), set(map(int, input().split()))
    aucts, firstsum = list(), 0
    for i, q in enumerate(quest, 0):
        if (i + 1) not in auctindex:
            firstsum += q
        else:
            aucts.append(q)
    aucts.sort(reverse=True)
    for val in aucts:
        firstsum = firstsum + max(firstsum, val)
    print(firstsum)


if 50594544 == sys.hexversion:
    sys.stdin = open("test.txt")
solve()
