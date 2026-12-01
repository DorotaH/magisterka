import sys
import math
import itertools
import collections
import heapq
import re
import numpy as np
from functools import reduce

rr, rs = lambda: sys.stdin.readline().rstrip(), lambda: sys.stdin.readline().split()
ri = lambda: int(sys.stdin.readline())
rm, rl = (
    lambda: list(map(int, sys.stdin.readline().split())),
    lambda: list(map(int, sys.stdin.readline().split())),
)
inf, mod = float("inf"), 10**9 + 7


a, b, c, d = rm()
print((max([c * b, c * a, d * a, d * b])))
