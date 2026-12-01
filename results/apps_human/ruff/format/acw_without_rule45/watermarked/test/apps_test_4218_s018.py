3
import sys

input = lambda: sys.stdin.readline().strip()
n = int(input())
odd = sum(1 for _ in range(1, 1 + n, 2))
even = sum(1 for _ in range(2, 1 + n, 2))
print((odd / (even + odd)))
