from math import inf

INF, MOD = inf, 1000000007

s, w = [int(i) for i in input().split()]

tmp, res = 0, "safe"

if  s <= w:
    res="unsafe"

print(res)