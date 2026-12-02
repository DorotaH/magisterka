import sys


def  input(): return  sys.stdin.readline().strip()
def  INT(): return  int(input())
def  MAP(): return  map(int, input().split())
def  LIST(): return  list(map(int, input().split()))
def  ZIP(n): return  zip(*(MAP() for  _ in  range(n)))
sys.setrecursionlimit(pow(10, 9))
INF, mod = float('inf'), 10 ** 9 + 7 
#mod = 998244353
from decimal import *

#import numpy as np
#decimal.getcontext().prec = 10

S = list(map(int, list(input())))[::-1]

l = 2019*[0]
l[0] = 1

tmp, z = 0, 1

for i, s in enumerate(S):
	tmp += z*s
	z = 10*z % 2019
	l[tmp % 2019] += 1

ans = 0
for v in l:
	ans += v * (v - 1) // 2

print(ans)
