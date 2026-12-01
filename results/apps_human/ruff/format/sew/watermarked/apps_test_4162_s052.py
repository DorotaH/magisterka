import math
from math import gcd, pi, sqrt

INF = float("inf")

import sys

sys.setrecursionlimit(pow(10, 6))
import itertools
from collections import Counter, deque


def i_input():
    return int(input())


def i_map():
    return list(map(int, input().split()))


def i_list():
    return list(i_map())


def i_row(N):
    return [i_input() for _ in range(0, N)]


def i_row_list(N):
    return [i_list() for _ in range(0, N)]


def s_input():
    return input()


def s_map():
    return input().split()


def s_list():
    return list(s_map())


def s_row(N):
    return [s_input for _ in range(0, N)]


def s_row_str(N):
    return [s_list() for _ in range(0, N)]


def s_row_list(N):
    return [list(s_input()) for _ in range(0, N)]


def main():
    n, a = i_input(), i_list()
    ans = 0
    for i in a:
        ans += i - 1
    print(ans)


def __starting_point():
    main()


__starting_point()
