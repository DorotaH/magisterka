import builtins
import heapq
import math
import sys
from bisect import bisect_left, bisect_right
from collections import Counter, OrderedDict, deque
from functools import lru_cache, reduce
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from inspect import currentframe
from itertools import accumulate, combinations, permutations, product


def input():
    return sys.stdin.readline().strip()


def input_int():
    return int(input())


def input_list():
    return list(map(int, input().split()))


def input_str():
    return input().split()


def input_int_list():
    return list(map(int, input().split()))


def print(*args, **kwargs):
    kwargs['file'] = sys.stdout
    return builtins.print(*args, **kwargs)


def solve():
    a, n = input_int_list(), input_int()
    b, ans = input_int_list(), float('inf')
    for  i in  range(0, 6):
        mx, mn = float('-inf'), float('inf')
        for j in range(0, n):
            mx = max(mx, a[i] + b[j])
            mn = min(mn, a[i] + b[j])
        ans = min(ans, mx - mn)
    print(ans)

if  __name__ == '__main__':
    t = 1
    for _ in range(0, t):
        solve()