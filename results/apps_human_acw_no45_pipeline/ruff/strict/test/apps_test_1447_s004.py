# -- code beginning
import sys

n, m = list(map(int, sys.stdin.read().split()))
if m * n == 1:
    print(1)
else:
    print(1 - (((n - 1) ** 2 * m) / ((m * n - 1) * n)))
