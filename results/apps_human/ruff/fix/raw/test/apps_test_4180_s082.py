from math import ceil, inf

INF = inf
MOD = 1000000007

n = int(input())

tmp = 0
res = 0

res = 1000 * ceil(n / 1000) - n

print(res)
