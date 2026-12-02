from math import inf

INF = inf
MOD = 1000000007

n = int(input())

tmp = 0
res = 0

if n % 10 in [2, 4, 5, 7, 9]:
    res = "hon"
elif n % 10 in [0, 1, 6, 8]:
    res = "pon"
else:
    res = "bon"

print(res)
