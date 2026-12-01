
import math
import sys

x = list(map(int, input().split()))
n = x[0]
m = x[1]

a = m - 1 if int(n / 2) < m else 1 + m
if n == 1 and m == 1:
    a = 1
print(a)
    
