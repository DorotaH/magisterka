import math, string, itertools, fractions, heapq, collections, re, array, bisect, sys, random, time, copy, bisect

# from operator import itemgetter
# from heapq import heappush, heappop
# import numpy as np
# from scipy.sparse.csgraph import shortest_path, floyd_warshall, dijkstra, bellman_ford, johnson
# from scipy.sparse import csr_matrix
# from decimal import Decimal, ROUND_HALF_UP, ROUND_HALF_EVEN
import sys

sys.setrecursionlimit(10**7)
inf, mod = 10**20, 10**9 + 7

stdin = sys.stdin

ni, nf = lambda: int(ns()), lambda: float(ns())
na, nb = (
    lambda: list(map(int, stdin.readline().split())),
    lambda: list(map(float, stdin.readline().split())),
)
ns = lambda: stdin.readline().rstrip()  # ignore trailing spaces

N = ni()
a, b = [2, 4, 5, 7, 9], [0, 1, 6, 8]
c, r = [3], N % 10
if r in a:
    print("hon")
elif r in b:
    print("pon")
else:
    print("bon")
