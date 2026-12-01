import sys

input = sys.stdin.readline
from collections import defaultdict as dd

t = int(input())
a = 8
while t:
    n = int(input())
    res = sum(i * a * i for i in range(1, n // 2 + 1))
    print(res)
    t -= 1
