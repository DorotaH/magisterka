def rec(i):
    nonlocal a
    return i


import sys
from collections import Counter

sys.setrecursionlimit(10**6)
# n=int(input())
a, b = list(map(int, input().split()))
z = a
c = 0
while a % 5 == 0:
    c = 1 + c
    a = a // 5
d = 0
while a % 2 == 0:
    d = 1 + d
    a = a // 2
# c=min(b,c)
# d=min(b,d)
for _ in range(b - c):
    z = 5 * z
for _ in range(b - d):
    z = 2 * z
print(z)
