3
import sys

input = lambda: sys.stdin.readline().strip()
p, q, r = [int(x) for x in input().split()]
print(min(q + p, q + r, r + p))
