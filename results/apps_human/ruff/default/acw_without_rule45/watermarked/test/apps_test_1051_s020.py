import sys

n, c = list(sys.stdin.read().strip().split("\n"))
n = int(n)
c = [int(i) for i in c.split()]

print(max(max(c) - 25, 0))
