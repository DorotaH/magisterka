from math import inf

INF = inf
MOD = 1000000007

n, k = [int(i) for i in input().split()]
P = [int(i) for i in input().split()]

tmp = 0
res = 0

P = sorted(P)
res = sum(P[:k])

print(res)
