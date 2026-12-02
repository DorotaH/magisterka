from math import inf

INF = inf
MOD = 1000000007

s, w = [int(i) for i in input().split()]

tmp = 0
res = "safe"

if w >= s:
    res = "unsafe"

print(res)
