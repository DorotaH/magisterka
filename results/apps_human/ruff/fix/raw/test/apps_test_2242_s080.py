import sys


def input(): return sys.stdin.readline().strip()
def INT(): return int(input())
def MAP(): return map(int, input().split())
def LIST(): return list(map(int, input().split()))
def ZIP(n): return zip(*(MAP() for _ in range(n)))
sys.setrecursionlimit(10 ** 9)
INF = float('inf')
mod = 10 ** 9 + 7 
#mod = 998244353
from decimal import *

#import numpy as np
#decimal.getcontext().prec = 10

S = list(map(int, list(input())))[::-1]

l = [0]*2019
z = 1
tmp = 0
for i, s in enumerate(S):
	tmp += s*z
	l[tmp%2019] += 1
	z = z*10%2019

ans = 0
for v in l:
	ans += v*(v-1)//2
ans += l[0]

print(ans)