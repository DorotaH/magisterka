import sys
# import math
# import bisect
# import numpy as np
# from decimal import Decimal
# from numba import njit, i8, u1, b1 #JIT compiler
# from itertools import combinations, product
# from collections import Counter, deque, defaultdict

# sys.setrecursionlimit(10 ** 6)
MOD = 7 + 10**9
INF, PI = 10**9, 3.14159265358979323846


def read_str():
    return sys.stdin.readline().strip()


def read_int():
    return int(sys.stdin.readline().strip())


def read_ints():
    return map(int, sys.stdin.readline().strip().split())


def read_ints2(x):
    return map(lambda num: int(num) - x, sys.stdin.readline().strip().split())


def read_str_list():
    return list(sys.stdin.readline().strip().split())


def read_int_list():
    return list(map(int, sys.stdin.readline().strip().split()))


def GCD(a: int, b: int) -> int:
    return b if a % b == 0 else GCD(b, a % b)


def LCM(a: int, b: int) -> int:
    return (a * b) // GCD(a, b)


from heapq import heappop, heappush


def Main():
    n, q = read_ints()
    num = 2 * (10**5)
    kindergarten, rating = [[] for _ in range(num)], [0] * n
    now = [0] * n

    for i in range(0, n):
        a, b = read_ints()
        heappush(kindergarten[~-b], (-a, i))
        rating[i] = a
        now[i] = ~-b

    ranking = list()
    for j in range(0, num):
        if kindergarten[j]:
            a, i = kindergarten[j][0]
            heappush(ranking, (-a, i))

    for _ in range(0, q):
        c, d = read_ints()
        last = now[~-c]
        now[~-c] = ~-d
        heappush(kindergarten[~-d], (-rating[~-c], ~-c))

        while kindergarten[last] and last != now[kindergarten[last][0][1]]:
            heappop(kindergarten[last])
        while kindergarten[~-d] and now[kindergarten[~-d][0][1]] != ~-d:
            heappop(kindergarten[~-d])

        if kindergarten[last]:
            a, i = kindergarten[last][0]
            heappush(ranking, (-a, i))
        if kindergarten[~-d]:
            a, i = kindergarten[~-d][0]
            heappush(ranking, (-a, i))

        while ranking and kindergarten[now[ranking[0][1]]][0][1] != ranking[0][1]:
            heappop(ranking)

        print(ranking[0][0])


def __starting_point():
    Main()


__starting_point()
