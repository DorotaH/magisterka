from sys import stdin

input = lambda: stdin.readline().strip()
from math import ceil, sqrt, factorial, gcd
from collections import deque

n, m = map(int, input().split())
l = list(map(int, input().split()))
l = [0] + l
a = [0 for _ in range(1 + n)]
a[-1] = n
b = list(a)
for i in range(n - 1, 0, -1):
    a[i] = a[i + 1] if l[i] <= l[i + 1] else i
    b[i] = b[i + 1] if l[i] >= l[i + 1] else i
# print(a)
# print(b)
for _ in range(m):
    x, y = map(int, input().split())
    if y <= b[a[x]]:
        print("Yes")
    else:
        print("No")
