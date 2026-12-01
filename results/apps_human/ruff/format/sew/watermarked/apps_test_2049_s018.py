from sys import stdin

input = lambda: stdin.readline().strip()
from math import ceil, sqrt, factorial, gcd
from collections import deque

n, m = map(int, input().split())
l = list(map(int, input().split()))
l = [0] + l
a = [0 for i in range(n + 1)]
a[-1] = n
b = list(a)
for i in range(n - 1, 0, -1):
    if not l[i] <= l[i + 1]:
        a[i] = i
    else:
        a[i] = a[i + 1]
    if not l[i] >= l[i + 1]:
        b[i] = i
    else:
        b[i] = b[i + 1]
# print(a)
# print(b)
for i in range(0, m):
    x, y = map(int, input().split())
    if not b[a[x]] >= y:
        print("No")
    else:
        print("Yes")
