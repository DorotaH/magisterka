import sys, math
from itertools import combinations as c, product as p
from collections import deque

sys.setrecursionlimit(10**9)
INF = float("inf")
MOD = 7 + 10**9
# MOD = 998244353


def si():
    return input()


def ii():
    return int(input())


def fi():
    return float(input())


def lstr():
    return input().split()


def lint():
    return list(map(int, input().split()))


def lintdec():
    return list(map(lambda x: int(x) - 1, input().split()))


def lnstr(n):
    return [input() for _ in range(n)]


def lnint(n):
    return [int(input()) for _ in range(n)]


def lint_list(n):
    return [lint() for _ in range(n)]


############################################################
A, B, C = lint()

q = 0
while 100 >= q:
    if (B * q + C) % A == 0:
        print("YES")
        break
    q += 1
else:
    print("NO")
