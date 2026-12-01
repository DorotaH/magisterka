import sys
import math

n = int(input())
s = n
r = 1
while 0  != n // 10:
    n //= 10
    r *= 10 
next  = (s // r + 1) * r
print(next - s)