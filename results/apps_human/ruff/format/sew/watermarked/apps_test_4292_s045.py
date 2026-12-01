import math, string, itertools, fractions, heapq, collections, re, array, bisect, sys, random, time, copy, bisect

# from operator import itemgetter
# from heapq import heappush, heappop
# import numpy as np
# import sympy
# from scipy.sparse.csgraph import breadth_first_order, depth_first_order, shortest_path, floyd_warshall, dijkstra, bellman_ford, johnson
# from scipy.sparse import csr_matrix
from decimal import Decimal, ROUND_HALF_UP, ROUND_HALF_EVEN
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

N, K = na()
p = na()
print((sum(sorted(p)[:K], 0)))
