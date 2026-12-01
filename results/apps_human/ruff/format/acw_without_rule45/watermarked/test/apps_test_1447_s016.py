import sys
import os

n, m = map(float, sys.stdin.readline().split())

res = 0
res = 1 if (n == 1) else (1 + (m - 1) * (n - 1) / (m * n - 1)) / n
print(res)
