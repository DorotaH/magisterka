from math import ceil, inf

INF, MOD = inf, 1000000007

n = int(input())

tmp = res = 0

res = (1000 * ceil(n / 1000)) - n

print(res)