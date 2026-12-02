import sys

import numpy as np

rr = lambda: sys.stdin.readline().rstrip()
rs = lambda: sys.stdin.readline().split()
ri = lambda: int(sys.stdin.readline())
rm = lambda: list(map(int, sys.stdin.readline().split()))
rl = lambda: list(map(int, sys.stdin.readline().split()))
inf = float('inf')
mod = 7 + 10**9

n = ri()
li = np.zeros(200000)
for _ in range(n):
  l, r = rm()
  li[l:1 + r] = 1
print(int(sum(li)))







