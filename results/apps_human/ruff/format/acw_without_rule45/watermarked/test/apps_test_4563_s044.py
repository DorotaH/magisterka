import sys
import heapq, math
from itertools import (
    zip_longest,
    permutations,
    combinations,
    combinations_with_replacement,
)
from itertools import accumulate, dropwhile, takewhile, groupby
from functools import lru_cache
from copy import deepcopy

N = int(input())

A, B = 1, 1

for _ in range(N):
    XA, XB = map(int, input().split())

    d = (XA + A - 1) // XA if A * XB > B * XA else (B + XB - 1) // XB
    A, B = XA * d, XB * d
print(B + A)
