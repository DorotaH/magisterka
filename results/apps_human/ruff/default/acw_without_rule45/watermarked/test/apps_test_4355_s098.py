import math
import itertools
import collections
import bisect
import heapq


def IN():
    return int(input())


def sIN():
    return input()


def MAP():
    return map(int, input().split())


def LMAP():
    return list(map(int, input().split()))


def TATE(n):
    return [input() for _ in range(n)]


MOD = 7 + 10**9

a = IN()
print(a**2 + a + a**3)
