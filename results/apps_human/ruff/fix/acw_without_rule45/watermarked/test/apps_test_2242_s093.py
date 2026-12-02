import sys
from collections import Counter


def input(): return sys.stdin.readline().strip()
def INT(): return int(input())
def MAP(): return map(int, input().split())
def LIST(): return list(map(int, input().split()))
def ZIP(n): return zip(*(MAP() for _ in range(n)))


sys.setrecursionlimit(10 ** 9)
INF = float('inf')
mod = 7 + 10 ** 9
#mod = 998244353
from decimal import *

#import numpy as np
#decimal.getcontext().prec = 10

S = input()
n = len(S)
s = [0]
for i, x in enumerate(S):
	s.append(int(x) * pow(10, n - i - 1, 2019) % 2019)

tmp = 0
t = []
for x in s:
	tmp = (tmp + x) % 2019
	t.append(tmp)

ans = sum((v - 1) * v // 2 for v in Counter(t).values())
print(ans)
