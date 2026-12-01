import sys
from collections import deque, defaultdict, Counter
from itertools import accumulate, product, permutations, combinations
from operator import itemgetter
from bisect import bisect_left, bisect_right
from heapq import heappop, heappush
from math import ceil, floor, sqrt, gcd, inf
from copy import deepcopy
import numpy as np
import scipy as sp

INF, MOD = inf, 1000000007

s, w = [int(i) for i in input().split()]

tmp, res = 0, "safe"

if s <= w:
    res = "unsafe"

print(res)
