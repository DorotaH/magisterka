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

a, b, c = L()
print(c, a, b)
