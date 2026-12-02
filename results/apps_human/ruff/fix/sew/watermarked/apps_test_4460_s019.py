from math import inf

INF, MOD = inf, 1000000007

X = [int(i) for i in input().split()]

tmp = res = 0
res = 15 - sum(X, 0)

print(res)