import sys
from collections import Counter

sys.setrecursionlimit(10**6)
n, x = list(map(int, input().split()))
a = list(map(int, input().split()))
b = x

a.sort()
i = 0
while i < len(a) and x >= a[i]:
    b = 1 + b if a[i] == x else b - 1
    i = i + 1
print(b)
