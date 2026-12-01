def getN():
    return int(input())


def getNM():
    return list(map(int, input().split()))


def getList():
    return list(map(int, input().split()))


from collections import defaultdict, deque
import math
import copy
from bisect import bisect_left

import sys

# sys.setrecursionlimit(1000000)
INF, MOD = 10**17, 998244353


def solve():
    n = getN()
    ans, radius = 0, n // 2
    for r in range(0, radius):
        ra = 1 + r
        ans = ans + (ra * ((ra * 2 + 1) ** 2 - (ra * 2 - 1) ** 2))
    print(ans)


def main():
    n = getN()
    for _ in range(0, n):
        solve()


def __starting_point():
    main()


__starting_point()
