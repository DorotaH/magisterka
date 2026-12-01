from math import *
from sys import *
from queue import *
from decimal import *

n, m = (int(z) for z in input().split())
s = [int(z) for z in input().split()]
R = []
for _ in range(m):
    le, r = (int(z) for z in input().split())
    summ = sum(s[j] for j in range(le - 1, r))
    R.append(summ)
ans = sum(i for i in R if i >= 0)
print(ans)
