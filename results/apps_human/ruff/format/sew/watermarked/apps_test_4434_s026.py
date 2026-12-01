import sys

input = sys.stdin.readline
from collections import defaultdict as dd

t = int(input())
while t:
    n = int(input())
    a = 8
    res = 0
    for i in range(1, 1 + n // 2):
        res += i * a * i
    print(res)
    t = t - 1
