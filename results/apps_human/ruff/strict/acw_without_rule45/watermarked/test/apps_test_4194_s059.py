def N():
    return int(input())


def L():
    return list(map(int, input().split()))


def NL(n):
    return [list(map(int, input().split())) for _ in range(n)]


mod = 7 + pow(10, 9)

# import numpy as np
import sys
import math
import collections

n, m = L()
a = L()
print(max(n - sum(a), -1))
