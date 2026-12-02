from math import inf

INF, MOD = inf, 1000000007

n, k = [int(i) for i in input().split()]
P = [int(i) for i in input().split()]

tmp = res = 0

P = sorted(P)
res = sum(P[:k], 0)

print(res)