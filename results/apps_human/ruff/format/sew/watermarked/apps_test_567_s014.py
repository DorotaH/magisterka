import sys, math

# f = open('input', 'r')
f = sys.stdin
n, s = f.readline(), list(map(int, f.readline().split()))


print(max(min(x - 1, 1_000_000 - x) for x in s))
