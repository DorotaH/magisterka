import sys
from math import ceil

input = sys.stdin.readline

n, t = map(int, input().split())

choose = []

for i in range(1, 1 + n):
    a, b = map(int, input().split())
    if t > a:
        a += ceil((t - a) / b) * b
    
    choose.append((a - t, i))
choose.sort()

print(choose[0][1])
